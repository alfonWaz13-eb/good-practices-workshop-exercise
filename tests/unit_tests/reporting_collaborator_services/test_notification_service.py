import pytest
from unittest.mock import patch, MagicMock

from reporting_collaborator_services.notification_service import EmailNotificationService


class TestEmailNotificationService:

    def setup_method(self):
        self.service = EmailNotificationService(smtp_host="test.smtp.com", smtp_port=25)
        self.mock_smtp_instance = MagicMock()

    @patch('smtplib.SMTP')
    def test_send_rate_notification_creates_smtp_connection_with_correct_host_and_port(self, mock_smtp):
        mock_smtp.return_value = self.mock_smtp_instance

        self.service.send_rate_notification("client@test.com", "USD", "EUR", 1.25)

        mock_smtp.assert_called_once_with("test.smtp.com", 25)

    @patch('smtplib.SMTP')
    def test_send_rate_notification_sends_email_from_correct_address(self, mock_smtp):
        mock_smtp.return_value = self.mock_smtp_instance

        self.service.send_rate_notification("client@test.com", "USD", "EUR", 1.25)

        call_args = self.mock_smtp_instance.sendmail.call_args[0]
        assert call_args[0] == "no-reply@ebury.com"

    @patch('smtplib.SMTP')
    def test_send_rate_notification_sends_email_to_correct_client_address(self, mock_smtp):
        mock_smtp.return_value = self.mock_smtp_instance

        self.service.send_rate_notification("client@test.com", "USD", "EUR", 1.25)

        call_args = self.mock_smtp_instance.sendmail.call_args[0]
        assert call_args[1] == "client@test.com"

    @patch('smtplib.SMTP')
    def test_send_rate_notification_includes_currency_pair_in_message(self, mock_smtp):
        mock_smtp.return_value = self.mock_smtp_instance

        self.service.send_rate_notification("client@test.com", "USD", "EUR", 1.25)

        call_args = self.mock_smtp_instance.sendmail.call_args[0]
        message = call_args[2]
        assert "USD/EUR" in message

    @patch('smtplib.SMTP')
    def test_send_rate_notification_includes_final_rate_in_message(self, mock_smtp):
        mock_smtp.return_value = self.mock_smtp_instance

        self.service.send_rate_notification("client@test.com", "USD", "EUR", 1.25)

        call_args = self.mock_smtp_instance.sendmail.call_args[0]
        message = call_args[2]
        assert "1.25" in message

    @patch('smtplib.SMTP')
    def test_send_rate_notification_quits_smtp_connection(self, mock_smtp):
        mock_smtp.return_value = self.mock_smtp_instance

        self.service.send_rate_notification("client@test.com", "USD", "EUR", 1.25)

        self.mock_smtp_instance.quit.assert_called_once()

    @patch('smtplib.SMTP')
    def test_send_rate_notification_handles_smtp_exception_gracefully(self, mock_smtp):
        mock_smtp.side_effect = Exception("SMTP connection failed")

        self.service.send_rate_notification("client@test.com", "USD", "EUR", 1.25)

    def test_service_initializes_with_default_host_and_port(self):
        service = EmailNotificationService()
        assert service._smtp_host == "smtp.ebury.com"
        assert service._smtp_port == 587

    def test_service_initializes_with_custom_host_and_port(self):
        service = EmailNotificationService(smtp_host="custom.smtp.com", smtp_port=465)
        assert service._smtp_host == "custom.smtp.com"
        assert service._smtp_port == 465

