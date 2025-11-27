class Accumulator:
    def __init__(self) -> None:
        self._count = 0
    
    # properties control how callers can get and set values
    @property
    def count(self) -> int:
        return self._count

    def add(self, more=1) -> None:
        self._count += more
