"""
Nutrition Tracker API - Python SDK

A simple wrapper for the Nutrition Tracker API on RapidAPI.
Get 25+ nutrients from natural language food queries.

Usage:
    from nutrition_api import NutritionAPI
    
    api = NutritionAPI(api_key="YOUR_RAPIDAPI_KEY")
    result = api.calculate("100g chicken breast")
    print(result)
"""

import requests
from typing import Dict, Any, Optional


class NutritionAPIError(Exception):
    """Exception raised when API returns an error."""
    
    def __init__(self, message: str, status_code: int = None):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class NutritionAPI:
    """
    Nutrition Tracker API Client
    
    Get 25+ nutrients from natural language food queries.
    
    Example:
        api = NutritionAPI(api_key="YOUR_RAPIDAPI_KEY")
        result = api.calculate("100g grilled chicken breast")
        print(result["Protein"])  # {"value": 31.02, "unit": "g"}
    """
    
    BASE_URL = "https://nutrition-tracker-api.p.rapidapi.com"
    
    def __init__(self, api_key: str):
        """
        Initialize the Nutrition API client.
        
        Args:
            api_key: Your RapidAPI key (get it from rapidapi.com)
        """
        if not api_key:
            raise ValueError("API key is required. Get yours at: https://rapidapi.com/anonymous617461746174/api/nutrition-tracker-api")
        
        self.api_key = api_key
        self.headers = {
            "Content-Type": "application/json",
            "X-RapidAPI-Key": api_key,
            "X-RapidAPI-Host": "nutrition-tracker-api.p.rapidapi.com"
        }
    
    def calculate(self, text: str) -> Dict[str, Any]:
        """
        Calculate nutrition for a food query.
        
        Args:
            text: Natural language food description
                  Examples: "100g chicken breast"
                           "2 eggs and 1 cup rice"
                           "1 apple, 1 banana, 100g oatmeal"
        
        Returns:
            Dictionary of nutrients with values and units
            
        Raises:
            NutritionAPIError: If the API returns an error
        """
        if not text or not text.strip():
            raise ValueError("Food description text is required")
        
        url = f"{self.BASE_URL}/v1/calculate/natural"
        payload = {"text": text.strip()}
        
        try:
            response = requests.post(
                url,
                json=payload,
                headers=self.headers,
                timeout=30
            )
            
            data = response.json()
            
            if response.status_code != 200:
                error_message = data.get("error", "Unknown error occurred")
                raise NutritionAPIError(error_message, response.status_code)
            
            if not data.get("success"):
                error_message = data.get("error", "Request failed")
                raise NutritionAPIError(error_message)
            
            # Return just the nutrients for easy access
            return data.get("data", {}).get("totalNutrients", {})
            
        except requests.exceptions.Timeout:
            raise NutritionAPIError("Request timed out", 408)
        except requests.exceptions.ConnectionError:
            raise NutritionAPIError("Connection error - check your internet", 503)
        except requests.exceptions.RequestException as e:
            raise NutritionAPIError(f"Request failed: {str(e)}")
    
    def calculate_full(self, text: str) -> Dict[str, Any]:
        """
        Calculate nutrition and return full API response.
        
        Args:
            text: Natural language food description
        
        Returns:
            Full API response including query, nutrients, and metadata
        """
        if not text or not text.strip():
            raise ValueError("Food description text is required")
        
        url = f"{self.BASE_URL}/v1/calculate/natural"
        payload = {"text": text.strip()}
        
        try:
            response = requests.post(
                url,
                json=payload,
                headers=self.headers,
                timeout=30
            )
            
            data = response.json()
            
            if response.status_code != 200:
                error_message = data.get("error", "Unknown error occurred")
                raise NutritionAPIError(error_message, response.status_code)
            
            if not data.get("success"):
                error_message = data.get("error", "Request failed")
                raise NutritionAPIError(error_message)
            
            return data
            
        except requests.exceptions.Timeout:
            raise NutritionAPIError("Request timed out", 408)
        except requests.exceptions.ConnectionError:
            raise NutritionAPIError("Connection error - check your internet", 503)
        except requests.exceptions.RequestException as e:
            raise NutritionAPIError(f"Request failed: {str(e)}")


# Convenience function for quick usage
def calculate_nutrition(api_key: str, text: str) -> Dict[str, Any]:
    """
    Quick function to calculate nutrition without creating a client instance.
    
    Args:
        api_key: Your RapidAPI key
        text: Natural language food description
    
    Returns:
        Dictionary of nutrients
    
    Example:
        result = calculate_nutrition("YOUR_KEY", "100g chicken")
        print(result["Protein"])
    """
    client = NutritionAPI(api_key)
    return client.calculate(text)
