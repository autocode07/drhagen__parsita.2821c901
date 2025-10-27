__all__ = ["UntilParser", "until"]

from typing import Any, Generic

from ..state import Continue, Input, Output, Reader, State
from ._base import Parser
from ._literal import lit


class UntilParser(Generic[Input], Parser[Input, Input]):

    def __init__(self, parser: Parser[Input, Any]):
        """TODO: Implement this function"""
        self.parser = parser

    def consume(self, state: State[Input], reader: Reader[Input]):
        """TODO: Implement this function"""
        consumed = []
        
        while True:
            # Try to match the stopping parser at current position
            try:
                self.parser.consume(state, reader)
                # If it succeeds, we stop and return what we've consumed
                return consumed
            except:
                # If it fails, we need to consume one more item
                pass
            
            # Try to read one more item
            item = reader.read(state)
            if item is None:
                # End of input reached, return what we have
                return consumed
            
            consumed.append(item)

    def __repr__(self):
        """TODO: Implement this function"""
        return f"UntilParser({self.parser!r})"


def until(parser: Parser[Input, Output]) -> UntilParser:
    """Match everything until it matches the provided parser.

    This parser matches all input until it encounters a position in the input
    where the given ``parser`` succeeds.

    Args:
        parser: Parser or literal
    """
    if isinstance(parser, str):
        parser = lit(parser)
    return UntilParser(parser)
