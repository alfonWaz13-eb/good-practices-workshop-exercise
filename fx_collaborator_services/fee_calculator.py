from abc import ABC, abstractmethod


class FeeCalculatorServiceStrategy(ABC):

    @abstractmethod
    def get_fee(self, market_rate: float) -> float:
        raise NotImplementedError


class VipFeeCalculatorServiceStrategy(FeeCalculatorServiceStrategy):
    def get_fee(self, market_rate: float) -> float:
        return 0.0


class NewClientFeeCalculatorServiceStrategy(FeeCalculatorServiceStrategy):
    def get_fee(self, market_rate: float) -> float:
        return market_rate * 0.01


class RegularFeeCalculatorServiceStrategy(FeeCalculatorServiceStrategy):
    def get_fee(self, market_rate: float) -> float:
        return market_rate * 0.005

