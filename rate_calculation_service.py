import smtplib
import sqlite3
from datetime import datetime

from repositories.excel_file_clients_repository import ExcelFileClientsRepository


class RateCalculationService:

    def calculate_rate(self, sell_currency: str, buy_currency: str, client_origin: str, client_id: int, client_email: str) -> float:

        # Calculate market rate
        if sell_currency == "USD" and buy_currency == "EUR":
            market_rate = 1.23
        elif sell_currency == "EUR" and buy_currency == "USD":
            market_rate = 0.81
        elif sell_currency == "USD" and buy_currency == "GBP":
            market_rate = 1.45
        elif sell_currency == "GBP" and buy_currency == "USD":
            market_rate = 0.69
        elif sell_currency == "EUR" and buy_currency == "GBP":
            market_rate = 1.17
        elif sell_currency == "GBP" and buy_currency == "EUR":
            market_rate = 0.85
        else:
            raise ValueError(f"Unsupported currency pair: {sell_currency}/{buy_currency}")

        # Determine client type
        client_type = ExcelFileClientsRepository().get_client_type(client_id)

        # Calculate spread
        if client_origin == "SPAIN":
            spread = 0.02
        elif client_origin == "UK":
            if client_type == "VIP":
                spread = 0.005
            elif client_type == "NEW":
                spread = 0.03
            else:
                spread = 0.015
        elif client_origin == "USA":
            spread = 0.025
        else:
            spread = 0.02

        # Calculate fee
        if client_type == "VIP":
            fee = 0.0
        elif client_type == "NEW":
            fee = market_rate * 0.01
        else:
            fee = market_rate * 0.005

        final_rate = market_rate + spread + fee

        # Save to database
        conn = sqlite3.connect("rates.db")
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO rate_calculations (sell_currency, buy_currency, market_rate, final_rate, client_id, timestamp) VALUES (?, ?, ?, ?, ?, ?)",
            (sell_currency, buy_currency, market_rate, final_rate, client_id, datetime.now().isoformat())
        )
        conn.commit()
        conn.close()

        # Send email notification
        try:
            server = smtplib.SMTP("smtp.ebury.com", 587)
            server.sendmail(
                "no-reply@ebury.com",
                client_email,
                f"Subject: Your rate\n\nYour rate for {sell_currency}/{buy_currency} is {final_rate}"
            )
            server.quit()
        except Exception as e:
            print(f"Failed to send email: {e}")

        # Generate report
        print(f"[REPORT {datetime.now()}] Client {client_id} ({client_origin}) | {sell_currency}/{buy_currency} | market={market_rate} spread={spread} fee={fee} final={final_rate}")

        return final_rate
