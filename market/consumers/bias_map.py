

from market.products.types import AnyProduct
from util.priority import Priority


class BiasMap:
    """
    Data structure representing priority-ordered 'shopping list' of Products for consumer use.
    Stores which products that can be bought by consumers.
    Represents base values affecting bias for/against products in the shopping list.
    They way those bias values are used to increase/decrease relative demand may change depending on
    behaviour and/or config settings of consumer groups.
    """

    def __init__(self, target_products: list[AnyProduct], make_nulls: bool = False):
        self.target_products = set(target_products)
        self.priority_mapping: dict[Priority,set[AnyProduct]] = {}
        self.perceived_utilities: dict[AnyProduct, list[float,Priority]] = {}
        #list[float,Priority] could be a namedtuple but it does not support type hinting

        if make_nulls:
            self._initNullMap()
        
    def _initNullMap(self) -> None:
        """
        No bias demand mapping.
        Useful if sim can determine it's own priorities over time.
        Poor way to begin init for more complex mapping. Overwrite may not be super efficient.
        """
        self.priority_mapping[Priority.NONE] = self.target_products
        self.perceived_utilities = {p: [1, Priority.NONE] for p in self.target_products}

    def updatePriority(self, target: AnyProduct, new_prio: Priority) -> None:
        """Update priority of given Product. This must already exist in general mapping to apply."""
        entry = self.perceived_utilities.get(target)
        if entry is None:
            raise KeyError(f"Target {target} not found in perceived_utilities.")
        old_prio: Priority = entry[1]
        #entry[1] = new_prio
        if old_prio in self.priority_mapping:
            self.priority_mapping[old_prio].discard(target)
        self.priority_mapping.setdefault(new_prio, set()).add(target)

    def updateUtility(self, target: AnyProduct, util: float) -> None:
        entry = self.perceived_utilities.get(target)
        if entry is None:
            raise KeyError(f"Target {target} not found in perceived_utilities.")
        entry[0] = util

    def getUtil(self, target: AnyProduct) -> float | None:
        bias = self._getBias(target)
        if bias is not None:
            return bias[0]
        return None

    def getPrio(self, target: AnyProduct) -> Priority | None:
        bias = self._getBias(target)
        if bias is not None:
            return bias[1]
        return None

    def _getBias(self, target: AnyProduct) -> list[float,Priority] | None:
        return self.perceived_utilities.get(target) #None if not found

    def populatePriority(self, prio: Priority, targets: list[AnyProduct], utilities: list[float] = None) -> None:
        """
        Overwrite exisitng entries at current priority level with targets input.
        Target products do not have to be in ampping already (honestly ideal if they aren't)
        If member of targets already in priority mapping at different priority level, it will be duplicated.
        Such duplication does not necessarily cause errors but results in unwanted behaviour regarding demand allocation.
        This duplication does not occur in percieved util dict as it's keyed by target's hash.
        This method does not warn or check for duplications of this kind. 
        Use with caution.
        """
        if utilities is None or len(utilities) != len(targets):
            utilities = [0] * len(targets)

        self.priority_mapping[prio] = set(targets)
        for util, product in zip(utilities,targets):
            self.perceived_utilities[product] = [util, prio] 
