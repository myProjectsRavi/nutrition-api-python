# Nutrition Tracker API - Python SDK

[![Python](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![RapidAPI](https://img.shields.io/badge/RapidAPI-Nutrition%20Tracker-blue)](https://rapidapi.com/anonymous617461746174/api/nutrition-tracker-api)

Simple Python wrapper for the **Nutrition Tracker API** - Get 25+ nutrients from natural language food queries.

## Features

- ✅ **25+ nutrients** in every response (including free tier)
- ✅ **Natural language input** - "100g chicken breast and 1 cup rice"
- ✅ **Hierarchical fat breakdown** - saturated, mono, poly, trans, other
- ✅ **USDA data source** - laboratory-analyzed, peer-reviewed
- ✅ **<100ms response time** - edge-cached for speed

## Installation

```bash
pip install requests
```

Then copy `nutrition_api.py` to your project, or clone this repo:

```bash
git clone https://github.com/myProjectsRavi/nutrition-api-python.git
```

## Quick Start

### 1. Get Your API Key

Get your free API key from [RapidAPI](https://rapidapi.com/anonymous617461746174/api/nutrition-tracker-api)

### 2. Use the SDK

```python
from nutrition_api import NutritionAPI

# Initialize with your RapidAPI key
api = NutritionAPI(api_key="YOUR_RAPIDAPI_KEY")

# Calculate nutrition for any food
result = api.calculate("100g grilled chicken breast")

# Access the data
print(f"Calories: {result['Energy']['value']} {result['Energy']['unit']}")
print(f"Protein: {result['Protein']['value']} {result['Protein']['unit']}")
print(f"Fat: {result['Fat']['value']} {result['Fat']['unit']}")
```

### 3. Multi-Item Meals

```python
# Calculate nutrition for entire meals
result = api.calculate("2 eggs, 100g oatmeal, and 1 banana")

# All nutrients are aggregated automatically
for nutrient, data in result.items():
    print(f"{nutrient}: {data['value']} {data['unit']}")
```

## API Response

The API returns 25+ nutrients:

```python
{
    "Energy": {"value": 156, "unit": "kcal"},
    "Protein": {"value": 31.02, "unit": "g"},
    "Fat": {
        "value": 3.57,
        "unit": "g",
        "breakdown": {
            "saturated": {"value": 1.01, "unit": "g"},
            "monounsaturated": {"value": 1.24, "unit": "g"},
            "polyunsaturated": {"value": 0.77, "unit": "g"},
            "other": {"value": 0.55, "unit": "g"}
        }
    },
    "Vitamin B-6": {"value": 0.6, "unit": "mg"},
    "Vitamin B-12": {"value": 0.34, "unit": "µg"},
    "Iron, Fe": {"value": 1.04, "unit": "mg"},
    # ... 20+ more nutrients
}
```

## Error Handling

```python
from nutrition_api import NutritionAPI, NutritionAPIError

api = NutritionAPI(api_key="YOUR_RAPIDAPI_KEY")

try:
    result = api.calculate("100g chicken")
except NutritionAPIError as e:
    print(f"API Error: {e.message}")
    print(f"Status Code: {e.status_code}")
```

## Pricing

| Tier | Price | API Calls/Month | Items/Request |
|------|-------|-----------------|---------------|
| Free | $0 | 1,000 | 2 |
| Starter | $30 | 50,000 | 5 |
| Business | $50 | 100,000 | 10 |

**All tiers include the same 25+ nutrients!**

## Links

- 📖 [Full Documentation](https://myprojectsravi.github.io/nutrition-api-web/)
- 🚀 [Get API Key](https://rapidapi.com/anonymous617461746174/api/nutrition-tracker-api)
- 🐛 [Report Issues](https://github.com/myProjectsRavi/nutrition-api-python/issues)

## License

MIT License - see [LICENSE](LICENSE) for details.
