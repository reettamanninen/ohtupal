import unittest
from statistics_service import StatisticsService
from player import Player

class PlayerReaderStub:
    def get_players(self):
        return [
            Player("Semenko", "EDM", 4, 12),
            Player("Lemieux", "PIT", 45, 54),
            Player("Kurri",   "EDM", 37, 53),
            Player("Yzerman", "DET", 42, 56),
            Player("Gretzky", "EDM", 35, 89)
        ]

class TestStatisticsService(unittest.TestCase):
    def setUp(self):
        # annetaan StatisticsService-luokan oliolle "stub"-luokan olio
        self.stats = StatisticsService(
            PlayerReaderStub()
        )

    def test_pelaaja_loytyy(self):
        self.assertEqual(self.stats.search("Semenko").name, "Semenko")

    def test_palauttaa_none(self):
        self.assertIsNone(self.stats.search("Selänne"))

    def test_oikea_tiimi(self):
        self.assertEqual(len(self.stats.team("EDM")), 3)

    def test_palauttaa_empty(self):
        self.assertEqual(self.stats.team("XXX"), [])

    def test_oikea_numero(self):
        self.assertEqual(len(self.stats.top(2)), 2)

    def test_ei_pelaajaa(self):
        class EmptyReader:
            def get_players(self):
                return []