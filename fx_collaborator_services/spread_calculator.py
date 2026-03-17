from abc import ABC, abstractmethod

from constants.client_types import NEW, VIP, REGULAR


class SpreadCalculatorServiceStrategy(ABC):

    @abstractmethod
    def get_spread(self, client_type: str) -> float:
        raise NotImplementedError


class SpainStrategy(SpreadCalculatorServiceStrategy):
    def get_spread(self, client_type: str) -> float:
        return 0.02


class UKStrategy(SpreadCalculatorServiceStrategy):
    SPREADS = {
        VIP: 0.005,
        NEW: 0.03,
        REGULAR: 0.015,
    }

    def get_spread(self, client_type: str) -> float:
        return self.SPREADS.get(client_type, 0.015)


class USAStrategy(SpreadCalculatorServiceStrategy):
    def get_spread(self, client_type: str) -> float:
        return 0.025


class DefaultStrategy(SpreadCalculatorServiceStrategy):
    def get_spread(self, client_type: str) -> float:
        return 0.02
