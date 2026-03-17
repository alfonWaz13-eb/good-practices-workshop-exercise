import pytest
from unittest.mock import patch, MagicMock

from repositories.rate_repository import SqliteRateRepository


class TestSqliteRateRepository:

    def setup_method(self):
        self.repository = SqliteRateRepository(db_path=":memory:")
        self.mock_conn = MagicMock()
        self.mock_cursor = MagicMock()
        self.mock_conn.cursor.return_value = self.mock_cursor

    @patch('sqlite3.connect')
    def test_save_rate_calculation_connects_to_database(self, mock_connect):
        mock_connect.return_value = self.mock_conn

        self.repository.save_rate_calculation("USD", "EUR", 1.23, 1.25, 500)

        mock_connect.assert_called_once_with(":memory:")

    @patch('sqlite3.connect')
    def test_save_rate_calculation_executes_insert_query(self, mock_connect):
        mock_connect.return_value = self.mock_conn

        self.repository.save_rate_calculation("USD", "EUR", 1.23, 1.25, 500)

        self.mock_cursor.execute.assert_called_once()
        call_args = self.mock_cursor.execute.call_args
        assert "INSERT INTO rate_calculations" in call_args[0][0]

    @patch('sqlite3.connect')
    def test_save_rate_calculation_passes_correct_values_to_query(self, mock_connect):
        mock_connect.return_value = self.mock_conn

        self.repository.save_rate_calculation("USD", "EUR", 1.23, 1.25, 500)

        call_args = self.mock_cursor.execute.call_args[0][1]
        assert call_args[0] == "USD"
        assert call_args[1] == "EUR"
        assert call_args[2] == 1.23
        assert call_args[3] == 1.25
        assert call_args[4] == 500

    @patch('sqlite3.connect')
    def test_save_rate_calculation_commits_transaction(self, mock_connect):
        mock_connect.return_value = self.mock_conn

        self.repository.save_rate_calculation("USD", "EUR", 1.23, 1.25, 500)

        self.mock_conn.commit.assert_called_once()

    @patch('sqlite3.connect')
    def test_save_rate_calculation_closes_connection(self, mock_connect):
        mock_connect.return_value = self.mock_conn

        self.repository.save_rate_calculation("USD", "EUR", 1.23, 1.25, 500)

        self.mock_conn.close.assert_called_once()

    def test_repository_initializes_with_default_db_path(self):
        repository = SqliteRateRepository()
        assert repository._db_path == "rates.db"

    def test_repository_initializes_with_custom_db_path(self):
        repository = SqliteRateRepository(db_path="custom.db")
        assert repository._db_path == "custom.db"

