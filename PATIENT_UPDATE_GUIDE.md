# 🏥 Patient Data Update Guide

## 📋 **Overview**

You can adjust patient data in your AI Nurse application using several methods. All updates use Pydantic validation to ensure data integrity.

## 🔧 **Methods to Update Patient Data**

### **1. Using cURL (Command Line)**

#### **Get Patient ID First**
```bash
# List all patients to get their IDs
curl -s http://localhost:8000/api/patients/ | python3 -m json.tool
```

#### **Update Patient via PUT Request**
```bash
# Update a specific patient by ID
curl -X PUT http://localhost:8000/api/patients/{PATIENT_ID} \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Updated Name",
    "age": 30,
    "email": "updated.email@example.com",
    "phone": "555-123-4567",
    "address": "123 Updated Street, City, State 12345"
  }'
```

#### **Example with Real Patient**
```bash
# Update Alice Johnson's information
curl -X PUT http://localhost:8000/api/patients/73a0be9e-06de-4e07-a860-ac07a78513fe \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice Johnson Smith",
    "age": 30,
    "email": "alice.smith@example.com",
    "phone": "555-999-8888",
    "address": "456 Oak Avenue, Springfield, IL 62701",
    "medical_history": "Hypertension, diabetes type 2",
    "allergies": ["Penicillin", "Latex"],
    "medications": ["Metformin", "Lisinopril"]
  }' | python3 -m json.tool
```

### **2. Using Python Script**

#### **Run the Update Example**
```bash
python3 update_patient_example.py
```

#### **Create Custom Update Script**
```python
import requests

def update_patient(patient_id, update_data):
    url = f"http://localhost:8000/api/patients/{patient_id}"
    response = requests.put(url, json=update_data)
    return response.json()

# Example usage
update_data = {
    "name": "New Name",
    "age": 35,
    "email": "new.email@example.com"
}

result = update_patient("patient_id_here", update_data)
print(result)
```

### **3. Using the API Directly**

#### **Available Fields for Update**
```json
{
  "name": "Patient Name",
  "age": 30,
  "gender": "male|female|other",
  "email": "email@example.com",
  "phone": "555-123-4567",
  "address": "123 Street, City, State 12345",
  "medical_history": "Patient medical history",
  "allergies": ["Allergy 1", "Allergy 2"],
  "medications": ["Medication 1", "Medication 2"],
  "emergency_contact": "Emergency contact info"
}
```

## 📊 **API Endpoints**

### **GET Patient by ID**
```bash
curl -s http://localhost:8000/api/patients/{PATIENT_ID} | python3 -m json.tool
```

### **GET All Patients**
```bash
curl -s http://localhost:8000/api/patients/ | python3 -m json.tool
```

### **PUT Update Patient**
```bash
curl -X PUT http://localhost:8000/api/patients/{PATIENT_ID} \
  -H "Content-Type: application/json" \
  -d '{"field": "value"}'
```

### **DELETE Patient**
```bash
curl -X DELETE http://localhost:8000/api/patients/{PATIENT_ID}
```

## ✅ **Validation Rules**

### **Required Fields**
- `name`: String, minimum 1 character
- `age`: Integer, 0-150
- `gender`: String, one of: "male", "female", "other"

### **Optional Fields**
- `email`: String, valid email format
- `phone`: String, minimum 10 characters
- `address`: String, any length
- `medical_history`: String, any length
- `allergies`: List of strings
- `medications`: List of strings
- `emergency_contact`: String, any length

## 🎯 **Step-by-Step Example**

### **1. Find Patient ID**
```bash
curl -s http://localhost:8000/api/patients/ | python3 -m json.tool
```

### **2. Update Patient**
```bash
curl -X PUT http://localhost:8000/api/patients/73a0be9e-06de-4e07-a860-ac07a78513fe \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice Johnson Updated",
    "age": 29,
    "email": "alice.updated@example.com",
    "phone": "555-123-4567",
    "address": "123 Updated Street, City, State 12345",
    "medical_history": "Updated medical history",
    "allergies": ["Updated Allergy 1", "Updated Allergy 2"],
    "medications": ["Updated Medication 1", "Updated Medication 2"]
  }' | python3 -m json.tool
```

### **3. Verify Update**
```bash
curl -s http://localhost:8000/api/patients/73a0be9e-06de-4e07-a860-ac07a78513fe | python3 -m json.tool
```

## 🔍 **Error Handling**

### **Common Errors**

#### **Patient Not Found**
```json
{
  "success": false,
  "message": "Patient not found",
  "error_code": "PATIENT_NOT_FOUND"
}
```

#### **Validation Error**
```json
{
  "success": false,
  "message": "Validation error occurred",
  "error_code": "VALIDATION_ERROR",
  "field_errors": {
    "age": ["Input should be less than or equal to 150"],
    "email": ["String should match pattern '^[^@]+@[^@]+\\.[^@]+$'"]
  }
}
```

#### **Missing Data**
```json
{
  "success": false,
  "message": "No data provided",
  "error_code": "MISSING_DATA"
}
```

## 🎉 **Success Response**

```json
{
  "success": true,
  "message": "Patient updated successfully",
  "data": {
    "id": "73a0be9e-06de-4e07-a860-ac07a78513fe",
    "name": "Alice Johnson Updated",
    "age": 29,
    "email": "alice.updated@example.com",
    "phone": "555-123-4567",
    "address": "123 Updated Street, City, State 12345",
    "medical_history": "Updated medical history",
    "allergies": ["Updated Allergy 1", "Updated Allergy 2"],
    "medications": ["Updated Medication 1", "Updated Medication 2"],
    "updated_at": "2025-08-05T14:04:29"
  },
  "timestamp": "2025-08-05T14:04:29"
}
```

## 🚀 **Quick Commands**

### **List All Patients**
```bash
curl -s http://localhost:8000/api/patients/ | python3 -m json.tool
```

### **Get Specific Patient**
```bash
curl -s http://localhost:8000/api/patients/{PATIENT_ID} | python3 -m json.tool
```

### **Update Patient**
```bash
curl -X PUT http://localhost:8000/api/patients/{PATIENT_ID} \
  -H "Content-Type: application/json" \
  -d '{"name": "New Name", "age": 30}'
```

### **Delete Patient**
```bash
curl -X DELETE http://localhost:8000/api/patients/{PATIENT_ID}
```

## 📝 **Notes**

- **Partial Updates**: You can update only specific fields - others remain unchanged
- **Validation**: All updates are validated using Pydantic models
- **Timestamps**: `updated_at` is automatically set when patient is modified
- **ID Persistence**: Patient ID remains the same after updates
- **Error Handling**: Detailed error messages for validation failures

**🎯 Your patient data is now fully manageable with robust validation and error handling!** 