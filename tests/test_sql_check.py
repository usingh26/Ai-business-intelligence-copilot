from sqlsafe.sql_check import starts_with_select


def test_select_query():
    assert starts_with_select("SELECT * FROM orders") is True
    

def test_delete_query():
    assert starts_with_select("DELETE FROM orders") is False
    

def test_select_with_spaces():
    assert starts_with_select("   SELECT * FROM orders") is True


def test_intentional_failure():
    assert 1 == 2