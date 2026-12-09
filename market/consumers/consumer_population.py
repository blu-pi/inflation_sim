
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
        self.segments : dict[str,ConsumerSegment] = {}
        self.target_layer = target_layer
        self.config = config

    def makeSegments(self) -> None:
        num_segments: int = self.config.get("num_segments", 4)
        names: list[str] = self.config.get("segment_names", [])
        budgets: list[float] = self.config.get("segment_budgets", [])
        sizes: list[int] = self.config.get("segment_sizes", [])

        for i in range(num_segments):

            name: str = f"ConsumerSeg{i} @ {self.target_layer.layer_name}"
            if i < len(names):
                name = names[i]

            budget: float = 400
            if i < len(budgets):
                budget = budgets[i]
                
            size: int = 40
            if i < len(sizes):
                size = sizes[i]   

            scaling = UnbiasedScale()
            seg = ConsumerSegment(name,budget,size,prio_scaling=scaling)
            self.segments[name] = seg

    def customizeSegments(self) -> None: 
        pass

    def genBalancedSegments(self):
        pass