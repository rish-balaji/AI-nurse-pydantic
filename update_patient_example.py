#!/usr/bin/env python3
"""
Example script to update patient data using the AI Nurse API
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"

def get_patients():
    """Get all patients to find an ID to update."""
    response = requests.get(f"{BASE_URL}/api/patients/")
    if response.status_code == 200:
        data = response.json()
        print("📋 Available Patients:")
        for patient in data.get('data', []):
            print(f"   - ID: {patient['id']}")
            print(f"     Name: {patient['name']}")
            print(f"     Age: {patient['age']}")
            print(f"     Email: {patient['email']}")
            print()
        return data.get('data', [])
    else:
        print(f"❌ Failed to get patients: {response.status_code}")
        return []

def update_patient(patient_id, update_data):
    """Update a patient with new data."""
    url = f"{BASE_URL}/api/patients/{patient_id}"
    response = requests.put(url, json=update_data)
    
    if response.status_code == 200:
        data = response.json()
        print("✅ Patient updated successfully!")
        print(f"📝 Updated patient: {data['data']['name']}")
        print(f"📧 Email: {data['data']['email']}")
        print(f"📱 Phone: {data['data']['phone']}")
        print(f"🏠 Address: {data['data']['address']}")
        return data['data']
    else:
        print(f"❌ Failed to update patient: {response.status_code}")
        print(f"Error: {response.json()}")
        return None

def main():
    print("🏥 AI Nurse - Patient Update Example")
    print("=" * 40)
    
    # Get current patients
    patients = get_patients()
    
    if not patients:
        print("❌ No patients found. Create a patient first!")
        return
    
    # Use the first patient for update example
    patient = patients[0]
    patient_id = patient['id']
    
    print(f"🎯 Updating patient: {patient['name']} (ID: {patient_id})")
    print()
    
    # Example update data
    update_data = {
        "name": f"{patient['name']} (Updated)",
        "age": patient['age'] + 1,
        "email": f"updated.{patient['email']}",
        "phone": "555-123-4567",
        "address": "123 Updated Street, City, State 12345",
        "medical_history": "Patient has updated medical history",
        "allergies": ["Updated Allergy 1", "Updated Allergy 2"],
        "medications": ["Updated Medication 1", "Updated Medication 2"]
    }
    
    print("📝 Update Data:")
    for key, value in update_data.items():
        print(f"   {key}: {value}")
    print()
    
    # Perform the update
    updated_patient = update_patient(patient_id, update_data)
    
    if updated_patient:
        print("\n🎉 Update completed successfully!")
        print("You can verify the update by visiting:")
        print(f"   http://localhost:8000/api/patients/{patient_id}")
        print("   or")
        print(f"   http://localhost:8000/api/patients/")

if __name__ == "__main__":
    main() 