
import warnings

from market.consumers.bias_map import BiasMap
from market.consumers.prio_scalars import PrioScaling
from market.products.types import AnyProduct
from util.priority import Priority

#TODO call to create Prio band scalars based off completed bias map.

class ConsumerSegment:
    """
    Mirror of basic Product class but for consumers. Individual consumers not used, treated as group with shared budget.
    """

    def __init__(self, name: str, budget: float, size: int, bias_map: BiasMap, prio_scaling: PrioScaling):
        self.name = name
        self.budget = budget
        self.size = size
        self.bias_map = bias_map
        self.base_prio_scaling = prio_scaling #base values
        self.weighted_prio_scaling = self.rescaleForBandSizes()

    def makeRelativeValueMap(self) -> dict[AnyProduct, tuple[float, Priority]]:
        """
        Calculate each product's relative value within its priority band.

        Product value is calculated as perceived utility per unit price.
        Relative values within each priority band sum to 1.
        """

        value_totals: dict[Priority, float] = {}
        values: dict[AnyProduct, tuple[float, Priority]] = {}

        for product, (utility, priority) in self.bias_map.perceived_utilities.items():
            value = utility / product.sale_price

            value_totals[priority] = value_totals.get(priority, 0.0) + value
            values[product] = (value, priority)

        return {
            product: (value / value_totals[priority], priority)
            for product, (value, priority) in values.items()
        }

    def rescaleForBandSizes(self) -> dict[Priority, float]:
        """
        Rescale an existing prio scalar by the distribution of target products across priority bands.

        This does not compute band weights from scratch — it only transforms the given scalar:
        a priority band holding more products than the average band gets proportionally more bias,
        and a band holding fewer than average gets proportionally less.
        """
        band_count = len(self.bias_map.priority_mapping)
        total_products = len(self.bias_map.target_products)
        avg_size = total_products / band_count if band_count else 0.0

        out = {}
        for prio, targets in self.bias_map.priority_mapping:
            if prio in self.base_prio_scaling:
                factor = (len(targets) / avg_size) if avg_size else 1.0
                out[prio] = self.base_prio_scaling[prio] * factor
            elif len(targets) > 0:
                warnings.warn(
                    f"Priority band {prio} holds {len(targets)} target product(s) "
                    f"but is missing from prio_scalar — those products will get zero bias weight. "
                    f"This is almost certainly a configuration mismatch between the scalar and the bias map.",
                    RuntimeWarning,
                    stacklevel=2,
                )
        return out