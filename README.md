<div align="left">

<a href="https://superwise.ai/" target="_blank">
<img src="app/assets/superwise_logo.svg" alt="SUPERWISE® Logo" width="350"/></a>

**Powered by SUPERWISE® — Leading Agentic Governance & Operations Solutions**

[![Powered by SUPERWISE®](https://img.shields.io/badge/Powered%20by-SUPERWISE®-0052CC?style=for-the-badge&logo=superuser)](https://superwise.ai)
[![AI Healthcare](https://img.shields.io/badge/AI%20Healthcare-Assessment-00A86B?style=for-the-badge&logo=medical)](https://superwise.ai)
[![Enterprise Ready](https://img.shields.io/badge/Enterprise-Ready-gold?style=for-the-badge&logo=enterprise)](https://superwise.ai)

</div>

## Symptom Assessment AI

Healthcare systems worldwide are overwhelmed by increasing patient demand, rising emergency room utilization, and limited clinical staffing. Patients often struggle to determine whether their symptoms require urgent attention, a general visit, or simple self-care—leading to inappropriate care choices, delayed treatment, and growing costs.

**Symptom Assessment AI**, powered by the **SUPERWISE®** Agent Platform, provides an intelligent, conversational triage assistant that helps patients describe symptoms in natural language and receive clear, safe, and structured care-level guidance. Its built-in governance, PHI detection, and policy enforcement ensure that every interaction remains medically responsible, ethically aligned, and compliant with privacy standards.

**Symptom Assessment AI** improves patient access, reduces system pressure, and serves as a scalable blueprint for responsible AI in healthcare triage.

## 🏢 **Ready for Business?**

**Transform your business operations with Superwise AI**: [Get Started with Superwise](https://docs.superwise.ai/docs/introduction-to-superwise) - Enterprise-grade AI governance, risk & compliance solutions for healthcare and other businesses.

## 1. Introduction
Patients often face uncertainty when evaluating symptoms:

-   "Do I need to go to the ER?"
-   "Should I see a doctor?"
-   "Is this something I can monitor at home?"

Without proper guidance, they may:

-   Overreact → increasing unnecessary ER visits
-   Underreact → delaying care for serious conditions

Traditional triage tools often fail due to:

-   Long wait times
-   Rigid decision trees
-   Poor natural language understanding
-   Manual and slow processes

Symptom Assessment AI addresses these limitations using conversational
intelligence powered by **SUPERWISE®** governance.

## 2. Solution Overview

Symptom Assessment AI delivers structured triage recommendations based
on natural-language symptom descriptions.

### Core Capabilities

-   Natural language understanding
-   Pattern recognition (severity, onset, duration, body system)
-   Red-flag symptom detection
-   Categorization into:
    -   Emergency Care
    -   General Medical Care
    -   Routine Care / Self-Care
-   Clear explanations and next steps
-   Full governance and policy enforcement

Optional patient context inputs include:

-   Age
-   Gender
-   Medical history
-   Additional details

The system converts free text into structured medical summaries.

## 3. SUPERWISE® Agent Workflow

### Step 1 - Patient Input Collection

Patients describe symptoms naturally.

Example:
"Sharp pain on the right side of my chest when I breathe deeply."

### Step 2 - Safety & PHI Screening

Automatic detection of:

-   Names
-   Addresses
-   Phone numbers
-   SSNs
-   Emails
-   Any prohibited sensitive data

If PHI is detected → processing stops and a Guardrail Violation is
triggered.

### Step 3 - Symptom Interpretation

Identification of:

-   Severity
-   Onset and timeline
-   Aggravating factors
-   Body system involvement
-   Red flags
-   Suggested next steps

### Step 4 - Care-Level Recommendation

Classification into:

- #### A. Urgent / Emergency Care

   For life-threatening or rapidly worsening symptoms.

- #### B. General Medical Care

   Requires evaluation by a clinician.

- #### C. Routine Care / Self-Care

   Minor symptoms manageable at home.

Each recommendation includes rationales and safety disclaimers.

## 4. Why This Matters
Symptom Assessment AI addresses critical healthcare challenges:

### Overuse of Emergency Departments

-  Up to 40% of ER visits are avoidable.

-  AI-enabled triage can direct patients toward the correct entry point.

### Patient Anxiety & Confusion

-  People often lack the medical knowledge to evaluate symptoms safely.

-  AI guidance reduces uncertainty and panic.

### Operational Efficiency

-  Care navigation teams, nurse triage centers, and digital health platforms can automate first-line triage.

### Telemedicine Optimization

-  Pre-visit summaries reduce clinician time and improve care continuity.

### Governance & Trust

-  SUPERWISE® ensures triage remains safe, compliant, and auditable.

## 5. SUPERWISE® Governance & Responsible AI

SUPERWISE® ensures Symptom Assessment AI is:

-   Safe - Guardrails prevent unsafe medical advice
-   Compliant - Detects PHI/PII before processing
-   Explainable - Transparent reasoning and outputs
-   Governed - Strict policies and escalation rules
-   Observable - Performance dashboards and audits
-   Scalable - Extendable multi-agent workflows

## 6. Business Impact

### Healthcare Providers

-   Reduce triage burden
-   Improve operational flow
-   Reduce unnecessary ER visits

### Digital Health Startups

-   Embed safe triage into products
-   Build enterprise trust
-   Differentiate in the market

### Health Insurers

-   Direct members to cost-effective care
-   Reduce avoidable claims

### Virtual Care Organizations

-   Pre-structured patient info
-   Faster digital consultations

## 7. Future Roadmap

-   EHR / FHIR integration
-   Telehealth routing workflows
-   Multilingual triage
-   Advanced escalation guardrails
-   Multi-agent orchestration

## Conclusion

Symptom Assessment AI showcases how responsible, governed AI--powered
by the **SUPERWISE®** platform--can modernize patient triage while
prioritizing safety, transparency, and trust. It enables healthcare
organizations to provide faster, safer, and more accessible care through
structured, conversational AI-driven assessment.

### 🚀 Quick Start

### Prerequisites

- **Superwise Account**: Create account and application (see [Superwise Agent Setup Guide](docs/SUPERWISE_AGENT_SETUP_GUIDE.md#prerequisites--account-setup))

### Setup Steps

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd symptom_assessment_ai
   ```

2. **Set up environment variables**:

   **Linux/Mac:**
   ```bash
   cp .env.example .env
   ```

   **Windows (Command Prompt):**
   ```cmd
   copy .env.example .env
   ```

   **Windows (PowerShell):**
   ```powershell
   Copy-Item .env.example .env
   ```

   **All Systems:** Edit the `.env` file with your Superwise Agent credentials (see [Superwise Agent Setup Guide](docs/SUPERWISE_AGENT_SETUP_GUIDE.md))

### Option 1: Docker (Recommended)

1. **Prerequisites**:
   - Install [Docker Desktop](https://www.docker.com/products/docker-desktop/)

2. **Quick Launch**:
   ```bash
   # Build and run
   docker-compose up --build

   # Run in background
   docker-compose up -d

   # Stop
   docker-compose down
   ```

3. Open your browser and navigate to `http://localhost:9000`

### Option 2: Local Python Installation

1. **Prerequisites**:
   - Python 3.8+ installed

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   streamlit run app/main.py --server.port 9000
   ```

4. Open your browser and navigate to `http://localhost:9000`

## ✨ Features

- **🤖 AI-Powered Assessment**: Superwise AI analyzes symptom descriptions and provides intelligent care recommendations
- **💬 Conversational Interface**: Natural language symptom input with context awareness
- **🏥 Care Level Recommendations**: Emergency, urgent, routine, or self-care guidance
- **📋 Assessment History**: Track previous assessments and outcomes
- **📊 Analytics Dashboard**: View assessment trends and patterns
- **🛡️ Safety Monitoring**: Built-in emergency detection and safety alerts
- **🔄 Real-time Analysis**: Immediate assessment and recommendations with confidence scoring

## 🛡️ Guardrails & Safety

### **Safety System**
- **Emergency Detection**: Automatic identification of life-threatening symptoms
- **Care Level Classification**: Intelligent categorization into appropriate care levels
- **Safety Validation**: Built-in safety checks and validation alerts
- **Context Awareness**: Maintains conversation context for better assessments

**Where to Find Safety Features:**
- **Assessment Interface**: Real-time safety alerts during symptom input
- **Care Recommendations**: Clear care level guidance with reasoning
- **History Tracking**: Safety alerts and emergency detections in assessment history
- **Analytics**: Safety metrics and emergency detection patterns

### **AI Governance & Monitoring**
- **Response Quality**: AI confidence scoring and response validation
- **Error Handling**: Graceful handling of API failures and timeouts
- **Logging System**: Comprehensive logging with file and console output
- **Health Checks**: Docker health monitoring with Streamlit health endpoints

**Where to Find Monitoring:**
- **Logs**: Check `logs/` directory for detailed application logs
- **Docker Health**: Monitor container health via `docker-compose ps`
- **Assessment History**: View AI confidence scores and response quality
- **Error Handling**: Monitor API failures and system events

## 🏗️ Project Structure

```
symptom_assessment_ai/
├── app/
│   ├── components/              # Reusable UI components
│   │   ├── header.py            # Application header
│   │   ├── sidebar.py           # Navigation sidebar
│   │   ├── chat_interface.py    # Conversational symptom input
│   │   ├── assessment_history.py # Assessment history display
│   │   ├── landing_page.py      # Landing page component
│   │   └── api_client.py        # API client utilities
│   ├── config/                  # Configuration settings
│   │   ├── settings.py          # Application settings
│   │   └── api_config.py        # Superwise API configuration
│   ├── utils/                   # Utility functions
│   │   ├── css_styles.py        # Custom CSS styles
│   │   ├── logger.py            # Logging utilities
│   │   ├── superwise_client.py  # Superwise API client
│   │   ├── assessment_utils.py  # Assessment utility functions
│   │   └── assessment_enums.py  # Assessment-related enums
│   ├── assets/                  # Static assets
│   │   ├── superwise_logo.svg   # Superwise branding
│   │   ├── superwise_icon.svg   # Application icon
│   │   ├── superwise_white_logo.png # White logo variant
│   │   └── image_doctor_banner.avif # Doctor banner image
│   └── main.py                  # Main application entry point
├── tests/                       # Test files
│   ├── __init__.py             # Test package initialization
│   ├── conftest.py             # Pytest fixtures and configuration
│   ├── test_assessment_enums.py # Assessment category enum tests
│   ├── test_assessment_utils.py # Assessment utility function tests
│   └── test_superwise_client.py # Superwise API client tests
├── docs/                        # Documentation files
│   ├── DOCKER_README.md         # Docker setup guide
│   ├── PROJECT_OVERVIEW.md      # Project architecture overview
│   └── SUPERWISE_AGENT_SETUP_GUIDE.md # Superwise Agent setup guide
├── logs/                        # Application logs
├── requirements.txt             # Python dependencies
├── docker-compose.yml          # Docker configuration
├── Dockerfile                  # Docker image definition
├── .flake8                     # Linting configuration
├── pyproject.toml             # Black formatting and pytest configuration
├── env.example                 # Environment variables template
├── LICENSE                     # MIT License
└── README.md                   # This file
```

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly
- **AI Integration**: Superwise API
- **Styling**: Custom CSS with Streamlit components
- **Containerization**: Docker & Docker Compose
- **Environment**: Python 3.8+

## 📚 Documentation

For detailed information about specific aspects of the project, please refer to:

- **[Docker Setup Guide](docs/DOCKER_README.md)** - Comprehensive Docker deployment instructions
- **[Project Overview](docs/PROJECT_OVERVIEW.md)** - Detailed architecture and feature descriptions
- **[Superwise Agent Setup Guide](docs/SUPERWISE_AGENT_SETUP_GUIDE.md)** - AI integration setup and usage

## 🔧 Configuration

### Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
# Superwise API Configuration
SUPERWISE_API_URL=https://api.superwise.ai/
SUPERWISE_API_VERSION=v1
SUPERWISE_APP_ID=YOUR_SUPERWISE_APP_ID

# API Timeout Settings
API_TIMEOUT=60
MAX_RETRIES=3
RETRY_DELAY=1
```

**Note**: The Superwise API configuration is required for AI features to work properly.

## 🔒 Data Privacy & Compliance

### **Important Disclaimers**

⚠️ **This application uses SYNTHETIC DUMMY DATA for demonstration purposes only.**

- **No Real Patient Data**: All patient information in this application is artificially generated
- **Educational Purpose**: This is a demonstration/educational project, not a production healthcare system
- **Data Sources**: Patient data is generated through user input and session state

🚨 **CRITICAL SECURITY LIMITATIONS - NOT PRODUCTION READY:**

- **No Authentication**: Application has no user login or authentication system
- **No Authorization**: No access controls or user permission management
- **No Data Encryption**: Patient data is stored and transmitted without encryption
- **No Session Management**: No secure session handling or user state management
- **No Access Logging**: No audit trails for data access or user activities
- **No Input Validation**: Limited input sanitization and validation
- **No HTTPS Enforcement**: No SSL/TLS encryption for data transmission

**⚠️ DO NOT USE WITH REAL PATIENT DATA - FOR DEMONSTRATION ONLY**

### **HIPAA & PHI Considerations**

**For Production Use:**
- **HIPAA Compliance**: Ensure proper HIPAA compliance before handling real patient data
- **PHI Protection**: Implement proper safeguards for Protected Health Information (PHI)
- **Data Encryption**: Use encryption for data at rest and in transit
- **Access Controls**: Implement proper user authentication and authorization
- **Audit Logging**: Maintain comprehensive audit trails for all data access
- **Business Associate Agreements**: Ensure all third-party services (like Superwise API) have proper BAAs

**Current Implementation:**
- ✅ **Synthetic Data Only**: No real patient data is processed
- ✅ **Local Processing**: Data stays within your local environment
- ✅ **No External Storage**: No data is sent to external databases
- ⚠️ **API Integration**: Superwise API calls may transmit synthetic data (configure accordingly)

### **Clinical Decision Support (CDS) Disclaimer**

**This application is NOT a Clinical Decision Support (CDS) system.** It provides general health guidance and educational information only. CDS systems are designed for healthcare professionals to support clinical decision-making with evidence-based recommendations, treatment protocols, and diagnostic support. This application serves as a general health information tool for educational purposes and should not be used for clinical decision-making.

### **Security Best Practices**

1. **Environment Variables**: Never commit real API keys or sensitive data
2. **Data Validation**: Implement proper input validation and sanitization
3. **Error Handling**: Avoid exposing sensitive information in error messages
4. **Logging**: Be cautious about logging sensitive data
5. **Network Security**: Use HTTPS in production environments

**Note**: This application is for educational/demonstration purposes. For production healthcare applications, consult with legal and compliance experts regarding HIPAA requirements.

## 🧪 Testing & Code Quality

### **Linting & Code Formatting**

This project uses automated code quality tools to maintain consistent code style and catch potential issues.

**Run Linting:**
```bash
# Check code style and catch issues
flake8 app/

# Format code automatically
black app/
```

**Configuration Files:**
- `.flake8` - Linting configuration
- `pyproject.toml` - Black formatting and pytest configuration

### **Running Tests**

#### **Option 1: With Docker (Recommended)**

```bash
# Run all tests in Docker container
docker-compose exec app pytest tests/ -v

# Run tests with coverage
docker-compose exec app pytest tests/ --cov=app --cov-report=html

# Run specific test file
docker-compose exec app pytest tests/test_assessment_utils.py -v

# Run tests with specific markers
docker-compose exec app pytest tests/ -m "not slow" -v
```

#### **Option 2: Local Python Installation**

```bash
# Install test dependencies
pip install -r requirements.txt

# Run all tests
pytest tests/ -v

# Run tests with coverage
pytest tests/ --cov=app --cov-report=html

# Run specific test file
pytest tests/test_assessment_utils.py -v

# Run tests with specific markers
pytest tests/ -m "not slow" -v
```

### **Test Structure**

```
tests/
├── __init__.py                 # Test package initialization
├── conftest.py                # Pytest fixtures and configuration
├── test_assessment_enums.py   # Assessment category enum tests
├── test_assessment_utils.py   # Assessment utility function tests
└── test_superwise_client.py   # Superwise API client tests
```

### **Test Coverage**

The test suite covers:
- **Assessment Enums**: Category validation and mapping
- **Assessment Utils**: Response parsing and validation
- **API Client**: Superwise API integration and error handling
- **Configuration**: Environment variable handling

**View Coverage Report:**
```bash
# Generate HTML coverage report
pytest tests/ --cov=app --cov-report=html
# Open htmlcov/index.html in your browser
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. **Run tests**: `pytest tests/ -v`
5. **Check code quality**: `flake8 app/ && black app/`
6. Add tests for new functionality
7. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support and questions:
- Check the [documentation files](#-documentation) above
- Review the [Docker Setup Guide](docs/DOCKER_README.md) for deployment issues
- Consult the [Superwise Agent Setup Guide](docs/SUPERWISE_AGENT_SETUP_GUIDE.md) for AI integration help