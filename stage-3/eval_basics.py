cases = [
    {
        "expected": {"cities": ["Pune"], "min_years": 2},
        "got": {"cities": ["Pune"], "min_years": 2},
    },
    {
        "expected": {"cities": ["Delhi"], "min_years": None},
        "got": {"cities": ["Delhi"], "min_years": 0},
    },
    {
        "expected": {"cities": [], "min_years": None},
        "got": {"cities": ["Bangalore"], "min_years": 0},
    },
]
fields = ["cities", "min_years"]
