__all__ = ["AnyParser", "any1"]

from typing import Generic, Optional

from ..state import Continue, Input, Reader, State
from ._base import Parser


class AnyParser(Generic[Input], Parser[Input, Input]):
    """Match any single element.

    This parser matches any single element, returning it. This is useful when it
    does not matter what is at this position or when validation is deferred to a
    later step, such as with the ``pred`` parser. This parser can only fail at
    the end of the stream.
    """

    def __init__(self):
        """Initialize the AnyParser."""
        super().__init__()

    def consume(self, state: State[Input], reader: Reader[Input]) -> Optional[
        Continue[Input, Input]]:
        """Consume any single element from the input stream."""
        element = reader.read()
        if element is None:
            return None
        return Continue(element, state)

    def __repr__(self):
        """Return string representation of the parser."""
        return "AnyParser()"


any1 = AnyParser()
