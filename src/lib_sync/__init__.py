"""Minimal lib_sync API."""

from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class ClockMap:
    source: str
    target: str
    source_start_ns: int
    source_end_ns: int
    target_start_ns: int
    target_end_ns: int

    def __post_init__(self):
        if not all(isinstance(d, str) and d.strip() for d in (self.source, self.target)):
            raise ValueError("clock domains must be named")
        if self.source == self.target:
            raise ValueError("source and target clocks must differ")
        anchors = (self.source_start_ns, self.source_end_ns,
                   self.target_start_ns, self.target_end_ns)
        if any(type(t) is not int or t < 0 for t in anchors):
            raise ValueError("anchors must be nonnegative integer nanoseconds")
        if not (anchors[1] > anchors[0] and anchors[3] > anchors[2]):
            raise ValueError("each clock must advance between its anchors")

    def map_ns(self, source_ns: int) -> int:
        if type(source_ns) is not int:
            raise ValueError("timestamp must be an integer")
        if not self.source_start_ns <= source_ns <= self.source_end_ns:
            raise ValueError("timestamp is outside the calibrated segment")
        offset = Fraction((source_ns - self.source_start_ns)
                          * (self.target_end_ns - self.target_start_ns),
                          self.source_end_ns - self.source_start_ns)
        return self.target_start_ns + round(offset)


def replay(clock: ClockMap, samples):
    """Replay (sequence_index, source_ns) pairs in observed order."""
    events = []
    previous_index = None
    previous_ns = None
    for sequence, source_ns in samples:
        target_ns = clock.map_ns(source_ns)
        if type(sequence) is not int or sequence < 0:
            raise ValueError("sequence index must be a nonnegative integer")
        missing = 0
        if previous_index is not None:
            if sequence <= previous_index or source_ns < previous_ns:
                raise ValueError("duplicate or out-of-order sample; split resets first")
            missing = sequence - previous_index - 1
        events.append({"index": sequence, "source_domain": clock.source,
                       "target_domain": clock.target, "source_ns": source_ns,
                       "target_ns": target_ns, "gap_before": missing})
        previous_index, previous_ns = sequence, source_ns
    return events

__all__ = ['ClockMap', 'replay']
