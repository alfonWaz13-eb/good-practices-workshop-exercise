import pytest

from repositories.excel_file_clients_repository import ExcelFileClientsRepository
from constants.client_types import REGULAR, VIP, NEW


class TestExcelFileClientsRepository:

    def setup_method(self):
        self.repository = ExcelFileClientsRepository()

    def test_get_client_type_returns_regular_for_client_id_below_1000(self):
        assert self.repository.get_client_type(500) == REGULAR

    def test_get_client_type_returns_regular_for_client_id_zero(self):
        assert self.repository.get_client_type(0) == REGULAR

    def test_get_client_type_returns_regular_for_client_id_999(self):
        assert self.repository.get_client_type(999) == REGULAR

    def test_get_client_type_returns_vip_for_client_id_1000(self):
        assert self.repository.get_client_type(1000) == VIP

    def test_get_client_type_returns_vip_for_client_id_between_1000_and_2000(self):
        assert self.repository.get_client_type(1500) == VIP

    def test_get_client_type_returns_vip_for_client_id_1999(self):
        assert self.repository.get_client_type(1999) == VIP

    def test_get_client_type_returns_new_for_client_id_2000(self):
        assert self.repository.get_client_type(2000) == NEW

    def test_get_client_type_returns_new_for_client_id_above_2000(self):
        assert self.repository.get_client_type(2500) == NEW

    def test_get_client_type_returns_new_for_very_high_client_id(self):
        assert self.repository.get_client_type(999999) == NEW

