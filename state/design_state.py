# state/design_state.py

class DesignState:
    """
    Holds shared context across agents.
    In a real system this could be persisted.
    """
    def __init__(self):
        self.requirements = None
        self.design = None
