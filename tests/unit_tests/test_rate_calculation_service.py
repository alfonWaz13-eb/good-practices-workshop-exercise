import pytest
from unittest.mock import MagicMock

from constants.currencies import EUR, USD
from rate_calculation_service import RateCalculationService
from constants.client_types import REGULAR
from constants.countries import SPAIN


class TestRateCalculationService:

    def setup_method(self):
        self.clients_repository = MagicMock()
        self.rate_repository = MagicMock()
        self.market_rate_provider = MagicMock()
        self.notification_service = MagicMock()
        self.report_logger = MagicMock()

        self.service = RateCalculationService(
            clients_repository=self.clients_repository,
            rate_repository=self.rate_repository,
            market_rate_provider=self.market_rate_provider,
            notification_service=self.notification_service,
            report_logger=self.report_logger,
        )

        self.sell_currency = USD
        self.buy_currency = EUR
        self.client_id = 123
        self.client_email = "client@example.com"
        self.client_origin = SPAIN

        self.clients_repository.get_client_type.return_value = REGULAR
        self.market_rate_provider.get_rate.return_value = 1.0

    def test_calculate_rate_calls_clients_repository_with_correct_client_id(self):
        self.service.calculate_rate(
            self.sell_currency, self.buy_currency, self.client_origin, self.client_id, self.client_email
        )

        self.clients_repository.get_client_type.assert_called_once_with(self.client_id)

    def test_calculate_rate_calls_market_rate_provider_with_correct_currencies(self):
        self.service.calculate_rate(
            self.sell_currency, self.buy_currency, self.client_origin, self.client_id, self.client_email
        )

        self.market_rate_provider.get_rate.assert_called_once_with(self.sell_currency, self.buy_currency)

    def test_calculate_rate_returns_sum_of_market_rate_spread_and_fee(self):
        self.market_rate_provider.get_rate.return_value = 1.0
        self.clients_repository.get_client_type.return_value = REGULAR
        spread = 0.02
        fee = 1.0 * 0.005

        result = self.service.calculate_rate(
            self.sell_currency, self.buy_currency, self.client_origin, self.client_id, self.client_email
        )

        assert result == 1.0 + spread + fee

    def test_calculate_rate_saves_rate_to_repository(self):
        self.service.calculate_rate(
            self.sell_currency, self.buy_currency, self.client_origin, self.client_id, self.client_email
        )

        self.rate_repository.save_rate_calculation.assert_called_once()

    def test_calculate_rate_sends_notification_to_client(self):
        self.service.calculate_rate(
            self.sell_currency, self.buy_currency, self.client_origin, self.client_id, self.client_email
        )

        self.notification_service.send_rate_notification.assert_called_once()

    def test_calculate_rate_logs_report(self):
        self.service.calculate_rate(
            self.sell_currency, self.buy_currency, self.client_origin, self.client_id, self.client_email
        )

        self.report_logger.log.assert_called_once()
