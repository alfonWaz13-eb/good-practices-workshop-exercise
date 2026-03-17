from datetime import datetime


class RateReportLogger:

    REPORT_TEMPLATE = ("[REPORT {now}] "
                       "Client {client_id} ({client_origin}) | "
                       "{sell_currency}/{buy_currency} | "
                       "market={market_rate} spread={spread} fee={fee} final={final_rate}")

    def log(
        self,
        client_id: int,
        client_origin: str,
        sell_currency: str,
        buy_currency: str,
        market_rate: float,
        spread: float,
        fee: float,
        final_rate: float,
    ) -> None:
        print(
            self.REPORT_TEMPLATE.format(
                now=datetime.now(),
                client_id=client_id,
                client_origin=client_origin,
                sell_currency=sell_currency,
                buy_currency=buy_currency,
                market_rate=market_rate,
                spread=spread,
                fee=fee,
                final_rate=final_rate,
            )
        )