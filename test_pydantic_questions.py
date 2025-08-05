#!/usr/bin/env python3
"""
Test script for Pydantic-structured AI Assessment Question Flow
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"

def test_question_types():
    """Test getting available question types."""
    print("🔍 Testing Question Types...")
    response = requests.get(f"{BASE_URL}/api/ai-assessment/question-types")
    data = response.json()
    
    if data['success']:
        print("✅ Question types retrieved:")
        print(f"   - Question Types: {', '.join(data['data']['question_types'])}")
        print(f"   - Response Types: {', '.join(data['data']['response_types'])}")
        print(f"   - Assessment Types: {', '.join(data['data']['assessment_types'])}")
    else:
        print(f"❌ Failed to get question types: {data['message']}")
    print()

def test_start_assessment():
    """Test starting a new assessment session."""
    print("🚀 Testing Assessment Start...")
    
    assessment_data = {
        "patient_id": "patient_123",
        "assessment_type": "general",
        "patient_data": {
            "age": 35,
            "gender": "female",
            "medications": ["Aspirin"],
            "allergies": ["Penicillin"]
        }
    }
    
    response = requests.post(f"{BASE_URL}/api/ai-assessment/start", json=assessment_data)
    data = response.json()
    
    if data['success']:
        session_id = data['data']['session_id']
        print(f"✅ Assessment started: {session_id}")
        print(f"   - Patient: {data['data']['patient_id']}")
        print(f"   - Type: {data['data']['assessment_type']}")
        print(f"   - Total Questions: {data['data']['total_questions']}")
        return session_id
    else:
        print(f"❌ Failed to start assessment: {data['message']}")
        return None

def test_get_current_question(session_id):
    """Test getting the current question."""
    print("❓ Testing Get Current Question...")
    
    response = requests.get(f"{BASE_URL}/api/ai-assessment/{session_id}/question")
    data = response.json()
    
    if data['success']:
        question = data['data']['question']
        progress = data['data']['progress']
        print(f"✅ Current question: {question['question']}")
        print(f"   - Type: {question['question_type']}")
        print(f"   - Response Type: {question['response_type']}")
        print(f"   - Category: {question['category']}")
        print(f"   - Progress: {progress['current']}/{progress['total']}")
        return question
    else:
        print(f"❌ Failed to get question: {data['message']}")
        return None

def test_submit_response(session_id, question, response_value):
    """Test submitting a response to a question."""
    print(f"📝 Testing Submit Response: {response_value}")
    
    response_data = {
        "question_id": question['id'],
        "response": response_value,
        "response_type": question['response_type']
    }
    
    response = requests.post(f"{BASE_URL}/api/ai-assessment/{session_id}/respond", json=response_data)
    data = response.json()
    
    if data['success']:
        print(f"✅ Response submitted successfully")
        print(f"   - Next question available: {data['data']['next_question'] is not None}")
        print(f"   - Assessment completed: {data['data']['is_completed']}")
        return data['data']['next_question']
    else:
        print(f"❌ Failed to submit response: {data['message']}")
        return None

def test_get_session_status(session_id):
    """Test getting session status."""
    print("📊 Testing Session Status...")
    
    response = requests.get(f"{BASE_URL}/api/ai-assessment/{session_id}/status")
    data = response.json()
    
    if data['success']:
        status = data['data']
        print(f"✅ Session status:")
        print(f"   - Current Question: {status['current_question_index'] + 1}")
        print(f"   - Total Questions: {status['total_questions']}")
        print(f"   - Completed: {status['is_completed']}")
        print(f"   - Started: {status['started_at']}")
    else:
        print(f"❌ Failed to get status: {data['message']}")
    print()

def test_get_all_questions(session_id):
    """Test getting all questions for a session."""
    print("📋 Testing Get All Questions...")
    
    response = requests.get(f"{BASE_URL}/api/ai-assessment/{session_id}/questions")
    data = response.json()
    
    if data['success']:
        questions = data['data']['questions']
        print(f"✅ Retrieved {len(questions)} questions:")
        for i, question in enumerate(questions, 1):
            status = "✅" if question['is_answered'] else "⏳"
            print(f"   {status} Q{i}: {question['question'][:50]}...")
    else:
        print(f"❌ Failed to get questions: {data['message']}")
    print()

def test_complete_assessment(session_id):
    """Test completing an assessment."""
    print("🏁 Testing Complete Assessment...")
    
    completion_data = {
        "patient_data": {
            "age": 35,
            "gender": "female",
            "medications": ["Aspirin"],
            "allergies": ["Penicillin"]
        }
    }
    
    response = requests.post(f"{BASE_URL}/api/ai-assessment/{session_id}/complete", json=completion_data)
    data = response.json()
    
    if data['success']:
        result = data['data']['assessment_result']
        summary = data['data']['summary']
        print(f"✅ Assessment completed successfully!")
        print(f"   - Risk Level: {result['risk_level'].upper()}")
        print(f"   - Urgency Level: {result['urgency_level'].upper()}")
        print(f"   - Confidence: {result['confidence_score']:.1%}")
        print(f"   - Follow-up Required: {result['follow_up_required']}")
        print(f"   - Key Findings: {summary['key_findings_count']}")
        print(f"   - Recommendations: {summary['recommendations_count']}")
        
        print("\n📋 Key Findings:")
        for finding in result['key_findings']:
            print(f"   - {finding}")
        
        print("\n💡 Recommendations:")
        for rec in result['recommendations']:
            print(f"   - {rec}")
    else:
        print(f"❌ Failed to complete assessment: {data['message']}")
    print()

def test_different_assessment_types():
    """Test different assessment types."""
    print("🎯 Testing Different Assessment Types...")
    
    assessment_types = ["cardiovascular", "respiratory", "emergency", "pain_assessment"]
    
    for assessment_type in assessment_types:
        print(f"\n--- Testing {assessment_type.upper()} Assessment ---")
        
        # Start assessment
        assessment_data = {
            "patient_id": f"patient_{assessment_type}",
            "assessment_type": assessment_type,
            "patient_data": {"age": 45, "gender": "male"}
        }
        
        response = requests.post(f"{BASE_URL}/api/ai-assessment/start", json=assessment_data)
        data = response.json()
        
        if data['success']:
            session_id = data['data']['session_id']
            print(f"✅ {assessment_type} assessment started")
            print(f"   - Questions: {data['data']['total_questions']}")
            
            # Get first question
            response = requests.get(f"{BASE_URL}/api/ai-assessment/{session_id}/question")
            if response.json()['success']:
                question = response.json()['data']['question']
                print(f"   - First question: {question['question'][:50]}...")
        else:
            print(f"❌ Failed to start {assessment_type} assessment")
    print()

def main():
    """Run all Pydantic question flow tests."""
    print("🚀 Starting Pydantic AI Assessment Question Flow Tests")
    print("=" * 70)
    
    # Test question types
    test_question_types()
    
    # Test different assessment types
    test_different_assessment_types()
    
    # Test complete assessment flow
    print("🔄 Testing Complete Assessment Flow")
    print("-" * 50)
    
    # Start assessment
    session_id = test_start_assessment()
    if not session_id:
        return
    
    # Get first question
    question = test_get_current_question(session_id)
    if not question:
        return
    
    # Submit responses for first few questions
    responses = [
        "Headache and fatigue for the past 2 days",
        "2 days",
        6,  # Pain level
        "yes",  # Taking medications
        "yes"   # Has allergies
    ]
    
    for i, response in enumerate(responses):
        print(f"\n--- Question {i+1} Response ---")
        next_question = test_submit_response(session_id, question, response)
        
        if next_question:
            question = next_question
        else:
            print("No more questions available")
            break
    
    # Get session status
    test_get_session_status(session_id)
    
    # Get all questions
    test_get_all_questions(session_id)
    
    # Complete assessment
    test_complete_assessment(session_id)
    
    print("🎉 All Pydantic question flow tests completed!")
    print(f"🌐 AI Assessment Interface: {BASE_URL}/ai-assessment")
    print(f"📚 API Documentation: {BASE_URL}/")

if __name__ == "__main__":
    main() 