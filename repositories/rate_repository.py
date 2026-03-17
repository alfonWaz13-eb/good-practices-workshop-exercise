from abc import ABC, abstractmethod


class RateRepository(ABC):

    @abstractmethod
    def save_rate_calculation(
        self,
        sell_currency: str,
        buy_currency: str,
        market_rate: float,
        final_rate: float,
        client_id: int,
    ) -> None:
        raise NotImplementedError


class SqliteRateRepository(RateRepository):

    def __init__(self, db_path: str = "rates.db"):
        self._db_path = db_path

    def save_rate_calculation(
        self,
        sell_currency: str,
        buy_currency: str,
        market_rate: float,
        final_rate: float,
        client_id: int,
    ) -> None:
        import sqlite3
        from datetime import datetime

        conn = sqlite3.connect(self._db_path)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO rate_calculations "
            "(sell_currency, buy_currency, market_rate, final_rate, client_id, timestamp) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (sell_currency, buy_currency, market_rate, final_rate, client_id, datetime.now().isoformat()),
        )
        conn.commit()
        conn.close()

