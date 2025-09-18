# Bank Risk Assessment Agent with Gemini

A Google Agent Development Kit (ADK) agent that uses a Gemini model to perform initial risk assessment for corporate line of credit applications based on bank internal policies.

## Project Structure

```
.
├── sum_agent/
│   ├── __init__.py
│   ├── agent.py          # Main bank risk assessment agent
│   └── tools.py          # Risk assessment tool functions
├── bank_policies_config.py  # Bank internal policies configuration
├── test_risk_assessment.py  # Test script for risk assessment
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Setup and Installation

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up Google Cloud Credentials (if required):**
   Make sure you have the necessary credentials to access Gemini models.

## Running the Agent

### Using ADK Web Interface

To visualize and interact with the agent using ADK Web:

```bash
adk web
```

This will launch the ADK web interface where you can:
- Select the `bank_risk_assessment_agent`
- Provide corporate line of credit application data
- See the risk assessment results (PASS/FAIL) with detailed analysis

### Features

- **Gemini Integration**: Uses `gemini-2.0-flash-exp` model for intelligent risk assessment
- **Risk Assessment Tool**: Comprehensive initial risk evaluation for corporate line of credit applications
- **Bank Policy Integration**: Uses configurable bank internal policies from `bank_policies_config.py`
- **Multi-Criteria Analysis**: Evaluates industry eligibility, loan limits, jurisdiction, financials, and more
- **Detailed Reporting**: Provides PASS/FAIL results with specific reasons for each criterion
- **ADK Web Visualization**: Can be visualized and tested using the ADK web interface

### Risk Assessment Criteria

The agent evaluates applications based on:

1. **Industry Eligibility**: Checks against permitted/restricted industries using NAICS codes
2. **Loan Amount Limits**: Validates requested amount against min/max thresholds
3. **Geographic Focus**: Ensures jurisdiction is acceptable for lending
4. **Minimum Revenue**: Verifies company meets minimum annual revenue requirements
5. **Debt-to-Asset Ratio**: Assesses financial leverage and risk
6. **Basic Financial Health**: Evaluates profitability, asset utilization, and equity position

### Usage Example

The agent accepts comprehensive application data including:
- Company information (name, jurisdiction, industry code, tax ID)
- Financial data (revenue, income, assets, liabilities)
- Loan details (amount, purpose, terms)
- Contact and compliance information

**Sample Response:**
```json
{
  "overall_status": "PASS",
  "assessment_summary": "Passed 6/6 initial risk checks",
  "next_steps": "Proceed to detailed underwriting",
  "detailed_results": [
    {
      "check": "Industry Eligibility",
      "status": "PASS", 
      "reason": "Industry 'professional_services' is acceptable"
    }
  ]
}
```

## Agent Details

- **Model**: `gemini-2.0-flash-exp`
- **Name**: `bank_risk_assessment_agent`
- **Tool**: `perform_initial_risk_assessment` - evaluates corporate credit applications
- **Description**: A bank agent that performs initial risk assessment for corporate line of credit applications

## Testing

Run the test suite to see the risk assessment tool in action:

```bash
python test_risk_assessment.py
```

This will test three scenarios:
- **Passing Application**: Well-qualified company that meets all criteria
- **Failing Application**: High-risk company that fails multiple checks  
- **Marginal Application**: Borderline company that just meets requirements
