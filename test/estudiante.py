from src.estudiante import evaluar_nota

def test_aprobado():
    assert evaluar_nota(15) == "aprobado"

def test_desaprobado():
    assert evaluar_nota(8) == "desaprobado"

def test_limite():
    assert evaluar_nota(11) == "aprobado"