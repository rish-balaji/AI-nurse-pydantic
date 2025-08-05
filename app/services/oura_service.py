from pydantic import BaseModel, Field
from typing import Dict, Any, Optional
from datetime import datetime
import requests
from config import settings


class OuraAPIService:
    """Oura Ring API service with structured responses."""
    
    def __init__(self):
        self.token = settings.oura_token
        self.base_url = "https://api.ouraring.com/v2"
        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        } if self.token else {}
    
    def test_connection(self) -> Dict[str, Any]:
        """Test Oura API connection."""
        if not self.token:
            return {
                "success": False,
                "connected": False,
                "token_valid": False,
                "error": "Oura token not configured"
            }
        
        try:
            # Test with a simple API call
            response = requests.get(f"{self.base_url}/userinfo", headers=self.headers)
            if response.status_code == 200:
                return {
                    "success": True,
                    "connected": True,
                    "token_valid": True,
                    "last_sync": datetime.now()
                }
            else:
                return {
                    "success": False,
                    "connected": False,
                    "token_valid": False,
                    "error": f"API returned status {response.status_code}"
                }
        except Exception as e:
            return {
                "success": False,
                "connected": False,
                "token_valid": False,
                "error": str(e)
            }
    
    def get_daily_data(self, date: str = None) -> Dict[str, Any]:
        """Get daily Oura data."""
        if not self.token:
            return {"error": "Oura token not configured"}
        
        if not date:
            date = datetime.now().strftime("%Y-%m-%d")
        
        try:
            # Get daily summary
            response = requests.get(
                f"{self.base_url}/usercollection/daily_summaries",
                headers=self.headers,
                params={"start_date": date, "end_date": date}
            )
            
            if response.status_code == 200:
                data = response.json()
                return self._process_daily_data(data, date)
            else:
                return {"error": f"API returned status {response.status_code}"}
                
        except Exception as e:
            return {"error": str(e)}
    
    def get_heart_rate(self, date: str = None) -> Dict[str, Any]:
        """Get heart rate data."""
        if not self.token:
            return {"error": "Oura token not configured"}
        
        if not date:
            date = datetime.now().strftime("%Y-%m-%d")
        
        try:
            response = requests.get(
                f"{self.base_url}/usercollection/heartrate",
                headers=self.headers,
                params={"start_datetime": f"{date}T00:00:00", "end_datetime": f"{date}T23:59:59"}
            )
            
            if response.status_code == 200:
                data = response.json()
                return self._process_heart_rate_data(data)
            else:
                return {"error": f"API returned status {response.status_code}"}
                
        except Exception as e:
            return {"error": str(e)}
    
    def get_sleep_data(self, date: str = None) -> Dict[str, Any]:
        """Get sleep data."""
        if not self.token:
            return {"error": "Oura token not configured"}
        
        if not date:
            date = datetime.now().strftime("%Y-%m-%d")
        
        try:
            response = requests.get(
                f"{self.base_url}/usercollection/daily_sleep",
                headers=self.headers,
                params={"start_date": date, "end_date": date}
            )
            
            if response.status_code == 200:
                data = response.json()
                return self._process_sleep_data(data, date)
            else:
                return {"error": f"API returned status {response.status_code}"}
                
        except Exception as e:
            return {"error": str(e)}
    
    def _process_daily_data(self, data: Dict[str, Any], date: str) -> Dict[str, Any]:
        """Process daily Oura data into structured format."""
        if not data.get("data"):
            return {"error": "No data available"}
        
        daily_data = data["data"][0] if data["data"] else {}
        
        return {
            "date": date,
            "heart_rate": {
                "average": daily_data.get("heart_rate", {}).get("average"),
                "max": daily_data.get("heart_rate", {}).get("max"),
                "min": daily_data.get("heart_rate", {}).get("min")
            },
            "sleep": {
                "duration": daily_data.get("sleep", {}).get("duration"),
                "score": daily_data.get("sleep", {}).get("score"),
                "deep_sleep": daily_data.get("sleep", {}).get("deep_sleep_duration"),
                "rem_sleep": daily_data.get("sleep", {}).get("rem_sleep_duration")
            },
            "activity": {
                "steps": daily_data.get("activity", {}).get("steps"),
                "calories": daily_data.get("activity", {}).get("calories_active"),
                "readiness_score": daily_data.get("readiness", {}).get("score")
            }
        }
    
    def _process_heart_rate_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process heart rate data."""
        if not data.get("data"):
            return {"error": "No heart rate data available"}
        
        heart_rates = data["data"]
        if not heart_rates:
            return {"error": "No heart rate data available"}
        
        # Calculate average, min, max
        values = [hr.get("heart_rate", 0) for hr in heart_rates if hr.get("heart_rate")]
        
        return {
            "current": heart_rates[-1].get("heart_rate") if heart_rates else None,
            "average": sum(values) / len(values) if values else None,
            "max": max(values) if values else None,
            "min": min(values) if values else None,
            "data_points": len(heart_rates)
        }
    
    def _process_sleep_data(self, data: Dict[str, Any], date: str) -> Dict[str, Any]:
        """Process sleep data."""
        if not data.get("data"):
            return {"error": "No sleep data available"}
        
        sleep_data = data["data"][0] if data["data"] else {}
        
        return {
            "date": date,
            "duration": sleep_data.get("duration"),
            "score": sleep_data.get("score"),
            "deep_sleep": sleep_data.get("deep_sleep_duration"),
            "rem_sleep": sleep_data.get("rem_sleep_duration"),
            "light_sleep": sleep_data.get("light_sleep_duration"),
            "awake": sleep_data.get("awake_duration"),
            "efficiency": sleep_data.get("efficiency")
        } 