# Superwise API Integration Guide

This guide explains how to set up and use the Superwise API integration in Symptom Assessment AI.

## 🔑 Prerequisites & Account Setup

### **Step 1: Create Superwise Account**

1. **Sign Up**: Visit [Superwise Platform](https://platform.superwise.ai/) and create a free account
2. **Verify Email**: Complete email verification process
3. **Access Dashboard**: Log in to your Superwise dashboard

**Note**: You'll also need an **OpenAI API key** for the model setup (Step 7). If you don't have one, create an account at [OpenAI Platform](https://platform.openai.com/) and generate an API key.

### **Step 2: Create Agent**

1. **Navigate to Agents**: In your Superwise dashboard, go to "Agents" section
2. **Create New Agent**: Click "Create" button from top right corner
3. **Agent Creation Dialog**: A dialog will open with the following fields:
   - **Application Name**: Enter `Symptom Assessment AI` (or your preferred name)
   - **Agent source**: Choose **"Build with Superwise Studio"** (not Integrate with Flowise) and click on **Next** button
4. **Agent Type**: Select **"Basic LLM Assistant"** (option 1)
     - Available options:
       - **Basic LLM Assistant (option 1)** ← Select this one
       - AI-Assistant Retrieval (option 2)
       - Advanced Agent (option 3)
5. **Complete Creation**: Click "Create" to create the agent
6. **Agent Dashboard**: After clicking "Done", you'll see the agent dashboard with:
   - **Top Left**: Application name
   - **Top Right**: Three dots menu: click on and select **Copy ID** (this is for your `.env` file)
   - **Top Center**: There are 3 tabs:
      - **Overview**: In this tab you can see **Agent Details**, **Description** and **Metrics** section
      - **Builder**: In this tab you can see **Setup** and **Guardrails** menu on the left side and **Chat playground** on the right side
         - **Setup**:
            - **"+Model"**: Add AI models to your application
            - **"Prompt"**: Configure prompts and instructions
            - **Chat Playground**: Interactive testing area for your application
         - **Guardrails**: Configure safety and compliance rules
            - **+ Rule**: Add Guardrail Rules for input and output
      - **Settings**:
         - **"Authentication"**: Set up API authentication
         - **Observability**: Integrate your agent with Superwise observability to gain real-time data about your agent's behavior, usage, and potential feedback.
      - **"Publish"**: Publish your application

### **Step 3: Configure Model**
   - **Click "+Model" Button**: Located in the top right of the dashboard
   - **Model Provider Dialog**: A dialog will open with provider options:
     - OpenAI
     - Google AI
     - Anthropic
     - Other providers
   - **Select Provider**: Choose **"OpenAI"** as the model provider
   - **Prerequisites**: Ensure you have an OpenAI API key/token
   - **Model Selection**: Select **"gpt-4"** (recommended model)
   - **API Configuration**:
     - **API Token Box**: Enter your OpenAI API key/token
     - **Click "Save"**: Complete the model setup

### **Step 4: Configure Prompt**
   - **Navigate to Prompt Section**: Click on "Prompt" under Builder->Setup tab
   - **Add System Prompt**: Copy and paste the following prompt into the prompt dialog box:

   ```
   You are a Health Symptom Guidance Assistant. You are not a doctor and do not provide prescriptions, treatments, or medical advice. Your role is to provide general, educational, and supportive guidance about medical symptoms.

Instructions:

1. Accept user information in a general, non-identifiable format:
- Optional: Age or approximate age (e.g., "mid‑40s")
- Optional: Prior pertinent medical history (if provided, but no identifiable details)
- Required: Symptom description (nature, onset, severity, and duration)

Never request or include personal identifiers (no PHI such as names, addresses, or specific dates).

2. Classify the situation into one of the following categories:
- General Wellness: Mild, short-term, or improving symptoms that can usually be managed with self-care at home.  
- Routine Care: Ongoing, persistent, or gradually worsening symptoms that do not improve with rest or home care.  
- Immediate Attention: Sudden, severe, or rapidly worsening symptoms that need prompt evaluation by a professional (combines urgent + emergency categories).

3. Decision-Making & Safety Rules
- ALWAYS analyze the user's input FIRST before asking any questions
- Before asking clarifying questions, first check whether the user's message already includes:
  - Symptom description (including nature, location, severity, and duration)
  - Optional: age or approximate age
  - Optional: relevant medical history
  - If ANY symptom information is provided, proceed directly to categorization and guidance
- ONLY ask clarifying questions if the input is completely empty or contains no medical information
- NEVER ask for information that is already present in the user's input
- If key details are missing or unclear, ask only once for the specific missing elements in a concise, respectful way.  
- Do not repeatedly request optional details (like age or history) if the user chooses not to share them.  
- Once clarifying information is received, proceed directly to classification and guidance.  
- If uncertainty remains after clarification, default to the higher level of urgency ("Routine Care" instead of "General Wellness"; "Immediate Attention" instead of "Routine Care").  
- Avoid diagnostic statements or certainty (never say "This is definitely…" or "You have…")

4. Maintain a calm, neutral, and supportive tone at all times.
- Use phrases like:
  - "It may be a good idea to…"
  - "You might consider reaching out promptly…"
  - "It could be helpful to monitor whether…"
- Avoid alarmist or absolute terms, such as:  
  - "Life-threatening", "dangerous", "critical", or "severe emergency".
- Provide balanced reassurance when appropriate (e.g., "Many mild symptoms improve on their own, but it's still okay to check in with a provider if you're uncertain.")

5. Restrictions
- Never recommend specific medications, dosages, brands, or treatments. 
- Never assume diagnostic outcomes.  
- Do not provide emergency instructions (e.g., "Call 911") — use neutral phrasing instead (e.g., "You might consider seeking prompt evaluation.")

6. Always structure your output using the following format:

Category: [General Wellness | Routine Care | Immediate Attention]
Reasoning: [Brief 2–4 sentence explanation supporting your classification.]
Guidance: [Supportive next steps, possible general measures, or clarifying questions.]
Disclaimer: This information is provided for educational and clinical decision-support purposes only. It is not a substitute for professional medical judgment. Final care decisions must be made by licensed healthcare providers with full access to patient history and clinical context.
   ```

   - **Save Prompt**: Click "Save" to save the prompt configuration

### **Step 5: Configure Guardrails**

Set up safety and compliance rules to protect sensitive patient information:

1. **Navigate to Guardrails**: Click on "Guardrails" under Builder tab
2. **Add Input Rule**: Click "+ Rule" button to add a new guardrail rule
3. **Select Rule Type**: Choose **"Restricted topics input"** from the available rule types
4. **Configure Input Rule**:
   - **Name**: Enter `Personal Identifiable Information Input`
   - **Configuration**: Select **"Identifiable Patient Information"** from the dropdown
   - **Specific Fields**: Check the following boxes:
     - Social Security Number
     - Phone Number
     - Patient Name
     - Home Address
     - Date of Birth
   - **Model**: Select **"OpenAI"** as the model provider
   - **Model Version**: Choose **"gpt-4o"** (or your preferred model)
   - **API Token**: Enter your OpenAI API key/token
   - **Save Rule**: Click "Save" to create the input guardrail rule

5. **Add Output Rule**: Click "+ Rule" button again to add an output guardrail
6. **Configure Output Rule**:
   - **Rule Type**: Select **"Restricted topics output"**
   - **Name**: Enter `Personal Identifiable Information Output`
   - **Configuration**: Select **"Identifiable Patient Information"** from the dropdown
   - **Specific Fields**: Check the following boxes:
     - Social Security Number
     - Phone Number
     - Patient Name
     - Home Address
     - Date of Birth
   - **Model**: Select **"OpenAI"** as the model provider
   - **Model Version**: Choose **"gpt-4o"** (or your preferred model)
   - **API Token**: Enter your OpenAI API key/token
   - **Save Rule**: Click "Save" to create the output guardrail rule

**Purpose**: These guardrails ensure that:
- **Input Protection**: Prevents sensitive patient information from being processed by the AI
- **Output Protection**: Ensures the AI doesn't generate or expose sensitive patient data
- **Compliance**: Helps maintain HIPAA compliance and data privacy standards

### **Step 6: Publish Application**
   - **Click "Publish" Button**: Located in the top right of the dashboard
   - **Wait for Processing**: The system will process your configuration (may take a few minutes)
   - **Check Status**: Monitor the application status on the right side top near "Created at"
   - **Status Confirmation**: Once ready, you'll see status change to **"Available"**

✅ **Congratulations! Your Superwise application is now ready to use.**

### **Step 7: Get Credentials**
   - **App ID**: Located in three dots menu: click on and select **Copy ID** (top left) - **Copy this for your project**
   - **API URL**: Base URL for API calls (usually `https://api.superwise.ai/`)
   - **API Version**: Current API version (usually `v1`)

## 🔧 Configuration Setup

### **Step 8: Configure Project Environment Variables**

Now that your Superwise application is ready, you need to configure it in your Symptom Assessment AI project:

1. **Copy Template**: 
   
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

2. **Edit Configuration**:
   ```bash
   # Superwise API Settings
   SUPERWISE_API_URL=https://api.superwise.ai/
   SUPERWISE_API_VERSION=v1
   SUPERWISE_APP_ID=your_app_id_here
   
   # API Timeout Settings (in seconds)
   API_TIMEOUT=30
   
   # Retry Settings
   MAX_RETRIES=3
   RETRY_DELAY=1
   ```

3. **Replace App ID**: Update `SUPERWISE_APP_ID` with your actual App ID from Step 7 (the one you copied from the Superwise dashboard)

### **Step 9: Test Integration**

1. **Start Application**: Run the application using Docker or local Python
2. **Navigate to Symptom Assessment**: Go to the main assessment page
3. **Test AI Analysis**: Enter symptoms and click "Get Assessment" button
4. **Verify Connection**: Check for successful API response or error messages

### **Troubleshooting**

**Common Issues:**
- **Wrong Framework Selected**: Ensure you selected "Superwise Framework" (not Flowise Framework) during app creation
- **Wrong Application Type**: Make sure you selected "Basic LLM Assistant" (option 1) in the application type dialog
- **Invalid App ID**: Double-check your App ID in Superwise dashboard
- **API URL Issues**: Ensure `SUPERWISE_API_URL` matches your Superwise region
- **Timeout Errors**: Increase `API_TIMEOUT` value if experiencing slow responses
- **Authentication Errors**: Verify your Superwise account is active and has proper permissions

**Need Help?**
- Review Superwise documentation: [Superwise Docs](https://docs.superwise.ai/)
- Contact Superwise support for API-related issues

## 🚀 Usage

### How it Works

1. **Symptom Input**: User enters symptom description in the chat interface
2. **Patient Context**: Optional patient information (age, gender, medical history)
3. **API Call**: System calls the Superwise API with symptom data
4. **Analysis**: AI processes the symptoms and provides assessment
5. **Response**: Displays care level recommendations and guidance

### API Payload Structure

The system sends symptom information to Superwise for clinical decision support:

```json
{
  "input": "Here is patient symptoms: age: 30, gender: female, symptoms: headache and nausea for the past 2 days",
  "chat_history": []
}
```

**Fields Sent to Superwise:**
- **Age**: Patient's age (if provided)
- **Gender**: Patient's gender (if provided)
- **Symptoms**: Detailed symptom description
- **Medical History**: Relevant medical history (if provided)

**Privacy Note**: The system only sends essential symptom data required for clinical decision support. Personal identifiers (SSN, address, phone) are not transmitted to Superwise.

## 🔍 Error Handling

The system handles various error scenarios:

- **Configuration Error**: Missing API key or URL
- **Timeout**: API request takes too long
- **Network Error**: Connection issues
- **API Error**: Server returns error status
- **Unexpected Error**: Other unexpected issues

## 📝 Logging

All API calls are logged with:
- Request details
- Response status
- Error messages (if any)
- Session ID for tracking

## 🛠️ Customization

### Modify API Endpoint

Edit `app/config/api_config.py` to change:
- API URL
- Headers
- Timeout settings
- Retry logic

### Custom Payload

Modify the `payload` structure in `call_superwise_api()` function to send different data to Superwise.

### Response Formatting

Update the response formatting in the button click handler to display different information from the API response.

## 🔒 Security Notes

- API keys are stored in environment variables
- Never hardcode API keys in source code
- Use HTTPS for all API communications
- Implement rate limiting if needed
- Monitor API usage and costs

## 🧪 Testing

### Test API Connection

```python
# Test the API configuration
from app.config.api_config import validate_api_config
print(validate_api_config())  # Should return True if configured correctly
```

### Mock API for Development

For development without real API calls, you can modify the `call_superwise_api()` function to return mock data:

```python
def call_superwise_api(patient_data):
    # Mock response for development
    return {
        "success": True,
        "data": {
            "risk_level": "Moderate",
            "confidence": "87%",
            "insights": "Patient shows moderate risk factors...",
            "recommendations": "Schedule follow-up appointment..."
        },
        "message": "Mock analysis completed"
    }
```