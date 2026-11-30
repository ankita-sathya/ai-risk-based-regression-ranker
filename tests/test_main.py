from src.main import calculate_code_churn, calculate_component_criticality, calculate_historical_defect_yield, rank_regression_suites, demo

def test_calculate_code_churn():
    suite = {'commits': [{'files': ['file1.py', 'file2.py']}]}
    assert calculate_code_churn(suite) == 2

def test_calculate_component_criticality():
    assert calculate_component_criticality('engine') == 1.0
    assert calculate_component_criticality('wheel') == 0.5

def test_calculate_historical_defect_yield():
    suite = {'tests': [{'defect': False}, {'defect': True}]}
    assert calculate_historical_defect_yield(suite) == 1

def test_rank_regression_suites():
    suites = [
        {'component': 'engine', 'commits': [{'files': ['engine.py']}], 'tests': [{'defect': False}]},
        {'component': 'brakes', 'commits': [{'files': ['brakes.py']}], 'tests': [{'defect': False}]},
        {'component': 'transmission', 'commits': [{'files': ['transmission.py']}], 'tests': [{'defect': True}]},
    ]
    # Sorting criteria:
    # 1. Churn (all 1)
    # 2. Criticality (all 1.0)
    # 3. Defect Yield (transmission=1, engine=0, brakes=0)
    # Expected order: transmission, engine, brakes (or brakes, engine depending on stability, but transmission must be first)
    # Since all values are equal except the last one, transmission (1) > engine (0) > brakes (0)
    expected = [
        {'component': 'transmission', 'commits': [{'files': ['transmission.py']}], 'tests': [{'defect': True}]},
        {'component': 'engine', 'commits': [{'files': ['engine.py']}], 'tests': [{'defect': False}]},
        {'component': 'brakes', 'commits': [{'files': ['brakes.py']}], 'tests': [{'defect': False}]},
    ]
    assert rank_regression_suites(suites) == expected

def test_demo():
    result = demo()
    # Demo data:
    # engine: churn 2, crit 1.0, yield 1
    # brakes: churn 2, crit 1.0, yield 0
    # transmission: churn 2, crit 1.0, yield 2
    # Ranking: transmission (yield 2) > engine (yield 1) > brakes (yield 0)
    expected = {
        'ranked_suites': [
            {'component': 'transmission', 'commits': [{'files': ['transmission.py', 'transmission_test.py']}], 'tests': [{'defect': True}, {'defect': True}]},
            {'component': 'engine', 'commits': [{'files': ['engine.py', 'engine_test.py']}], 'tests': [{'defect': False}, {'defect': True}]},
            {'component': 'brakes', 'commits': [{'files': ['brakes.py', 'brakes_test.py']}], 'tests': [{'defect': False}, {'defect': False}]}
        ]
    }
    assert result == expected
