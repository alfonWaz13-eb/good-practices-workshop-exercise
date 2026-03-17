import pytest

from fx_collaborator_services.spread_calculator import (
    SpainStrategy,
    UKStrategy,
    USAStrategy,
    DefaultStrategy,
)
from constants.client_types import VIP, NEW, REGULAR


class TestSpainStrategy:

    def setup_method(self):
        self.strategy = SpainStrategy()

    def test_get_spread_returns_fixed_spread_for_vip_client(self):
        assert self.strategy.get_spread(VIP) == 0.02

    def test_get_spread_returns_fixed_spread_for_new_client(self):
        assert self.strategy.get_spread(NEW) == 0.02

    def test_get_spread_returns_fixed_spread_for_regular_client(self):
        assert self.strategy.get_spread(REGULAR) == 0.02

    def test_get_spread_returns_fixed_spread_for_unknown_client_type(self):
        assert self.strategy.get_spread("UNKNOWN") == 0.02


class TestUKStrategy:

    def setup_method(self):
        self.strategy = UKStrategy()

    def test_get_spread_returns_lowest_spread_for_vip_client(self):
        assert self.strategy.get_spread(VIP) == 0.005

    def test_get_spread_returns_highest_spread_for_new_client(self):
        assert self.strategy.get_spread(NEW) == 0.03

    def test_get_spread_returns_medium_spread_for_regular_client(self):
        assert self.strategy.get_spread(REGULAR) == 0.015

    def test_get_spread_returns_default_spread_for_unknown_client_type(self):
        assert self.strategy.get_spread("UNKNOWN") == 0.015


class TestUSAStrategy:

    def setup_method(self):
        self.strategy = USAStrategy()

    def test_get_spread_returns_fixed_spread_for_vip_client(self):
        assert self.strategy.get_spread(VIP) == 0.025

    def test_get_spread_returns_fixed_spread_for_new_client(self):
        assert self.strategy.get_spread(NEW) == 0.025

    def test_get_spread_returns_fixed_spread_for_regular_client(self):
        assert self.strategy.get_spread(REGULAR) == 0.025

    def test_get_spread_returns_fixed_spread_for_unknown_client_type(self):
        assert self.strategy.get_spread("UNKNOWN") == 0.025


class TestDefaultStrategy:

    def setup_method(self):
        self.strategy = DefaultStrategy()

    def test_get_spread_returns_default_spread_for_vip_client(self):
        assert self.strategy.get_spread(VIP) == 0.02

    def test_get_spread_returns_default_spread_for_new_client(self):
        assert self.strategy.get_spread(NEW) == 0.02

    def test_get_spread_returns_default_spread_for_regular_client(self):
        assert self.strategy.get_spread(REGULAR) == 0.02

    def test_get_spread_returns_default_spread_for_unknown_client_type(self):
        assert self.strategy.get_spread("UNKNOWN") == 0.02

