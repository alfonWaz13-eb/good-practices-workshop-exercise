from constants.client_types import REGULAR, VIP, NEW


class ExcelFileClientsRepository:
    def get_client_type(self, client_id: int) -> str:
        """We suppose it searches for the client type in an Excel file, but here we just hardcode it."""
        if client_id < 1000:
            return REGULAR
        if client_id < 2000:
            return VIP
        return NEW
