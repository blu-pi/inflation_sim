

class DemandMap:
    """
    Data structure representing distribution of relative demand within existing Priority Bands. 
    Additionally holds relative distribution of demand between Prio bands. 
    Budget assignment per product= total budget * prio band demand weighting * product demand weighting
    Effective demand per product= product budget / product price
    """

    def __init__(self):
        pass