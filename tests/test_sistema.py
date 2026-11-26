from sistema import fazer_checkin, fazer_checkout, listar_presentes


def test_checkin():
    registros = {}
    assert fazer_checkin(registros, "Ana") is True
    assert registros["Ana"] == "dentro"


def test_checkin_duplicado():
    registros = {}
    fazer_checkin(registros, "Ana")
    assert fazer_checkin(registros, "Ana") is False


def test_checkout():
    registros = {}
    fazer_checkin(registros, "Ana")
    assert fazer_checkout(registros, "Ana") is True
    assert registros["Ana"] == "fora"


def test_checkout_sem_checkin():
    registros = {}
    assert fazer_checkout(registros, "Ana") is False


def test_listar_presentes():
    registros = {}
    fazer_checkin(registros, "Ana")
    fazer_checkin(registros, "Bruno")
    fazer_checkout(registros, "Bruno")
    assert listar_presentes(registros) == ["Ana"]


def test_checkin_sem_nome():
    registros = {}
    assert fazer_checkin(registros, "   ") is False


def test_reentrada_apos_checkout():
    registros = {}
    fazer_checkin(registros, "Ana")
    fazer_checkout(registros, "Ana")
    assert fazer_checkin(registros, "Ana") is True
