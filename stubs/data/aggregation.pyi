from collections.abc import Callable
from datetime import datetime
from datetime import timedelta
from decimal import Decimal

import pandas as pd

from nautilus_trader.common.component import Clock
from nautilus_trader.common.component import Logger
from nautilus_trader.common.component import TimeEvent
from nautilus_trader.model.data import Bar
from nautilus_trader.model.data import BarType
from nautilus_trader.model.data import QuoteTick
from nautilus_trader.model.data import TradeTick
from nautilus_trader.model.greeks import GreeksCalculator
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.instruments.base import Instrument
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity
from typing import Callable, Optional, Tuple, List, Union
from datetime import datetime
import pandas as pd
from nautilus_trader.core.datetime import unix_nanos_to_dt as unix_nanos_to_dt
from nautilus_trader.model.enums import ContinuousFutureAdjustmentType as ContinuousFutureAdjustmentType
from nautilus_trader.common.enums import LogColor as LogColor
from nautilus_trader.core.datetime import unix_nanos_to_iso8601 as unix_nanos_to_iso8601


def find_closest_smaller_time(now: pd.Timestamp, daily_time_origin: pd.Timedelta, period: pd.Timedelta) -> pd.Timestamp: ...


class BarBuilder:
	_adjustment_mode: Any

	price_precision: int
	size_precision: int
	initialized: bool
	ts_last: int
	count: int

	def __init__(self, instrument: Instrument, bar_type: BarType) -> None: ...
	def __repr__(self) -> str: ...
	def update(self, price: Price, size: Quantity, ts_init: int) -> None: ...
	def update_bar(self, bar: Bar, volume: Quantity, ts_init: int) -> None: ...
	def reset(self) -> None: ...
	def build_now(self) -> Bar: ...
	def build(self, ts_event: int, ts_init: int) -> Bar: ...
	def set_adjustment(self, adjustment: object, mode: object = None) -> None: ...


class BarAggregator:
	bar_type: BarType
	historical_mode: bool
	is_running: bool

	def __init__(self, instrument: Instrument, bar_type: BarType, handler: Callable[[Bar], None]) -> None: ...
	def set_historical_mode(self, historical_mode: bool, handler: Callable[[Bar], None]) -> None: ...
	def set_running(self, is_running: bool) -> None: ...
	def handle_quote_tick(self, tick: QuoteTick) -> None: ...
	def handle_trade_tick(self, tick: TradeTick) -> None: ...
	def handle_bar(self, bar: Bar) -> None: ...


class TickBarAggregator(BarAggregator):
	def __init__(self, instrument: Instrument, bar_type: BarType, handler: Callable[[Bar], None]) -> None: ...


class TickImbalanceBarAggregator(BarAggregator):
	def __init__(self, instrument: Instrument, bar_type: BarType, handler: Callable[[Bar], None]) -> None: ...
	def handle_trade_tick(self, tick: TradeTick) -> None: ...


class TickRunsBarAggregator(BarAggregator):
	def __init__(self, instrument: Instrument, bar_type: BarType, handler: Callable[[Bar], None]) -> None: ...
	def handle_trade_tick(self, tick: TradeTick) -> None: ...


class VolumeBarAggregator(BarAggregator):
	def __init__(self, instrument: Instrument, bar_type: BarType, handler: Callable[[Bar], None]) -> None: ...


class VolumeImbalanceBarAggregator(BarAggregator):
	def __init__(self, instrument: Instrument, bar_type: BarType, handler: Callable[[Bar], None]) -> None: ...
	def handle_trade_tick(self, tick: TradeTick) -> None: ...


class VolumeRunsBarAggregator(BarAggregator):
	def __init__(self, instrument: Instrument, bar_type: BarType, handler: Callable[[Bar], None]) -> None: ...
	def handle_trade_tick(self, tick: TradeTick) -> None: ...


class ValueBarAggregator(BarAggregator):
	def __init__(self, instrument: Instrument, bar_type: BarType, handler: Callable[[Bar], None]) -> None: ...
	def get_cumulative_value(self) -> object: ...


class ValueImbalanceBarAggregator(BarAggregator):
	def __init__(self, instrument: Instrument, bar_type: BarType, handler: Callable[[Bar], None]) -> None: ...
	def handle_trade_tick(self, tick: TradeTick) -> None: ...


class ValueRunsBarAggregator(BarAggregator):
	def __init__(self, instrument: Instrument, bar_type: BarType, handler: Callable[[Bar], None]) -> None: ...
	def handle_trade_tick(self, tick: TradeTick) -> None: ...


class RenkoBarAggregator(BarAggregator):
	brick_size: Any

	def __init__(self, instrument: Instrument, bar_type: BarType, handler: Callable[[Bar], None]) -> None: ...


class TimeBarAggregator(BarAggregator):
	interval: timedelta
	interval_ns: int
	next_close_ns: int
	stored_open_ns: int
	first_close_ns: int

	def __init__(
		self,
		instrument: Instrument,
		bar_type: BarType,
		handler: Callable[[Bar], None],
		clock: Clock,
		interval_type: str = "left-open",
		timestamp_on_close: bool = True,
		skip_first_non_full_bar: bool = False,
		build_with_no_updates: bool = True,
		time_bars_origin_offset: pd.Timedelta | pd.DateOffset = None,
		bar_build_delay: int = 0,
	) -> None: ...

	def __str__(self) -> str: ...
	def set_clock(self, clock: Clock) -> None: ...
	def start_timer(self) -> None: ...
	def stop_timer(self) -> None: ...
	def get_start_time(self, now: datetime) -> datetime: ...

	def _get_interval(self) -> pd.Timedelta: ...
	def _build_bar(self, event: TimeEvent) -> None: ...


class SpreadQuoteAggregator:
	_spread_instrument_id: InstrumentId
	_handler: Any
	_clock: Clock
	_legs: list
	_greeks_calculator: GreeksCalculator
	_update_interval_seconds: Any
	_quote_build_delay: int
	_timer_name: str
	_leg_ids: list
	_n_legs: int
	_ratios: Any
	_mid_prices: Any
	_bid_prices: Any
	_ask_prices: Any
	_vegas: Any
	_bid_ask_spreads: Any
	_bid_sizes: Any
	_ask_sizes: Any
	_spread_instrument: Instrument
	_is_futures_spread: bool
	_disable_vega_pricing: bool
	_vega_pricing_temporarily_disabled: bool
	_vega_pricing_timeout_seconds: int
	_vega_pricing_timeout_timer_name: str
	_has_update: bool
	historical_mode: bool
	is_running: bool

	def __init__(
		self,
		spread_instrument: Instrument,
		handler: Callable[[QuoteTick], None],
		greeks_calculator: GreeksCalculator,
		clock: Clock,
		historical: bool = False,
		update_interval_seconds: Optional[int] = None,
		quote_build_delay: int = 0,
		disable_vega_pricing: bool = False,
		vega_pricing_timeout_seconds: int = 60,
	) -> None: ...

	def set_historical_mode(self, historical_mode: bool, handler: Callable[[QuoteTick], None], greeks_calculator: GreeksCalculator) -> None: ...
	def set_running(self, is_running: bool) -> None: ...
	def set_clock(self, clock: Clock) -> None: ...
	def start_timer(self) -> None: ...
	def stop_timer(self) -> None: ...
	def handle_quote_tick(self, tick: QuoteTick) -> None: ...
	def flush_pending_historical_quotes(self) -> None: ...

