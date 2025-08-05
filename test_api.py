#!/usr/bin/env python3
"""
Test script for AI Nurse API with Pydantic validation
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test health check endpoint."""
    print("🏥 Testing Health Check...")
    response = requests.get(f"{BASE_URL}/health")
    data = response.json()
    print(f"✅ Health Status: {data['status']}")
    print(f"🔑 OpenAI: {data['services']['openai']}")
    print(f"💍 Oura: {data['services']['oura']}")
    print()

def test_patient_creation():
    """Test patient creation with validation."""
    print("👤 Testing Patient Creation...")
    
    # Valid patient data
    valid_patient = {
        "name": "Jane Smith",
        "age": 28,
        "gender": "female",
        "email": "jane.smith@example.com",
        "phone": "+1-555-987-6543",
        "medical_history": "Asthma, Seasonal allergies",
        "allergies": ["Dust", "Pollen"],
        "medications": ["Albuterol", "Zyrtec"]
    }
    
    response = requests.post(f"{BASE_URL}/api/patients/", json=valid_patient)
    data = response.json()
    
    if data['success']:
        print(f"✅ Patient created: {data['data']['name']} (ID: {data['data']['id']})")
        return data['data']['id']
    else:
        print(f"❌ Patient creation failed: {data['message']}")
        return None

def test_invalid_patient():
    """Test patient creation with invalid data."""
    print("🚫 Testing Invalid Patient Data...")
    
    invalid_patient = {
        "name": "",  # Empty name
        "age": 200,  # Invalid age
        "gender": "male",
        "email": "invalid-email",  # Invalid email
        "phone": "123"  # Too short
    }
    
    response = requests.post(f"{BASE_URL}/api/patients/", json=invalid_patient)
    data = response.json()
    
    if not data['success']:
        print("✅ Validation errors caught:")
        for field, errors in data['field_errors'].items():
            print(f"   - {field}: {errors[0]}")
    else:
        print("❌ Validation should have failed")
    print()

def test_assessment_creation(patient_id):
    """Test assessment creation."""
    print("📋 Testing Assessment Creation...")
    
    assessment = {
        "patient_id": patient_id,
        "assessment_type": "general",
        "symptoms": ["Chest pain", "Shortness of breath"]
    }
    
    response = requests.post(f"{BASE_URL}/api/assessments/", json=assessment)
    data = response.json()
    
    if data['success']:
        print(f"✅ Assessment created: {data['data']['assessment_type']} (ID: {data['data']['id']})")
        return data['data']['id']
    else:
        print(f"❌ Assessment creation failed: {data['message']}")
        return None

def test_oura_integration():
    """Test Oura Ring integration."""
    print("💍 Testing Oura Ring Integration...")
    
    # Test connection
    response = requests.get(f"{BASE_URL}/api/oura/test_connection")
    data = response.json()
    
    if data['success']:
        print(f"✅ Oura connected: {data['message']}")
    else:
        print(f"❌ Oura connection failed: {data['message']}")
    
    # Test vitals
    response = requests.get(f"{BASE_URL}/api/oura/vitals")
    data = response.json()
    
    if data['success']:
        vitals = data['vitals']
        print(f"✅ Vitals retrieved:")
        print(f"   - Heart Rate: {vitals['heart_rate']} BPM")
        print(f"   - Sleep Duration: {vitals['sleep_duration']} hours")
        print(f"   - Steps: {vitals['steps']}")
        print(f"   - Readiness Score: {vitals['readiness_score']}")
    else:
        print(f"❌ Vitals retrieval failed: {data['message']}")
    print()

def test_patient_search():
    """Test patient search functionality."""
    print("🔍 Testing Patient Search...")
    
    # Search for patients with "Jane"
    response = requests.get(f"{BASE_URL}/api/patients/search?q=Jane")
    data = response.json()
    
    if data['success']:
        print(f"✅ Found {data['total']} patients matching 'Jane'")
        for patient in data['data']:
            print(f"   - {patient['name']} ({patient['age']} years old)")
    else:
        print(f"❌ Search failed: {data['message']}")
    print()

def test_get_all_patients():
    """Test getting all patients with pagination."""
    print("📋 Testing Get All Patients...")
    
    response = requests.get(f"{BASE_URL}/api/patients/")
    data = response.json()
    
    if data['success']:
        print(f"✅ Retrieved {data['total']} patients")
        print(f"   - Page {data['page']} of {data['total_pages']}")
        print(f"   - {data['limit']} patients per page")
        for patient in data['data']:
            print(f"   - {patient['name']} ({patient['gender']}, {patient['age']} years)")
    else:
        print(f"❌ Failed to retrieve patients: {data['message']}")
    print()

def main():
    """Run all tests."""
    print("🚀 Starting AI Nurse API Tests with Pydantic Validation")
    print("=" * 60)
    
    # Test health check
    test_health_check()
    
    # Test patient creation
    patient_id = test_patient_creation()
    
    # Test invalid patient data
    test_invalid_patient()
    
    # Test assessment creation
    if patient_id:
        assessment_id = test_assessment_creation(patient_id)
    
    # Test Oura integration
    test_oura_integration()
    
    # Test patient search
    test_patient_search()
    
    # Test get all patients
    test_get_all_patients()
    
    print("🎉 All tests completed!")
    print(f"🌐 Dashboard: {BASE_URL}/dashboard")
    print(f"📚 API Docs: {BASE_URL}/")

if __name__ == "__main__":
    main() 