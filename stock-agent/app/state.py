from typing import TypedDict, Optional, Dict, Any


class StockState(TypedDict, total=False):

    user_query: str

    symbol: str

    intent: str

    market_data: Dict[str, Any]

    final_response: str

    error: Optional[str]