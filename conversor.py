"""Conversões de temperatura entre Celsius, Fahrenheit e Kelvin."""

ZERO_ABSOLUTO_CELSIUS = -273.15


def celsius_para_fahrenheit(celsius: float) -> float:
    return celsius * 9 / 5 + 32


def fahrenheit_para_celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


def celsius_para_kelvin(celsius: float) -> float:
    if celsius < ZERO_ABSOLUTO_CELSIUS:
        raise ValueError(f"Temperatura abaixo do zero absoluto: {celsius}°C")
    return celsius + 273.15


def kelvin_para_celsius(kelvin: float) -> float:
    if kelvin < 0:
        raise ValueError(f"Kelvin não pode ser negativo: {kelvin}")
    return kelvin - 273.15
