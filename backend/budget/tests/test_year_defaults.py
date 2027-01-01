from datetime import datetime, timezone
from unittest.mock import patch

from django.test import SimpleTestCase

from budget.models import (
    AnnualExpenseEntry,
    AnnualExpenseMonthlyCheckin,
    AnnualIncomeEntry,
    AnnualIncomeMonthlyCheckin,
)
from net_worth.models import LiquidityMonthlyCheckin


class FiscalYearDefaultsTests(SimpleTestCase):
    def test_default_tracks_the_current_year(self):
        models = (
            AnnualExpenseEntry,
            AnnualExpenseMonthlyCheckin,
            AnnualIncomeEntry,
            AnnualIncomeMonthlyCheckin,
            LiquidityMonthlyCheckin,
        )
        for year in (2026, 2027):
            with patch(
                "core.year_defaults.timezone.now",
                return_value=datetime(year, 1, 1, tzinfo=timezone.utc),
            ):
                for model in models:
                    with self.subTest(model=model.__name__, year=year):
                        self.assertEqual(model._meta.get_field("fiscal_year").get_default(), year)
