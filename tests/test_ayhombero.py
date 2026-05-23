from skills.ayhombero import respond


def test_greeting():
    r = respond("Hola")
    assert "Bienvenido" in r or "Ay hombe" in r


def test_popayan_quote():
    r = respond("El evento es en Popayán")
    assert "$800.000" in r


def test_fuera_quote():
    r = respond("El evento será en Timbío, Cauca")
    assert "cotización formal" in r


def test_offer_discount_when_3_hours():
    r = respond("Me parece caro", {"hours": 3, "name": "Carlos"})
    assert "$700.000" in r
