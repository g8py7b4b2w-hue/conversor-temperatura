"""Testes para o módulo conversor."""

import unittest

from conversor import (
    celsius_para_fahrenheit,
    celsius_para_kelvin,
    fahrenheit_para_celsius,
    kelvin_para_celsius,
)


class TestConversor(unittest.TestCase):
    def test_celsius_para_fahrenheit(self):
        self.assertAlmostEqual(celsius_para_fahrenheit(100), 212.0)
        self.assertAlmostEqual(celsius_para_fahrenheit(0), 32.0)
        self.assertAlmostEqual(celsius_para_fahrenheit(-40), -40.0)

    def test_fahrenheit_para_celsius(self):
        self.assertAlmostEqual(fahrenheit_para_celsius(32), 0.0)
        self.assertAlmostEqual(fahrenheit_para_celsius(212), 100.0)
        self.assertAlmostEqual(fahrenheit_para_celsius(-40), -40.0)

    def test_celsius_para_kelvin(self):
        self.assertAlmostEqual(celsius_para_kelvin(0), 273.15)
        self.assertAlmostEqual(celsius_para_kelvin(-273.15), 0.0)

    def test_celsius_para_kelvin_abaixo_do_zero_absoluto(self):
        with self.assertRaises(ValueError):
            celsius_para_kelvin(-300)

    def test_kelvin_para_celsius(self):
        self.assertAlmostEqual(kelvin_para_celsius(273.15), 0.0)
        self.assertAlmostEqual(kelvin_para_celsius(0), -273.15)

    def test_kelvin_para_celsius_negativo(self):
        with self.assertRaises(ValueError):
            kelvin_para_celsius(-1)

    def test_ida_e_volta(self):
        self.assertAlmostEqual(
            fahrenheit_para_celsius(celsius_para_fahrenheit(36.6)), 36.6
        )


if __name__ == "__main__":
    unittest.main()
