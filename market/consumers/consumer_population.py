
from market.consumers.bias_map import BiasMap
from market.consumers.consumer_segment import ConsumerSegment
from market.consumers.prio_scalars import UnbiasedScale
from market.products.product_layer import Layer


class ConsumerPopulation:
    """
    Mirrors Layer but for consumers. 
    Usually there is only 1 population per economy but even if not they don't connect to each other.
    """

    def __init__(self, name: str, target_layer: Layer, config: dict = {}):
        self.name = name
        self.segments = {}
        self.target_layer = target_layer
        self.config = config

    def makeSegments(self) -> None:
        num_segments: int = self.config.get("num_segments", default=4)
        names: list[str] = self.config.get("segment_names", default=[])
        budgets: list[float] = self.config.get("segment_budgets", default=[])
        sizes: list[int] = self.config.get("segment_sizes", default=[])

        target_products = self.target_layer.getMembers()
        #TODO populatePriority for bias maps still needed.
        for i in range(num_segments):

            name: str = f"ConsumerSeg{i} @ {self.target_layer}"
            if len(names) >= i:
                name = names[i]

            budget: float = 400
            if len(budgets) >= i:
                budget = budgets[i]
                
            size: int = 40
            if len(sizes) >= i:
                size = sizes[i]   

            bias = BiasMap(target_products)
            scaling = UnbiasedScale()
            seg = ConsumerSegment(name,budget,size,bias_map=bias,prio_scaling=scaling)
            self.segments[name] = seg

    def customizeSegments(self) -> None: 
        pass

    def genBalancedSegments(self):
        pass