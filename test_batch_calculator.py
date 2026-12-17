from batch_calculator import process_calculation



def test_add():
    result = process_calculation("add", "2", "5")
    assert result == ("OK", 7, "")