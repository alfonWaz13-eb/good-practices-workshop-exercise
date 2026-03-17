import pytest

from fx_collaborator_services.fee_calculator import (
    VipFeeCalculatorServiceStrategy,
    NewClientFeeCalculatorServiceStrategy,
    RegularFeeCalculatorServiceStrategy,
)


class TestVipFeeCalculatorServiceStrategy:

    def setup_method(self):
        self.strategy = VipFeeCalculatorServiceStrategy()

    def test_get_fee_returns_zero_for_any_market_rate(self):
        assert self.strategy.get_fee(1.23) == 0.0

    def test_get_fee_returns_zero_for_high_market_rate(self):
        assert self.strategy.get_fee(100.0) == 0.0

    def test_get_fee_returns_zero_for_low_market_rate(self):
        assert self.strategy.get_fee(0.01) == 0.0


class TestNewClientFeeCalculatorServiceStrategy:

    def setup_method(self):
        self.strategy = NewClientFeeCalculatorServiceStrategy()

    def test_get_fee_returns_one_percent_of_market_rate(self):
        assert self.strategy.get_fee(1.23) == pytest.approx(0.0123, rel=1e-5)

    def test_get_fee_returns_one_percent_for_high_market_rate(self):
        assert self.strategy.get_fee(100.0) == pytest.approx(1.0, rel=1e-5)

    def test_get_fee_returns_one_percent_for_low_market_rate(self):
        assert self.strategy.get_fee(0.50) == pytest.approx(0.005, rel=1e-5)


class TestRegularFeeCalculatorServiceStrategy:

    def setup_method(self):
        self.strategy = RegularFeeCalculatorServiceStrategy()

    def test_get_fee_returns_half_percent_of_market_rate(self):
        assert self.strategy.get_fee(1.23) == pytest.approx(0.00615, rel=1e-5)

    def test_get_fee_returns_half_percent_for_high_market_rate(self):
        assert self.strategy.get_fee(100.0) == pytest.approx(0.5, rel=1e-5)

    def test_get_fee_returns_half_percent_for_low_market_rate(self):
        assert self.strategy.get_fee(0.50) == pytest.approx(0.0025, rel=1e-5)

