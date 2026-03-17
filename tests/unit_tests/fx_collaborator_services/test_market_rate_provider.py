import pytest

from fx_collaborator_services.market_rate_provider import InternalMarketRateProvider
from constants.currencies import USD, EUR, GBP


class TestInternalMarketRateProvider:

    def setup_method(self):
        self.provider = InternalMarketRateProvider()

    def test_get_rate_for_usd_to_eur_returns_correct_rate(self):
        assert self.provider.get_rate(USD, EUR) == 1.23

    def test_get_rate_for_eur_to_usd_returns_correct_rate(self):
        assert self.provider.get_rate(EUR, USD) == 0.81

    def test_get_rate_for_usd_to_gbp_returns_correct_rate(self):
        assert self.provider.get_rate(USD, GBP) == 1.45

    def test_get_rate_for_gbp_to_usd_returns_correct_rate(self):
        assert self.provider.get_rate(GBP, USD) == 0.69

    def test_get_rate_for_eur_to_gbp_returns_correct_rate(self):
        assert self.provider.get_rate(EUR, GBP) == 1.17

    def test_get_rate_for_gbp_to_eur_returns_correct_rate(self):
        assert self.provider.get_rate(GBP, EUR) == 0.85

    def test_get_rate_raises_value_error_for_unsupported_currency_pair(self):
        with pytest.raises(ValueError) as exc_info:
            self.provider.get_rate(USD, "JPY")
        assert "Unsupported currency pair: USD/JPY" in str(exc_info.value)

    def test_get_rate_raises_value_error_for_same_currency(self):
        with pytest.raises(ValueError) as exc_info:
            self.provider.get_rate(USD, USD)
        assert "Unsupported currency pair: USD/USD" in str(exc_info.value)

    def test_get_rate_raises_value_error_for_unknown_sell_currency(self):
        with pytest.raises(ValueError) as exc_info:
            self.provider.get_rate("XXX", EUR)
        assert "Unsupported currency pair: XXX/EUR" in str(exc_info.value)

