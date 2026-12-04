import pytest

from src.utils.calculos import percentual

def test_percentual_normal():

    resultado = percentual(500, 1000)

    assert resultado == 50


def test_percentual_zero():

    resultado = percentual(0, 1000)

    assert resultado == 0


def test_percentual_divisao_zero():

    resultado = percentual(500, 0)

    assert resultado == 0