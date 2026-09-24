
from util.priority import Priority

class PrioScaling:
    """Absolute weighting value assignment for given Priority levels. Later normalised and used as coefficient."""

    def __init__(self, name: str = None):
        self.name = name

    def getNormalized(self, included: list[Priority] = None) -> dict[Priority, float]:
        if included is None:
            included = list(self.vals.keys())
        filtered = {p: self.vals[p] for p in included if p in self.vals}
        total = sum(filtered.values())
        return {prio: val / total for prio, val in filtered.items()}

    def scalingChangeEventEmitter(self) -> None:
        """Not implemented, Will ensure changes to Prio band bias cause changeEvent."""
        #TODO implement soon tm.
        print("And this is where I would emit my PrioScalingChangeEvents... If I had one!")


class UnbiasedScale(PrioScaling):

    vals: dict[Priority, float] = {
        prio : 1 for prio in Priority
    }

    def __init__(self, name = None):
        super().__init__(name)


class LinearScale(PrioScaling):

    vals = {} #to be calcualted

    def __init__(self, gradient: float, name = None):
        if gradient <= 0:
            raise ValueError(
                f"PrioScale gradient must be > 0 (got {gradient}); "
                f"a non-positive gradient produces degenerate or inverted scaling."
            )
        super().__init__(name)
        self.gradient = gradient
        self._populateVals()

    def _repopulateVals(self, included: list[Priority]) -> None:
        """
        Redo bias clacs mid sim. Might be better practise to just make a new economy but I'll allow it.
        Will emit quite generic PrioScalingChangeEvent.
        Would advise against data analysis between data obtained from before vs after such an event.
        """
        self._populateVals(included=included, emit_event=True)

    def _populateVals(self, included: list[Priority] = None, emit_event: bool = False) -> None:
        if included is None:
            included = list(Priority) #include all
        sorted_prios = sorted(included, key=lambda p: p.value)
        self.vals = {
            prio: 1.0 + i * self.gradient
            for i, prio in enumerate(sorted_prios)
        }
        if emit_event:
            self.scalingChangeEventEmitter()