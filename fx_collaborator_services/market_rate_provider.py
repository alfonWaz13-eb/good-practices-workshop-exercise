from abc import ABC, abstractmethod

from constants.currencies import USD, EUR, GBP


class MarketRateProvider(ABC):

    @abstractmethod
    def get_rate(self, sell_currency: str, buy_currency: str) -> float:
        raise NotImplementedError


class InternalMarketRateProvider(MarketRateProvider):

    RATES = {
        (USD, EUR): 1.23,
        (EUR, USD): 0.81,
        (USD, GBP): 1.45,
        (GBP, USD): 0.69,
        (EUR, GBP): 1.17,
        (GBP, EUR): 0.85,
    }

    def get_rate(self, sell_currency: str, buy_currency: str) -> float:
        rate = self.RATES.get((sell_currency, buy_currency))
        if rate is None:
            raise ValueError(f"Unsupported currency pair: {sell_currency}/{buy_currency}")
        return rate
