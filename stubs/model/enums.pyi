from enum import Enum
from enum import unique

from nautilus_trader.core.rust.model import AccountType as AccountType
from nautilus_trader.core.rust.model import AggregationSource as AggregationSource
from nautilus_trader.core.rust.model import AggressorSide as AggressorSide
from nautilus_trader.core.rust.model import AssetClass as AssetClass
from nautilus_trader.core.rust.model import BookAction as BookAction
from nautilus_trader.core.rust.model import BookType as BookType
from nautilus_trader.core.rust.model import ContingencyType as ContingencyType
from nautilus_trader.core.rust.model import CurrencyType as CurrencyType
from nautilus_trader.core.rust.model import InstrumentClass as InstrumentClass
from nautilus_trader.core.rust.model import InstrumentCloseType as InstrumentCloseType
from nautilus_trader.core.rust.model import LiquiditySide as LiquiditySide
from nautilus_trader.core.rust.model import MarketStatus as MarketStatus
from nautilus_trader.core.rust.model import MarketStatusAction as MarketStatusAction
from nautilus_trader.core.rust.model import OmsType as OmsType
from nautilus_trader.core.rust.model import OptionKind as OptionKind
from nautilus_trader.core.rust.model import OrderSide as OrderSide
from nautilus_trader.core.rust.model import OrderStatus as OrderStatus
from nautilus_trader.core.rust.model import OrderType as OrderType
from nautilus_trader.core.rust.model import OtoTriggerMode as OtoTriggerMode
from nautilus_trader.core.rust.model import PositionAdjustmentType as PositionAdjustmentType
from nautilus_trader.core.rust.model import PositionSide as PositionSide
from nautilus_trader.core.rust.model import PriceType as PriceType
from nautilus_trader.core.rust.model import RecordFlag as RecordFlag
from nautilus_trader.core.rust.model import TimeInForce as TimeInForce
from nautilus_trader.core.rust.model import TradingState as TradingState
from nautilus_trader.core.rust.model import TrailingOffsetType as TrailingOffsetType
from nautilus_trader.core.rust.model import TriggerType as TriggerType
from nautilus_trader.model.data import BarAggregation as BarAggregation
from nautilus_trader.model.functions import account_type_from_str as account_type_from_str
from nautilus_trader.model.functions import account_type_to_str as account_type_to_str
from nautilus_trader.model.functions import aggregation_source_from_str as aggregation_source_from_str
from nautilus_trader.model.functions import aggregation_source_to_str as aggregation_source_to_str
from nautilus_trader.model.functions import aggressor_side_from_str as aggressor_side_from_str
from nautilus_trader.model.functions import aggressor_side_to_str as aggressor_side_to_str
from nautilus_trader.model.functions import asset_class_from_str as asset_class_from_str
from nautilus_trader.model.functions import asset_class_to_str as asset_class_to_str
from nautilus_trader.model.functions import bar_aggregation_from_str as bar_aggregation_from_str
from nautilus_trader.model.functions import bar_aggregation_to_str as bar_aggregation_to_str
from nautilus_trader.model.functions import book_action_from_str as book_action_from_str
from nautilus_trader.model.functions import book_action_to_str as book_action_to_str
from nautilus_trader.model.functions import book_type_from_str as book_type_from_str
from nautilus_trader.model.functions import book_type_to_str as book_type_to_str
from nautilus_trader.model.functions import contingency_type_from_str as contingency_type_from_str
from nautilus_trader.model.functions import contingency_type_to_str as contingency_type_to_str
from nautilus_trader.model.functions import currency_type_from_str as currency_type_from_str
from nautilus_trader.model.functions import currency_type_to_str as currency_type_to_str
from nautilus_trader.model.functions import instrument_class_from_str as instrument_class_from_str
from nautilus_trader.model.functions import instrument_class_to_str as instrument_class_to_str
from nautilus_trader.model.functions import instrument_close_type_from_str as instrument_close_type_from_str
from nautilus_trader.model.functions import instrument_close_type_to_str as instrument_close_type_to_str
from nautilus_trader.model.functions import liquidity_side_from_str as liquidity_side_from_str
from nautilus_trader.model.functions import liquidity_side_to_str as liquidity_side_to_str
from nautilus_trader.model.functions import market_status_action_from_str as market_status_action_from_str
from nautilus_trader.model.functions import market_status_action_to_str as market_status_action_to_str
from nautilus_trader.model.functions import market_status_from_str as market_status_from_str
from nautilus_trader.model.functions import market_status_to_str as market_status_to_str
from nautilus_trader.model.functions import oms_type_from_str as oms_type_from_str
from nautilus_trader.model.functions import oms_type_to_str as oms_type_to_str
from nautilus_trader.model.functions import option_kind_from_str as option_kind_from_str
from nautilus_trader.model.functions import option_kind_to_str as option_kind_to_str
from nautilus_trader.model.functions import order_side_from_str as order_side_from_str
from nautilus_trader.model.functions import order_side_to_str as order_side_to_str
from nautilus_trader.model.functions import order_status_from_str as order_status_from_str
from nautilus_trader.model.functions import order_status_to_str as order_status_to_str
from nautilus_trader.model.functions import order_type_from_str as order_type_from_str
from nautilus_trader.model.functions import order_type_to_str as order_type_to_str
from nautilus_trader.model.functions import oto_trigger_mode_from_str as oto_trigger_mode_from_str
from nautilus_trader.model.functions import oto_trigger_mode_to_str as oto_trigger_mode_to_str
from nautilus_trader.model.functions import position_adjustment_type_from_str as position_adjustment_type_from_str
from nautilus_trader.model.functions import position_adjustment_type_to_str as position_adjustment_type_to_str
from nautilus_trader.model.functions import position_side_from_str as position_side_from_str
from nautilus_trader.model.functions import position_side_to_str as position_side_to_str
from nautilus_trader.model.functions import price_type_from_str as price_type_from_str
from nautilus_trader.model.functions import price_type_to_str as price_type_to_str
from nautilus_trader.model.functions import record_flag_from_str as record_flag_from_str
from nautilus_trader.model.functions import record_flag_to_str as record_flag_to_str
from nautilus_trader.model.functions import time_in_force_from_str as time_in_force_from_str
from nautilus_trader.model.functions import time_in_force_to_str as time_in_force_to_str
from nautilus_trader.model.functions import trading_state_from_str as trading_state_from_str
from nautilus_trader.model.functions import trading_state_to_str as trading_state_to_str
from nautilus_trader.model.functions import trailing_offset_type_from_str as trailing_offset_type_from_str
from nautilus_trader.model.functions import trailing_offset_type_to_str as trailing_offset_type_to_str
from nautilus_trader.model.functions import trigger_type_from_str as trigger_type_from_str
from nautilus_trader.model.functions import trigger_type_to_str as trigger_type_to_str


@unique
class ContinuousFutureAdjustmentType(Enum):
    """
    Represents the price-adjustment scheme applied when stitching segment contracts into
    a continuous future series.

    The direction (backward vs. forward) selects the anchor contract:

    - Backward modes anchor on the most recent contract; prices in older
      segments are shifted into the latest contract's frame.
    - Forward modes anchor on the first contract; prices in later segments
      are shifted into the first contract's frame.

    The kind (spread vs. ratio) selects how each transition's offset is
    combined:

    - Spread modes accumulate additive offsets (`post_price - pre_price`).
    - Ratio modes accumulate multiplicative factors (`post_price / pre_price`)
      and require strictly positive prices.

    """

    BACKWARD_SPREAD = "backward_spread"
    """
    Additive adjustment, anchored on the most recent contract.
    """
    FORWARD_SPREAD = "forward_spread"
    """
    Additive adjustment, anchored on the first contract.
    """
    BACKWARD_RATIO = "backward_ratio"
    """
    Multiplicative adjustment, anchored on the most recent contract.
    """
    FORWARD_RATIO = "forward_ratio"
    """
    Multiplicative adjustment, anchored on the first contract.
    """

    @property
    def is_ratio(self) -> bool:
        """
        Return whether this mode accumulates multiplicative factors.
        """
        return self in (
            ContinuousFutureAdjustmentType.BACKWARD_RATIO,
            ContinuousFutureAdjustmentType.FORWARD_RATIO,
        )

    @property
    def is_backward(self) -> bool:
        """
        Return whether this mode anchors on the most recent contract.
        """
        return self in (
            ContinuousFutureAdjustmentType.BACKWARD_SPREAD,
            ContinuousFutureAdjustmentType.BACKWARD_RATIO,
        )

__all__ = [
    "AccountType",
    "AggregationSource",
    "AggressorSide",
    "AssetClass",
    "BarAggregation",
    "BookAction",
    "BookType",
    "ContingencyType",
    "ContinuousFutureAdjustmentType",
    "CurrencyType",
    "InstrumentClass",
    "InstrumentCloseType",
    "LiquiditySide",
    "MarketStatus",
    "MarketStatusAction",
    "OmsType",
    "OptionKind",
    "OrderSide",
    "OrderStatus",
    "OrderType",
    "OtoTriggerMode",
    "PositionAdjustmentType",
    "PositionSide",
    "PriceType",
    "RecordFlag",
    "TimeInForce",
    "TradingState",
    "TrailingOffsetType",
    "TriggerType",
    "account_type_from_str",
    "account_type_to_str",
    "aggregation_source_from_str",
    "aggregation_source_to_str",
    "aggressor_side_from_str",
    "aggressor_side_to_str",
    "asset_class_from_str",
    "asset_class_to_str",
    "bar_aggregation_from_str",
    "bar_aggregation_to_str",
    "book_action_from_str",
    "book_action_to_str",
    "book_type_from_str",
    "book_type_to_str",
    "contingency_type_from_str",
    "contingency_type_to_str",
    "currency_type_from_str",
    "currency_type_to_str",
    "instrument_class_from_str",
    "instrument_class_to_str",
    "instrument_close_type_from_str",
    "instrument_close_type_to_str",
    "liquidity_side_from_str",
    "liquidity_side_to_str",
    "market_status_action_from_str",
    "market_status_action_to_str",
    "market_status_from_str",
    "market_status_to_str",
    "oms_type_from_str",
    "oms_type_to_str",
    "option_kind_from_str",
    "option_kind_to_str",
    "order_side_from_str",
    "order_side_to_str",
    "order_status_from_str",
    "order_status_to_str",
    "order_type_from_str",
    "order_type_to_str",
    "oto_trigger_mode_from_str",
    "oto_trigger_mode_to_str",
    "position_adjustment_type_from_str",
    "position_adjustment_type_to_str",
    "position_side_from_str",
    "position_side_to_str",
    "price_type_from_str",
    "price_type_to_str",
    "record_flag_from_str",
    "record_flag_to_str",
    "time_in_force_from_str",
    "time_in_force_to_str",
    "trading_state_from_str",
    "trading_state_to_str",
    "trailing_offset_type_from_str",
    "trailing_offset_type_to_str",
    "trigger_type_from_str",
    "trigger_type_to_str",
]
