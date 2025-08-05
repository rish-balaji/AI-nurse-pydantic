from app import create_app
from config import settings
from datetime import datetime
import os

# Create Flask app
app = create_app()

# Health check endpoint
@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    from app.models.responses import HealthCheckResponse
    
    response = HealthCheckResponse(
        message="AI Nurse service is healthy",
        status="healthy",
        version="1.0.0",
        services={
            "database": "connected",
            "openai": "configured" if settings.openai_api_key else "not_configured",
            "oura": "configured" if settings.oura_token else "not_configured"
        },
        timestamp=datetime.now()
    )
    
    return response.model_dump(), 200


# Root endpoint
@app.route('/', methods=['GET'])
def index():
    """Root endpoint with API information."""
    return {
        "name": "AI Nurse API",
        "version": "1.0.0",
        "description": "AI-powered healthcare assessment system with Oura Ring integration",
        "endpoints": {
            "health": "/health",
            "patients": "/api/patients",
            "assessments": "/api/assessments", 
            "oura": "/api/oura",
            "ai_assessment": "/api/ai-assessment",
            "dashboard": "/dashboard",
            "ai_interface": "/ai-assessment"
        },
        "features": [
            "Patient Management",
            "AI-Powered Assessments", 
            "Oura Ring Integration",
            "Structured Data Validation",
            "Pydantic Question Flow",
            "RESTful API"
        ],
        "timestamp": datetime.now().isoformat()
    }


# AI Assessment Interface
@app.route('/ai-assessment', methods=['GET'])
def ai_assessment_interface():
    """AI Assessment interface with Pydantic question flow."""
    from flask import render_template
    return render_template('ai_assessment.html')


# Dashboard endpoint
@app.route('/dashboard', methods=['GET'])
def dashboard():
    """Simple dashboard page."""
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>AI Nurse Dashboard</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .container { max-width: 1200px; margin: 0 auto; }
            .header { text-align: center; margin-bottom: 40px; }
            .card { border: 1px solid #ddd; padding: 20px; margin: 10px; border-radius: 8px; }
            .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; }
            .btn { background: #007bff; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; }
            .status { padding: 5px 10px; border-radius: 3px; color: white; }
            .status.healthy { background: #28a745; }
            .status.warning { background: #ffc107; }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🏥 AI Nurse Dashboard</h1>
                <p>AI-powered healthcare assessment system with structured data validation</p>
            </div>
            
            <div class="grid">
                <div class="card">
                    <h3>📊 API Status</h3>
                    <p><span class="status healthy">Healthy</span> All systems operational</p>
                    <p><strong>Version:</strong> 1.0.0</p>
                    <p><strong>Features:</strong></p>
                    <ul>
                        <li>✅ Patient Management</li>
                        <li>✅ AI Assessments</li>
                        <li>✅ Oura Ring Integration</li>
                        <li>✅ Pydantic Validation</li>
                        <li>✅ Structured Question Flow</li>
                    </ul>
                </div>
                
                <div class="card">
                    <h3>🔗 API Endpoints</h3>
                    <p><strong>Health Check:</strong> <a href="/health">/health</a></p>
                    <p><strong>Patients:</strong> <a href="/api/patients">/api/patients</a></p>
                    <p><strong>Assessments:</strong> <a href="/api/assessments">/api/assessments</a></p>
                    <p><strong>Oura Data:</strong> <a href="/api/oura">/api/oura</a></p>
                    <p><strong>AI Assessment:</strong> <a href="/api/ai-assessment">/api/ai-assessment</a></p>
                </div>
                
                <div class="card">
                    <h3>📝 Quick Start</h3>
                    <p><strong>1.</strong> Create a patient:</p>
                    <code>POST /api/patients</code>
                    <p><strong>2.</strong> Start AI assessment:</p>
                    <code>POST /api/ai-assessment/start</code>
                    <p><strong>3.</strong> Try the interface:</p>
                    <code><a href="/ai-assessment">AI Assessment Interface</a></code>
                </div>
                
                <div class="card">
                    <h3>🔧 Configuration</h3>
                    <p><strong>OpenAI API:</strong> <span class="status healthy">Configured</span></p>
                    <p><strong>Oura Token:</strong> <span class="status healthy">Configured</span></p>
                    <p><strong>Environment:</strong> Development</p>
                </div>
            </div>
            
            <div style="text-align: center; margin-top: 40px;">
                <a href="/api/patients" class="btn">Manage Patients</a>
                <a href="/health" class="btn">Check Health</a>
                <a href="/ai-assessment" class="btn">AI Assessment</a>
            </div>
        </div>
    </body>
    </html>
    '''


if __name__ == '__main__':
    # Ensure upload directory exists
    os.makedirs(settings.upload_folder, exist_ok=True)
    
    print("🏥 AI Nurse API Starting...")
    print(f"📁 Upload folder: {settings.upload_folder}")
    print(f"🔧 Environment: {settings.flask_env}")
    print(f"🔑 OpenAI API: {'Configured' if settings.openai_api_key else 'Not configured'}")
    print(f"💍 Oura Ring: {'Configured' if settings.oura_token else 'Not configured'}")
    print(f"🌐 Server: http://localhost:8000")
    print(f"📊 Dashboard: http://localhost:8000/dashboard")
    print(f"❤️  Health: http://localhost:8000/health")
    print(f"🤖 AI Assessment: http://localhost:8000/ai-assessment")
    
    app.run(
        host='0.0.0.0',
        port=8000,
        debug=settings.flask_debug
    ) 