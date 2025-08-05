# 🏥 AI Nurse with Pydantic Question Flow

A modern AI-powered healthcare assessment system built with Flask, Pydantic, and structured data validation. This application provides a comprehensive healthcare management platform with AI-driven patient assessments, Oura Ring integration, and robust data validation.

## ✨ Features

### 🤖 **AI-Powered Assessments**
- **Pydantic-structured question flow** with dynamic question generation
- **Multiple assessment types**: General, Cardiovascular, Respiratory, Emergency, Pain Assessment
- **Interactive web interface** for real-time patient assessments
- **Structured response validation** with comprehensive error handling

### 👥 **Patient Management**
- **Complete CRUD operations** for patient data
- **Pydantic validation** for all patient information
- **Search functionality** with relevance scoring
- **Pagination support** for large datasets

### 💍 **Oura Ring Integration**
- **Health data synchronization** from Oura Ring devices
- **Vital signs monitoring**: Heart rate, sleep duration, steps, readiness score
- **Real-time data processing** with structured validation

### 🔧 **Technical Features**
- **RESTful API** with consistent response formatting
- **Pydantic models** for all data validation
- **Flask web framework** with blueprint architecture
- **Comprehensive error handling** with detailed error messages
- **Health check endpoints** for monitoring

## 🚀 Quick Start

### **Prerequisites**
- Python 3.8+
- pip package manager

### **Installation**

1. **Clone the repository**
   ```bash
   git clone https://github.com/rish-balaji/AI-nurse-pydantic.git
   cd AI-nurse-pydantic
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

4. **Configure API keys** (Optional)
   - Add your OpenAI API key for AI features
   - Add your Oura Ring token for health data integration

5. **Run the application**
   ```bash
   python3 main.py
   ```

6. **Access the application**
   - **Dashboard**: http://localhost:8000/dashboard
   - **AI Assessment Interface**: http://localhost:8000/ai-assessment
   - **API Documentation**: http://localhost:8000/

## 📋 API Endpoints

### **Health Check**
```bash
GET /health
```

### **Patient Management**
```bash
GET    /api/patients/          # List all patients
POST   /api/patients/          # Create new patient
GET    /api/patients/{id}      # Get specific patient
PUT    /api/patients/{id}      # Update patient
DELETE /api/patients/{id}      # Delete patient
GET    /api/patients/search    # Search patients
```

### **AI Assessment**
```bash
POST   /api/ai-assessment/start                    # Start assessment
GET    /api/ai-assessment/{id}/question           # Get current question
POST   /api/ai-assessment/{id}/respond            # Submit response
POST   /api/ai-assessment/{id}/complete           # Complete assessment
GET    /api/ai-assessment/{id}/status             # Get session status
GET    /api/ai-assessment/{id}/questions          # Get all questions
GET    /api/ai-assessment/question-types          # Get question types
```

### **Oura Ring Integration**
```bash
GET /api/oura/test_connection    # Test Oura connection
GET /api/oura/vitals            # Get health vitals
```

## 🎯 Question Types & Response Types

### **Assessment Types**
- **General**: Basic health assessment
- **Cardiovascular**: Heart-related questions
- **Respiratory**: Breathing-related questions
- **Emergency**: Urgent care questions
- **Pain Assessment**: Detailed pain evaluation

### **Question Types**
- **Symptoms**: Current health symptoms
- **History**: Medical history questions
- **Pain Assessment**: Pain scale evaluations
- **Vital Signs**: Health metrics
- **Lifestyle**: Activity and habit questions
- **Medications**: Current medications
- **Allergies**: Known allergies
- **Family History**: Family medical history
- **Emergency**: Urgent care questions

### **Response Types**
- **Text**: Free-form responses
- **Yes/No**: Simple yes/no answers
- **Multiple Choice**: Predefined options
- **Scale**: Numeric scales (1-10)
- **Numeric**: Specific numeric values

## 🔧 Configuration

### **Environment Variables**
Create a `.env` file based on `.env.example`:

```env
# OpenAI API Configuration (Optional)
OPENAI_API_KEY=your_openai_api_key_here

# Oura Ring API Configuration (Optional)
OURA_TOKEN=your_oura_ring_token_here

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-change-in-production

# Database Configuration
CHROMA_PERSIST_DIRECTORY=./chroma_db

# File Upload Configuration
UPLOAD_FOLDER=./uploads
MAX_CONTENT_LENGTH=16777216
```

## 📊 Usage Examples

### **Create a Patient**
```bash
curl -X POST http://localhost:8000/api/patients/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "age": 35,
    "gender": "male",
    "email": "john.doe@example.com"
  }'
```

### **Start AI Assessment**
```bash
curl -X POST http://localhost:8000/api/ai-assessment/start \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "patient_123",
    "assessment_type": "general",
    "patient_data": {"age": 35, "gender": "male"}
  }'
```

### **Update Patient**
```bash
curl -X PUT http://localhost:8000/api/patients/{patient_id} \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe Updated",
    "age": 36,
    "email": "john.updated@example.com"
  }'
```

## 🧪 Testing

### **Run API Tests**
```bash
python3 test_api.py
```

### **Run Pydantic Question Flow Tests**
```bash
python3 test_pydantic_questions.py
```

### **Test Patient Updates**
```bash
python3 update_patient_example.py
```

## 🏗️ Project Structure

```
AI-nurse-pydantic/
├── app/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── patients.py
│   │   ├── assessments.py
│   │   ├── oura.py
│   │   └── ai_assessment.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── patient.py
│   │   ├── assessment.py
│   │   ├── oura_data.py
│   │   ├── responses.py
│   │   └── ai_questions.py
│   └── services/
│       ├── __init__.py
│       ├── ai_nurse.py
│       ├── enhanced_ai_nurse.py
│       └── oura_service.py
├── templates/
│   └── ai_assessment.html
├── main.py
├── config.py
├── requirements.txt
├── .env.example
├── README.md
└── test_*.py
```

## 🔍 Key Features

### **Pydantic Integration**
- **Structured data validation** for all API inputs/outputs
- **Type safety** throughout the application
- **Automatic error handling** with detailed validation messages
- **Self-documenting APIs** with Pydantic model schemas

### **AI Assessment Flow**
- **Dynamic question generation** based on assessment type
- **Structured response handling** with validation
- **Session management** with progress tracking
- **Risk assessment** and recommendation generation

### **Patient Management**
- **Complete CRUD operations** with validation
- **Search functionality** with multiple criteria
- **Pagination support** for large datasets
- **Error handling** with detailed field-level errors

## 🚀 Deployment

### **Development**
```bash
python3 main.py
```

### **Production**
```bash
# Set environment variables
export FLASK_ENV=production
export FLASK_DEBUG=False

# Run with gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 main:app
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Pydantic** for robust data validation
- **Flask** for the web framework
- **OpenAI** for AI capabilities
- **Oura Ring** for health data integration

## 📞 Support

For support and questions:
- Create an issue in this repository
- Check the documentation in the `/docs` folder
- Review the test files for usage examples

---

**🏥 Built with ❤️ for better healthcare management** 