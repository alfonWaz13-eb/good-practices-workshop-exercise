from repositories.excel_file_clients_repository import ExcelFileClientsRepository
from repositories.rate_repository import RateRepository, SqliteRateRepository
from fx_collaborator_services.fee_calculator import (FeeCalculatorServiceStrategy,
                                                     RegularFeeCalculatorServiceStrategy,
                                                     VipFeeCalculatorServiceStrategy,
                                                     NewClientFeeCalculatorServiceStrategy)
from fx_collaborator_services.market_rate_provider import MarketRateProvider, InternalMarketRateProvider
from fx_collaborator_services.spread_calculator import (SpreadCalculatorServiceStrategy,
                                                        DefaultStrategy, SpainStrategy,
                                                        UKStrategy, USAStrategy)
from reporting_collaborator_services.notification_service import NotificationService, EmailNotificationService
from reporting_collaborator_services.reports_logger import RateReportLogger
from constants.countries import SPAIN, UNITED_KINGDOM, UNITED_STATES_OF_AMERICA
from constants.client_types import VIP, NEW, REGULAR


class RateCalculationService:

    SPREAD_STRATEGIES: dict[str, SpreadCalculatorServiceStrategy] = {
        SPAIN: SpainStrategy(),
        UNITED_KINGDOM: UKStrategy(),
        UNITED_STATES_OF_AMERICA: USAStrategy(),
    }

    FEE_STRATEGIES: dict[str, FeeCalculatorServiceStrategy] = {
        VIP: VipFeeCalculatorServiceStrategy(),
        NEW: NewClientFeeCalculatorServiceStrategy(),
        REGULAR: RegularFeeCalculatorServiceStrategy(),
    }

    DEFAULT_SPREAD_STRATEGY = DefaultStrategy()

    def __init__(
        self,
        clients_repository: ExcelFileClientsRepository = None,
        rate_repository: RateRepository = None,
        market_rate_provider: MarketRateProvider = None,
        notification_service: NotificationService = None,
        report_logger: RateReportLogger = None,
    ):
        self._clients_repository = clients_repository or ExcelFileClientsRepository()
        self._rate_repository = rate_repository or SqliteRateRepository()
        self._market_rate_provider = market_rate_provider or InternalMarketRateProvider()
        self._notification_service = notification_service or EmailNotificationService()
        self._report_logger = report_logger or RateReportLogger()

    def calculate_rate(self, sell_currency: str, buy_currency: str, client_origin: str, client_id: int, client_email: str) -> float:

        client_type = self._clients_repository.get_client_type(client_id)

        market_rate = self._market_rate_provider.get_rate(sell_currency, buy_currency)

        spread_strategy = self.SPREAD_STRATEGIES.get(client_origin, self.DEFAULT_SPREAD_STRATEGY)
        spread = spread_strategy.get_spread(client_type)

        fee_strategy = self.FEE_STRATEGIES[client_type]
        fee = fee_strategy.get_fee(market_rate)

        final_rate = market_rate + spread + fee

        self._rate_repository.save_rate_calculation(sell_currency, buy_currency, market_rate, final_rate, client_id)
        self._notification_service.send_rate_notification(client_email, sell_currency, buy_currency, final_rate)
        self._report_logger.log(client_id, client_origin, sell_currency, buy_currency, market_rate, spread, fee, final_rate)

        return final_rate
