import pytest
from unittest.mock import patch, MagicMock

from rate_calculation_service import RateCalculationService


def setup_mocks(mock_db, mock_smtp):
    """Configura los mocks de base de datos y SMTP."""
    mock_conn = MagicMock()
    mock_db.return_value = mock_conn
    mock_smtp_instance = MagicMock()
    mock_smtp.return_value = mock_smtp_instance


class TestRateCalculationServiceMarketRates:

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_market_rate_usd_to_eur(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        rate = service.calculate_rate("USD", "EUR", "SPAIN", 500, "test@test.com")

        # market_rate=1.23, spread=0.02, fee=0.00615 (REGULAR: 0.5%)
        assert rate == pytest.approx(1.25615, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_market_rate_eur_to_usd(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        rate = service.calculate_rate("EUR", "USD", "SPAIN", 500, "test@test.com")

        # market_rate=0.81, spread=0.02, fee=0.00405 (REGULAR: 0.5%)
        assert rate == pytest.approx(0.83405, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_market_rate_usd_to_gbp(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        rate = service.calculate_rate("USD", "GBP", "SPAIN", 500, "test@test.com")

        # market_rate=1.45, spread=0.02, fee=0.00725 (REGULAR: 0.5%)
        assert rate == pytest.approx(1.47725, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_market_rate_gbp_to_usd(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        rate = service.calculate_rate("GBP", "USD", "SPAIN", 500, "test@test.com")

        # market_rate=0.69, spread=0.02, fee=0.00345 (REGULAR: 0.5%)
        assert rate == pytest.approx(0.71345, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_market_rate_eur_to_gbp(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        rate = service.calculate_rate("EUR", "GBP", "SPAIN", 500, "test@test.com")

        # market_rate=1.17, spread=0.02, fee=0.00585 (REGULAR: 0.5%)
        assert rate == pytest.approx(1.19585, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_market_rate_gbp_to_eur(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        rate = service.calculate_rate("GBP", "EUR", "SPAIN", 500, "test@test.com")

        # market_rate=0.85, spread=0.02, fee=0.00425 (REGULAR: 0.5%)
        assert rate == pytest.approx(0.87425, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_unsupported_currency_pair_raises_value_error(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        with pytest.raises(ValueError):
            service.calculate_rate("USD", "JPY", "SPAIN", 500, "test@test.com")



class TestRateCalculationServiceSpreads:

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_spread_for_spain_client(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        # REGULAR client (id=500) from SPAIN: market=1.23, spread=0.02, fee=0.00615
        rate = service.calculate_rate("USD", "EUR", "SPAIN", 500, "test@test.com")

        assert rate == pytest.approx(1.23 + 0.02 + 0.00615, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_spread_for_uk_regular_client(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        # REGULAR client (id=500) from UK: market=1.23, spread=0.015, fee=0.00615
        rate = service.calculate_rate("USD", "EUR", "UK", 500, "test@test.com")

        assert rate == pytest.approx(1.23 + 0.015 + 0.00615, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_spread_for_uk_vip_client(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        # VIP client (id=1500) from UK: market=1.23, spread=0.005, fee=0.0
        rate = service.calculate_rate("USD", "EUR", "UK", 1500, "test@test.com")

        assert rate == pytest.approx(1.23 + 0.005 + 0.0, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_spread_for_uk_new_client(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        # NEW client (id=2500) from UK: market=1.23, spread=0.03, fee=0.0123 (1%)
        rate = service.calculate_rate("USD", "EUR", "UK", 2500, "test@test.com")

        assert rate == pytest.approx(1.23 + 0.03 + 0.0123, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_spread_for_usa_client(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        # REGULAR client (id=500) from USA: market=1.23, spread=0.025, fee=0.00615
        rate = service.calculate_rate("USD", "EUR", "USA", 500, "test@test.com")

        assert rate == pytest.approx(1.23 + 0.025 + 0.00615, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_spread_for_other_country_client(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        # REGULAR client (id=500) from GERMANY (other): market=1.23, spread=0.02, fee=0.00615
        rate = service.calculate_rate("USD", "EUR", "GERMANY", 500, "test@test.com")

        assert rate == pytest.approx(1.23 + 0.02 + 0.00615, rel=1e-5)


class TestRateCalculationServiceFees:

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_fee_is_zero_for_vip_client(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        # VIP client (id=1500): fee = 0.0
        rate = service.calculate_rate("USD", "EUR", "SPAIN", 1500, "test@test.com")

        # market=1.23, spread=0.02, fee=0.0
        assert rate == pytest.approx(1.23 + 0.02 + 0.0, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_fee_is_one_percent_for_new_client(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        # NEW client (id=2500): fee = market_rate * 0.01 = 1.23 * 0.01 = 0.0123
        rate = service.calculate_rate("USD", "EUR", "SPAIN", 2500, "test@test.com")

        # market=1.23, spread=0.02, fee=0.0123
        assert rate == pytest.approx(1.23 + 0.02 + 0.0123, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_fee_is_half_percent_for_regular_client(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)
        service = RateCalculationService()

        # REGULAR client (id=500): fee = market_rate * 0.005 = 1.23 * 0.005 = 0.00615
        rate = service.calculate_rate("USD", "EUR", "SPAIN", 500, "test@test.com")

        # market=1.23, spread=0.02, fee=0.00615
        assert rate == pytest.approx(1.23 + 0.02 + 0.00615, rel=1e-5)


class TestRateCalculationServiceIntegration:

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_complete_flow_vip_uk_client_usd_to_gbp(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)

        service = RateCalculationService()
        rate = service.calculate_rate("USD", "GBP", "UK", 1500, "vip@example.com")

        # VIP from UK: market=1.45, spread=0.005, fee=0.0
        expected_rate = 1.45 + 0.005 + 0.0
        assert rate == pytest.approx(expected_rate, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_complete_flow_new_usa_client_eur_to_gbp(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)

        service = RateCalculationService()
        rate = service.calculate_rate("EUR", "GBP", "USA", 2500, "new@example.com")

        # NEW from USA: market=1.17, spread=0.025, fee=0.0117 (1%)
        expected_rate = 1.17 + 0.025 + 0.0117
        assert rate == pytest.approx(expected_rate, rel=1e-5)

    @patch('rate_calculation_service.smtplib.SMTP')
    @patch('rate_calculation_service.sqlite3.connect')
    def test_complete_flow_regular_spain_client_gbp_to_eur(self, mock_db, mock_smtp):
        setup_mocks(mock_db, mock_smtp)

        service = RateCalculationService()
        rate = service.calculate_rate("GBP", "EUR", "SPAIN", 500, "regular@example.com")

        # REGULAR from SPAIN: market=0.85, spread=0.02, fee=0.00425 (0.5%)
        expected_rate = 0.85 + 0.02 + 0.00425
        assert rate == pytest.approx(expected_rate, rel=1e-5)


