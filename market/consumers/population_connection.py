
from market.consumers.consumer_population import ConsumerPopulation


class PopulationConnection:
    """
    Bias map configurator presets for a consumer population.
    """

    def __init__(self, consumer_population : ConsumerPopulation):
        self.population = consumer_population


class BalancedConnection(PopulationConnection):


    def __init__(self, consumer_population : ConsumerPopulation, config : dict):
        super().__init__(consumer_population)
        self.config = config

    def build(self):
        pass
    