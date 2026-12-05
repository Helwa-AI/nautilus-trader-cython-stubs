from nautilus_trader.model.data import Bar, QuoteTick, TradeTick


class Indicator:
    """
    The base class for all indicators.

    Parameters
    ----------
    params : list
        The initialization parameters for the indicator.

    Warnings
    --------
    This class should not be used directly, but through a concrete subclass.
    """

    name: str
    """The name of the indicator.\n\n:returns: `str`"""
    has_inputs: bool
    """If the indicator has received inputs.\n\n:returns: `bool`"""
    initialized: bool
    """If the indicator is warmed up and initialized.\n\n:returns: `bool`"""

    def __init__(self, params: list): ...
    def __repr__(self) -> str: ...
    def handle_quote_tick(self, tick: QuoteTick) -> None: 
        """Abstract method (implement in subclass)."""
        ...
    def handle_trade_tick(self, tick: TradeTick) -> None: 
        """Abstract method (implement in subclass)."""
        ...
    def handle_bar(self, bar: Bar) -> None: 
        """Abstract method (implement in subclass)."""
        ...
    def _set_has_inputs(self, setting: bool):
        ...
    def _set_initialized(self, setting: bool):
        ...
    def reset(self) -> None: 
        """Abstract method (implement in subclass)."""
        ...
    def _set_has_inputs(self, setting: bool) -> None:
        ...
    def _set_initialized(self, setting: bool) -> None:
        ...
    def _reset(self) -> None:
        """Abstract method (implement in subclass)."""
        ...