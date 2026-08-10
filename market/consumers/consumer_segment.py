
from market.consumers.bias_map import BiasMap
from market.products.types import AnyProduct
from util.priority import Priority


class ConsumerSegment:
    """
    Mirror of basic Product class but for consumers. Individual consumers not used, treated as group with shared budget.
    """

    def __init__(self, name: str, budget: float, size: int, bias_map: BiasMap):
        self.name = name
        self.budget = budget
        self.size = size
        self.bias_map = bias_map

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