from market.consumers.bias_map import BiasMap
from market.consumers.consumer_segment import ConsumerSegment
from market.products.product_layer import Layer
from util.priority import Priority


class SegmentConnection:
    """
    Bias map configurator presets for a consumer segment.
    """

    def __init__(self, consumer_segment : ConsumerSegment, target_layer : Layer):
        self.segment = consumer_segment
        self.target_layer = target_layer


class BalancedConnection(SegmentConnection):
    """
    Balanced prio band sizes. All priority bands used.
    Consumer products will have balanced amount of customers in each priority band. 
    """

    def __init__(self, consumer_segment : ConsumerSegment, target_layer : Layer, config : dict = None):
        super().__init__(consumer_segment, target_layer)
        self.config = config or {}

    def build(self) -> BiasMap:
        #TODO keep going: distribute target products across all Priority bands with
        # roughly equal band sizes, then populate the bias map per band.
        raise NotImplementedError("BalancedConnection is not implemented yet; use 'nobias'.")


class NoBiasConnection(SegmentConnection):
    """
    Only 1 prio band used. All products biased equally. (Essentially no real demand-side bias.)
    """

    def __init__(self, consumer_segment, target_layer, config: dict = None):
        super().__init__(consumer_segment, target_layer)
        config = config or {}
        self.prio_band = config.get("prio_band", Priority.NONE)

    def build(self) -> BiasMap:
        utilities = [1] * len(self.target_layer.products)
        bias_map = BiasMap(self.target_layer.products)
        bias_map.populatePriority(self.prio_band, self.target_layer.products, utilities)
        if bias_map.isConfigured() and bias_map.isPopulated():
            print("Bias map config success")
            return bias_map
        raise RuntimeError("Bias map config error upon creation")


CONNECTION_PRESETS = {
    "nobias": NoBiasConnection,
}


def buildConnection(preset: str, segment: ConsumerSegment, target_layer: Layer, config: dict = None) -> BiasMap:
    """Build a bias map for a consumer segment using the named connection preset."""
    conn_cls = CONNECTION_PRESETS.get(preset)
    if conn_cls is None:
        raise ValueError(f"Unknown connection preset: {preset}")
    return conn_cls(segment, target_layer, config).build()
