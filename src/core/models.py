from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class StockData:
    symbol: str
    name: str
    price: float
    change: float
    percent_change: str
    volume: str
    avg_vol_3m: str
    market_cap: str
    pe_ratio: str
    fifty_two_wk_change: str
    
    # Detalle adicional (Paso 2)
    previous_close: Optional[str] = None
    open_price: Optional[str] = None
    bid: Optional[str] = None
    ask: Optional[str] = None
    day_range: Optional[str] = None
    fifty_two_week_range: Optional[str] = None
    detailed_volume: Optional[str] = None
    avg_volume: Optional[str] = None
    market_cap_detailed: Optional[str] = None
    beta_5y_monthly: Optional[str] = None
    pe_ratio_ttm: Optional[str] = None
    eps_ttm: Optional[str] = None
    earnings_date: Optional[str] = None
    forward_dividend_yield: Optional[str] = None
    ex_dividend_date: Optional[str] = None
    one_year_target_est: Optional[str] = None

@dataclass
class ExtractionResult:
    module_name: str
    timestamp: datetime = field(default_factory=datetime.now)
    data: List[StockData] = field(default_factory=list)
    status: str = "success"
    error_message: Optional[str] = None
