from abc import ABC, abstractmethod


class NotificationService(ABC):
    """D - Dependency Inversion: abstracts the notification channel."""

    @abstractmethod
    def send_rate_notification(self, client_email: str, sell_currency: str, buy_currency: str, final_rate: float) -> None:
        raise NotImplementedError


class EmailNotificationService(NotificationService):

    FROM_ADDRESS = "no-reply@ebury.com"
    SUBJECT = "Your rate"
    MESSAGE_TEMPLATE = "Subject: {subject}\n\nYour rate for {sell_currency}/{buy_currency} is {final_rate}"

    def __init__(self, smtp_host: str = "smtp.ebury.com", smtp_port: int = 587):
        self._smtp_host = smtp_host
        self._smtp_port = smtp_port

    def send_rate_notification(self, client_address: str, sell_currency: str, buy_currency: str, final_rate: float) -> None:
        import smtplib

        try:
            server = smtplib.SMTP(self._smtp_host, self._smtp_port)
            server.sendmail(
                self.FROM_ADDRESS,
                client_address,
                self.MESSAGE_TEMPLATE.format(subject=self.SUBJECT, sell_currency=sell_currency, buy_currency=buy_currency, final_rate=final_rate),
            )
            server.quit()
        except Exception as e:
            print(f"Failed to send email: {e}")
