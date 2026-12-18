from batch_calculator import process_calculation

def test_process_calulation():
	assert process_calculation("add", "3", "9") == 12
