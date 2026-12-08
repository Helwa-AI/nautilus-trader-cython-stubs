from enum import IntFlag


class AccountType(IntFlag):
    CASH = 1
    MARGIN = 2
    BETTING = 3
    WALLET = 4


class AggregationSource(IntFlag):
    EXTERNAL = 1
    INTERNAL = 2


class AggressorSide(IntFlag):
    NO_AGGRESSOR = 0
    BUYER = 1
    SELLER = 2


class AssetClass(IntFlag):
    FX = 1
    EQUITY = 2
    COMMODITY = 3
    DEBT = 4
    INDEX = 5
    CRYPTOCURRENCY = 6
    ALTERNATIVE = 7


class BarType_t_Tag(IntFlag):
    STANDARD = 0
    COMPOSITE = 1


class BookAction(IntFlag):
    ADD = 1
    UPDATE = 2
    DELETE = 3
    CLEAR = 4


class BookType(IntFlag):
    L1_MBP = 1
    L2_MBP = 2
    L3_MBO = 3


class ContingencyType(IntFlag):
    NO_CONTINGENCY = 0
    OCO = 1
    OTO = 2
    OUO = 3


class CurrencyType(IntFlag):
    CRYPTO = 1
    FIAT = 2
    COMMODITY_BACKED = 3


class Data_t_Tag(IntFlag):
    DELTA = 0
    DELTAS = 1
    DEPTH10 = 2
    QUOTE = 3
    TRADE = 4
    BAR = 5
    MARK_PRICE_UPDATE = 6
    INDEX_PRICE_UPDATE = 7
    INSTRUMENT_CLOSE = 8


class InstrumentClass(IntFlag):
    SPOT = 1
    SWAP = 2
    FUTURE = 3
    FUTURES_SPREAD = 4
    FORWARD = 5
    CFD = 6
    BOND = 7
    OPTION = 8
    OPTION_SPREAD = 9
    WARRANT = 10
    SPORTS_BETTING = 11
    BINARY_OPTION = 12


class InstrumentCloseType(IntFlag):
    END_OF_SESSION = 1
    CONTRACT_EXPIRED = 2


class LiquiditySide(IntFlag):
    NO_LIQUIDITY_SIDE = 0
    MAKER = 1
    TAKER = 2


class MarketStatus(IntFlag):
    OPEN = 1
    CLOSED = 2
    PAUSED = 3
    SUSPENDED = 5
    NOT_AVAILABLE = 6


class MarketStatusAction(IntFlag):
    NONE = 0
    PRE_OPEN = 1
    PRE_CROSS = 2
    QUOTING = 3
    CROSS = 4
    ROTATION = 5
    NEW_PRICE_INDICATION = 6
    TRADING = 7
    HALT = 8
    PAUSE = 9
    SUSPEND = 10
    PRE_CLOSE = 11
    CLOSE = 12
    POST_CLOSE = 13
    SHORT_SELL_RESTRICTION_CHANGE = 14
    NOT_AVAILABLE_FOR_TRADING = 15


class OmsType(IntFlag):
    UNSPECIFIED = 0
    NETTING = 1
    HEDGING = 2


class OptionKind(IntFlag):
    CALL = 1
    PUT = 2


class OrderSide(IntFlag):
    NO_ORDER_SIDE = 0
    BUY = 1
    SELL = 2


class OrderStatus(IntFlag):
    INITIALIZED = 1
    DENIED = 2
    EMULATED = 3
    RELEASED = 4
    SUBMITTED = 5
    ACCEPTED = 6
    REJECTED = 7
    CANCELED = 8
    EXPIRED = 9
    TRIGGERED = 10
    PENDING_UPDATE = 11
    PENDING_CANCEL = 12
    PARTIALLY_FILLED = 13
    FILLED = 14
    VOIDED = 15


class OrderType(IntFlag):
    MARKET = 1
    LIMIT = 2
    STOP_MARKET = 3
    STOP_LIMIT = 4
    MARKET_TO_LIMIT = 5
    MARKET_IF_TOUCHED = 6
    LIMIT_IF_TOUCHED = 7
    TRAILING_STOP_MARKET = 8
    TRAILING_STOP_LIMIT = 9


class OtoTriggerMode(IntFlag):
    PARTIAL = 0
    FULL = 1


class PositionAdjustmentType(IntFlag):
    COMMISSION = 1
    FUNDING = 2


class PositionSide(IntFlag):
    NO_POSITION_SIDE = 0
    FLAT = 1
    LONG = 2
    SHORT = 3


class PriceType(IntFlag):
    BID = 1
    ASK = 2
    MID = 3
    LAST = 4
    MARK = 5


class RecordFlag(IntFlag):
    F_LAST = 128
    F_TOB = 64
    F_SNAPSHOT = 32
    F_MBP = 16
    RESERVED_2 = 8
    RESERVED_1 = 4


class TimeInForce(IntFlag):
    GTC = 1
    IOC = 2
    FOK = 3
    GTD = 4
    DAY = 5
    AT_THE_OPEN = 6
    AT_THE_CLOSE = 7


class TradingState(IntFlag):
    ACTIVE = 1
    HALTED = 2
    REDUCING = 3


class TrailingOffsetType(IntFlag):
    NO_TRAILING_OFFSET = 0
    PRICE = 1
    BASIS_POINTS = 2
    TICKS = 3
    PRICE_TIER = 4


class TriggerType(IntFlag):
    NO_TRIGGER = 0
    DEFAULT = 1
    LAST_PRICE = 2
    MARK_PRICE = 3
    INDEX_PRICE = 4
    BID_ASK = 5
    DOUBLE_LAST = 6
    DOUBLE_BID_ASK = 7
    LAST_OR_BID_ASK = 8
    MID_POINT = 9
