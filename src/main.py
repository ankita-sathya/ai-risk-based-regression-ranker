import json

def calculate_code_churn(suite: dict) -> float:
    """Calculate code churn for a regression suite."""
    return sum(len(commit['files']) for commit in suite['commits'])

def calculate_component_criticality(component: str) -> float:
    """Calculate criticality of a component."""
    critical_components = {'engine', 'brakes', 'transmission'}
    return 1.0 if component in critical_components else 0.5

def calculate_historical_defect_yield(suite: dict) -> float:
    """Calculate historical defect yield for a regression suite."""
    return sum(1 for test in suite['tests'] if test['defect'])

def rank_regression_suites(suites: list) -> list:
    """Rank regression suites based on code churn, component criticality, and historical defect yield."""
    # Sort by churn (desc), then criticality (desc), then defect yield (desc)
    # The negative sign on defect yield inside a reverse=True sort effectively sorts it descending.
    return sorted(suites, key=lambda s: (
        calculate_code_churn(s),
        calculate_component_criticality(s['component']),
        calculate_historical_defect_yield(s)
    ), reverse=True)

def demo() -> dict:
    """Run the ranking function on small sample data."""
    suites = [
        {'component': 'engine', 'commits': [{'files': ['engine.py', 'engine_test.py']}], 'tests': [{'defect': False}, {'defect': True}]},
        {'component': 'brakes', 'commits': [{'files': ['brakes.py', 'brakes_test.py']}], 'tests': [{'defect': False}, {'defect': False}]},
        {'component': 'transmission', 'commits': [{'files': ['transmission.py', 'transmission_test.py']}], 'tests': [{'defect': True}, {'defect': True}]},
    ]
    return {'ranked_suites': rank_regression_suites(suites)}

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
