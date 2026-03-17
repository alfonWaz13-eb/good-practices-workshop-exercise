import pytest
from unittest.mock import patch

from reporting_collaborator_services.reports_logger import RateReportLogger


class TestRateReportLogger:

    def setup_method(self):
        self.logger = RateReportLogger()

    @patch('builtins.print')
    def test_log_prints_report_with_client_id(self, mock_print):
        self.logger.log(
            client_id=500,
            client_origin="SPAIN",
            sell_currency="USD",
            buy_currency="EUR",
            market_rate=1.23,
            spread=0.02,
            fee=0.00615,
            final_rate=1.25615,
        )

        mock_print.assert_called_once()
        printed_message = mock_print.call_args[0][0]
        assert "500" in printed_message

    @patch('builtins.print')
    def test_log_prints_report_with_client_origin(self, mock_print):
        self.logger.log(
            client_id=500,
            client_origin="SPAIN",
            sell_currency="USD",
            buy_currency="EUR",
            market_rate=1.23,
            spread=0.02,
            fee=0.00615,
            final_rate=1.25615,
        )

        printed_message = mock_print.call_args[0][0]
        assert "SPAIN" in printed_message

    @patch('builtins.print')
    def test_log_prints_report_with_currency_pair(self, mock_print):
        self.logger.log(
            client_id=500,
            client_origin="SPAIN",
            sell_currency="USD",
            buy_currency="EUR",
            market_rate=1.23,
            spread=0.02,
            fee=0.00615,
            final_rate=1.25615,
        )

        printed_message = mock_print.call_args[0][0]
        assert "USD/EUR" in printed_message

    @patch('builtins.print')
    def test_log_prints_report_with_market_rate(self, mock_print):
        self.logger.log(
            client_id=500,
            client_origin="SPAIN",
            sell_currency="USD",
            buy_currency="EUR",
            market_rate=1.23,
            spread=0.02,
            fee=0.00615,
            final_rate=1.25615,
        )

        printed_message = mock_print.call_args[0][0]
        assert "market=1.23" in printed_message

    @patch('builtins.print')
    def test_log_prints_report_with_spread(self, mock_print):
        self.logger.log(
            client_id=500,
            client_origin="SPAIN",
            sell_currency="USD",
            buy_currency="EUR",
            market_rate=1.23,
            spread=0.02,
            fee=0.00615,
            final_rate=1.25615,
        )

        printed_message = mock_print.call_args[0][0]
        assert "spread=0.02" in printed_message

    @patch('builtins.print')
    def test_log_prints_report_with_fee(self, mock_print):
        self.logger.log(
            client_id=500,
            client_origin="SPAIN",
            sell_currency="USD",
            buy_currency="EUR",
            market_rate=1.23,
            spread=0.02,
            fee=0.00615,
            final_rate=1.25615,
        )

        printed_message = mock_print.call_args[0][0]
        assert "fee=0.00615" in printed_message

    @patch('builtins.print')
    def test_log_prints_report_with_final_rate(self, mock_print):
        self.logger.log(
            client_id=500,
            client_origin="SPAIN",
            sell_currency="USD",
            buy_currency="EUR",
            market_rate=1.23,
            spread=0.02,
            fee=0.00615,
            final_rate=1.25615,
        )

        printed_message = mock_print.call_args[0][0]
        assert "final=1.25615" in printed_message

    @patch('builtins.print')
    def test_log_prints_report_with_report_prefix(self, mock_print):
        self.logger.log(
            client_id=500,
            client_origin="SPAIN",
            sell_currency="USD",
            buy_currency="EUR",
            market_rate=1.23,
            spread=0.02,
            fee=0.00615,
            final_rate=1.25615,
        )

        printed_message = mock_print.call_args[0][0]
        assert "[REPORT" in printed_message

