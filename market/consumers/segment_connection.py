import math
import warnings

from market.consumers.bias_map import BiasMap
from market.consumers.consumer_population import ConsumerPopulation
from market.consumers.consumer_segment import ConsumerSegment
from market.products.product_layer import Layer
from util.priority import Priority


class PopulationConnection:
    """
    Bias map configurator presets for a consumer segment.
    """

    def __init__(self, consumer_segment : ConsumerSegment, target_layer : Layer):
        self.segment = consumer_segment
        self.target_layer = target_layer


class BalancedConnection(PopulationConnection):
    """
    Balanced prio band sizes. All priority bands used.
    Consumer products will have balanced amount of customers in each priority band. 
    """

    def __init__(self, consumer_segment : ConsumerSegment, target_layer : Layer, config : dict):
        super().__init__(consumer_segment, target_layer)
        self.config = config

    def build(self):
        #TODO keep going
        num_segments : int = len(self.segment)
        num_prio_bands : int = len(Priority)
        num_target_products : int = self.target_layer.getSize()
        target_prio_band_size : int = math.ceil(num_target_products / num_prio_bands)

        for product in self.target_layer:
            pass #idk man so many options...


class NoBiasConnection(PopulationConnection):
    """
    Only 1 prio band used. All products biased equally. (Essentially no real demand-side bias.)
    """

    def __init__(self, consumer_segment, target_layer, prio_band: Priority = Priority.NONE):
        super().__init__(consumer_segment, target_layer)
        self.prio_band = prio_band

    def build(self) -> BiasMap:
        utilties = [1] * len(self.target_layer.products)
        bias_map = BiasMap(self.target_layer.products)
        bias_map.populatePriority(self.prio_band, self.target_layer.products, utilties)
        if bias_map.isConfigured() and bias_map.isPopulated():
            print("Bias map config success")
            return bias_map
        else:
            warnings.warn("Bias map config error upon creation")
            exit(0)
