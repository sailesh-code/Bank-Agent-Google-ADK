# Bank Internal Policies Configuration

This configuration file (`bank_policies_config.py`) contains all the required fields and criteria for evaluating corporate line of credit requests. The configuration is designed specifically for large corporations and follows standard banking practices.

## Configuration Structure

### 1. BankPoliciesConfig Class
Contains all the bank's internal policies and thresholds:

- **Minimum Eligibility Criteria**: Revenue, credit score, financial ratio requirements
- **Credit Limit Calculations**: Maximum and minimum limits based on revenue
- **Interest Rates and Fees**: Base rates and risk adjustments
- **Collateral Requirements**: Coverage ratios and acceptable collateral types
- **Industry Risk Classifications**: Risk levels by industry sector
- **Financial Ratio Requirements**: Leverage, coverage, and liquidity ratios
- **Approval Limits**: Authority levels for different loan amounts
- **Documentation Requirements**: Required financial statements and audits
- **Monitoring and Covenants**: Reporting frequencies and site visit requirements

### 2. RequiredApplicationFields Class
Defines all required fields for a complete line of credit application:

- **Company Information**: Legal details, structure, industry classification
- **Financial Information**: 3-year historical financials and current position
- **Credit Information**: Credit scores, existing debt, payment history
- **Management Information**: Key executives, ownership structure, experience
- **Personal Guarantor Information**: For owners with >20% ownership
- **Collateral Information**: Assets offered as security
- **Loan Request Details**: Amount, purpose, repayment terms
- **Supporting Documentation**: Required legal and financial documents
- **Bank Relationship Information**: Existing accounts and relationship history

### 3. Key Configuration Values

#### Minimum Eligibility Criteria:
- Annual Revenue: $1,000,000 minimum
- Years in Business: 2 years minimum
- Credit Score: 600 minimum
- Debt Service Coverage Ratio: 1.25 minimum
- Current Ratio: 1.2 minimum

#### Credit Limits:
- Maximum: 15% of annual revenue or $10M (whichever is lower)
- Minimum: $100,000

#### Interest Rate Structure:
- Base Rate: 7.5%
- Risk Premiums by Industry:
  - Low Risk: +0%
  - Medium Risk: +0.75%
  - High Risk: +1.5%
  - Very High Risk: +3.0%

#### Collateral Requirements:
- Minimum Coverage: 150% of credit limit
- Discount Rates:
  - Real Estate: 20%
  - Equipment: 30%
  - Accounts Receivable: 15%
  - Securities: 25%
  - Cash Deposits: 0%

### 4. Industry Risk Classifications

**Low Risk**: Healthcare, Utilities, Food Processing, Professional Services, Technology
**Medium Risk**: Manufacturing, Retail, Transportation, Construction, Wholesale
**High Risk**: Oil & Gas, Mining, Agriculture, Hospitality, Real Estate
**Very High Risk**: Cryptocurrency, Gambling, Adult Entertainment, Cannabis

### 5. Approval Authority Limits

- Loan Officer: $250,000
- Senior Loan Officer: $500,000
- Credit Manager: $1,000,000
- Senior Credit Manager: $2,500,000
- Chief Credit Officer: $5,000,000
- Loan Committee: $10,000,000

## Usage

This configuration file will be imported and used by the bank agent tools and functions to:

1. **Validate Applications**: Check if applications meet minimum criteria
2. **Calculate Credit Limits**: Determine appropriate credit limits based on policies
3. **Price Loans**: Calculate interest rates based on risk factors
4. **Evaluate Collateral**: Assess collateral adequacy and value
5. **Route Approvals**: Direct applications to appropriate approval authority
6. **Generate Reports**: Create standardized evaluation reports

## Example Usage in Code

```python
from bank_policies_config import BANK_POLICIES, RequiredApplicationFields

# Check minimum eligibility
if company_revenue >= BANK_POLICIES.min_annual_revenue:
    # Proceed with evaluation
    pass

# Calculate maximum credit limit
max_limit = min(
    company_revenue * BANK_POLICIES.max_credit_limit_percentage_of_revenue,
    BANK_POLICIES.max_credit_limit_absolute
)

# Determine interest rate
industry_risk = BANK_POLICIES.industry_risk_levels.get(company_industry)
risk_premium = BANK_POLICIES.risk_premium_rates.get(industry_risk, 0)
base_rate = BANK_POLICIES.base_interest_rate
final_rate = base_rate + risk_premium
```

This configuration ensures consistent, policy-compliant evaluation of all corporate line of credit applications while providing the flexibility to adjust criteria as business conditions change.
