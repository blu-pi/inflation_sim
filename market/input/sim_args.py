from abc import ABC, abstractmethod

#REMINDER, CHANGE HERE = CHANGE IN ARG_INFO.TXT 
class ArgDict(ABC):

    DEFAULTS = {}

    def __init__(self, args : dict):
        self.conts = self.DEFAULTS.copy() | args

    def joinConts(self, args : dict) -> None:
        """Add all passed args to argdict. Overwrites existing values with new values when keys are identical."""
        self.conts |= args

class SimArgs(ArgDict):
    """Arguments to alter simulation environment"""

    DEFAULTS = {
        "economy_name" : "root",
        "use_globals" : False,
        "include_demand" : False
    }

    def __init__(self, args: dict):
        super().__init__(args)


class ProductArgs(ArgDict):
    """Arguments applied to all Products that are created"""

    DEFAULTS = {
        #"track_costs" : True
    }

    def __init__(self, args: dict):
        super().__init__(args)


class GlobalsArgs(ArgDict):
    """Arguments applied only to 'GlobalMaterials'."""

    DEFAULTS = {
        "layer_size" : 2,
        "unit_cost" : 1
    }

    def __init__(self, args: dict):
        super().__init__(args)


class RawArgs(ArgDict):
    """Arguments applied only to 'RawMaterials'."""

    DEFAULTS = {
        "layer_size" : 20,
        "unit_cost" : 1,
        "infinite_supply" : True,
        "units_avail" : 100
    }

    def __init__(self, args: dict):
        super().__init__(args)


class CompositeArgs(ArgDict):
    """Arguments applied to all products that inherit from 'Composite' as a product."""

    DEFAULTS = {

    }

    def __init__(self, args: dict):
        super().__init__(args)


class ProcessedArgs(ArgDict):
    """Arguments applied only to 'ProcessedMaterials'."""

    DEFAULTS = {
        "layer_size" : 20,
        "num_preferred_components" : 4
    }

    def __init__(self, args: dict):
        super().__init__(args)


class ConsumerArgs(ArgDict):
    """Arguments applied only to 'ConsumerMaterials'."""

    DEFAULTS = {
        "layer_size" : 20,
        "num_preferred_components" : 4
    }

    def __init__(self, args: dict):
        super().__init__(args)


class DemandArgs(ArgDict):
    """Arguments controlling how the consumer population is generated."""

    DEFAULTS = {
        "connection_preset" : ["nobias"],
        "num_segments" : 4,
        "segment_budgets" : "400,400,400,400",
        "segment_sizes" : "40,40,40,40"
    }

    def __init__(self, args: dict):
        super().__init__(args)

    def getPopulationConfig(self) -> dict:
        preset = self.conts["connection_preset"]
        if isinstance(preset, list):
            preset = preset[0]
        return {
            "connection_preset": preset,
            "num_segments": self.conts["num_segments"],
            "segment_names": [],
            "segment_budgets": self._parseList(self.conts.get("segment_budgets", ""), float),
            "segment_sizes": self._parseList(self.conts.get("segment_sizes", ""), int),
        }

    @staticmethod
    def _parseList(raw, target):
        if isinstance(raw, str):
            return [target(x.strip()) for x in raw.split(",") if x.strip()]
        if isinstance(raw, (list, tuple)):
            return [target(x) for x in raw]
        return []
