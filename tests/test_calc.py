from app.calc import soma, multiplica, disisão 

def test_soma():
    assert soma(2, 3) == 5

def test_multiplica():
    assert multiplica(2, 3) == 6

def test_disisão():
    assert disisão(3, 3) == 6    
    