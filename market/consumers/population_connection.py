import math

from market.consumers.consumer_population import ConsumerPopulation
from market.products.product_layer import Layer
from util.priority import Priority


class PopulationConnection:
    """
    Bias map configurator presets for a consumer population.
    """

    def __init__(self, consumer_population : ConsumerPopulation, target_layer : Layer):
        self.population = consumer_population
        self.target_layer = target_layer