"""
Bank Internal Policies Configuration for Corporate Line of Credit Evaluation
This configuration file contains all required fields and criteria that will be used
by the bank agent tools and functions for evaluating line of credit requests from corporations.
"""

from typing import Dict, List, Any
from dataclasses import dataclass
from enum import Enum

class IndustryRiskLevel(Enum):
    LOW = "low"
    MEDIUM = "medium" 
    HIGH = "high"
    VERY_HIGH = "very_high"

class CreditRating(Enum):
    EXCELLENT = "excellent"  # 750+
    GOOD = "good"           # 650-749
    FAIR = "fair"           # 550-649
    POOR = "poor"           # Below 550

class CollateralType(Enum):
    REAL_ESTATE = "real_estate"
    EQUIPMENT = "equipment"
    INVENTORY = "inventory"
    ACCOUNTS_RECEIVABLE = "accounts_receivable"
    SECURITIES = "securities"
    CASH_DEPOSITS = "cash_deposits"

@dataclass
class BankPoliciesConfig:
    """Configuration class containing all bank internal policies for line of credit evaluation"""
    
    # MINIMUM ELIGIBILITY CRITERIA
    min_annual_revenue: float = 1_000_000.0  # Minimum $1M annual revenue
    min_years_in_business: int = 2  # Minimum 2 years in operation
    min_credit_score: int = 600  # Minimum business credit score
    min_debt_service_coverage_ratio: float = 1.25  # Minimum DSCR
    max_debt_to_equity_ratio: float = 4.0  # Maximum debt-to-equity ratio
    min_current_ratio: float = 1.2  # Minimum current ratio (current assets/current liabilities)
    
    # CREDIT LIMIT CALCULATIONS
    max_credit_limit_percentage_of_revenue: float = 0.15  # Max 15% of annual revenue
    max_credit_limit_absolute: float = 10_000_000.0  # Maximum $10M credit limit
    min_credit_limit: float = 100_000.0  # Minimum $100K credit limit
    
    # DYNAMIC LENDING RATIO MODEL
    base_lending_ratio: float = 0.15  # Base 15% of annual revenue for lending decisions
    
    # REPAYMENT DURATION POLICIES
    # Loan purpose-based duration limits (in months)
    loan_purpose_duration_limits: Dict[str, Dict[str, int]] = None
    
    # INTEREST RATES AND FEES (Annual Percentage)
    base_interest_rate: float = 7.5  # Base rate
    risk_premium_rates: Dict[IndustryRiskLevel, float] = None
    credit_score_adjustments: Dict[CreditRating, float] = None
    
    # COLLATERAL REQUIREMENTS
    min_collateral_coverage_ratio: float = 1.5  # 150% collateral coverage
    acceptable_collateral_types: List[CollateralType] = None
    collateral_valuation_discount_rates: Dict[CollateralType, float] = None
    
    # INDUSTRY RISK CLASSIFICATIONS
    industry_risk_levels: Dict[str, IndustryRiskLevel] = None
    prohibited_industries: List[str] = None
    
    # FINANCIAL RATIO REQUIREMENTS
    max_leverage_ratio: float = 6.0  # Maximum total debt / EBITDA
    min_interest_coverage_ratio: float = 2.5  # EBITDA / Interest Expense
    min_quick_ratio: float = 1.0  # (Current Assets - Inventory) / Current Liabilities
    max_accounts_receivable_days: int = 90  # Maximum days sales outstanding
    
    # DOCUMENTATION REQUIREMENTS
    required_financial_statements_years: int = 3
    required_tax_returns_years: int = 3
    audit_requirement_threshold: float = 5_000_000.0  # Audited statements required for >$5M revenue
    
    # APPROVAL LIMITS (by credit officer level)
    approval_limits: Dict[str, float] = None
    
    # MONITORING AND COVENANTS
    financial_covenant_testing_frequency: str = "quarterly"
    required_financial_reporting_frequency: str = "monthly"
    site_visit_requirement_threshold: float = 2_000_000.0  # Site visit required for >$2M requests
    
    # PERSONAL GUARANTY REQUIREMENTS
    personal_guaranty_threshold: float = 500_000.0  # Required for loans >$500K
    min_personal_credit_score_guarantor: int = 650
    max_guarantor_age: int = 70
    
    def __post_init__(self):
        """Initialize default values for complex fields"""
        if self.risk_premium_rates is None:
            self.risk_premium_rates = {
                IndustryRiskLevel.LOW: 0.0,
                IndustryRiskLevel.MEDIUM: 0.75,
                IndustryRiskLevel.HIGH: 1.5,
                IndustryRiskLevel.VERY_HIGH: 3.0
            }
        
        if self.credit_score_adjustments is None:
            self.credit_score_adjustments = {
                CreditRating.EXCELLENT: -0.5,  # 0.5% discount
                CreditRating.GOOD: 0.0,        # No adjustment
                CreditRating.FAIR: 1.0,        # 1% premium
                CreditRating.POOR: 2.5         # 2.5% premium
            }
        
        if self.acceptable_collateral_types is None:
            self.acceptable_collateral_types = [
                CollateralType.REAL_ESTATE,
                CollateralType.EQUIPMENT,
                CollateralType.ACCOUNTS_RECEIVABLE,
                CollateralType.SECURITIES,
                CollateralType.CASH_DEPOSITS
            ]
        
        if self.collateral_valuation_discount_rates is None:
            self.collateral_valuation_discount_rates = {
                CollateralType.REAL_ESTATE: 0.20,      # 20% discount from appraised value
                CollateralType.EQUIPMENT: 0.30,        # 30% discount
                CollateralType.INVENTORY: 0.50,        # 50% discount
                CollateralType.ACCOUNTS_RECEIVABLE: 0.15,  # 15% discount
                CollateralType.SECURITIES: 0.25,       # 25% discount
                CollateralType.CASH_DEPOSITS: 0.0      # No discount
            }
        
        if self.industry_risk_levels is None:
            self.industry_risk_levels = {
                # Low Risk Industries
                "healthcare_services": IndustryRiskLevel.LOW,
                "utilities": IndustryRiskLevel.LOW,
                "food_processing": IndustryRiskLevel.LOW,
                "professional_services": IndustryRiskLevel.LOW,
                "technology_software": IndustryRiskLevel.LOW,
                
                # Medium Risk Industries  
                "manufacturing": IndustryRiskLevel.MEDIUM,
                "retail_trade": IndustryRiskLevel.MEDIUM,
                "transportation": IndustryRiskLevel.MEDIUM,
                "construction": IndustryRiskLevel.MEDIUM,
                "wholesale_trade": IndustryRiskLevel.MEDIUM,
                
                # High Risk Industries
                "oil_gas": IndustryRiskLevel.HIGH,
                "mining": IndustryRiskLevel.HIGH,
                "agriculture": IndustryRiskLevel.HIGH,
                "hospitality": IndustryRiskLevel.HIGH,
                "real_estate": IndustryRiskLevel.HIGH,
                
                # Very High Risk Industries
                "cryptocurrency": IndustryRiskLevel.VERY_HIGH,
                "gambling": IndustryRiskLevel.VERY_HIGH,
                "adult_entertainment": IndustryRiskLevel.VERY_HIGH,
                "cannabis": IndustryRiskLevel.VERY_HIGH
            }
        
        if self.prohibited_industries is None:
            self.prohibited_industries = [
                "illegal_activities",
                "money_laundering",
                "terrorist_financing", 
                "weapons_manufacturing",
                "tobacco_manufacturing",
                "payday_lending"
            ]
        
        if self.approval_limits is None:
            self.approval_limits = {
                "loan_officer": 250_000.0,
                "senior_loan_officer": 500_000.0,
                "credit_manager": 1_000_000.0,
                "senior_credit_manager": 2_500_000.0,
                "chief_credit_officer": 5_000_000.0,
                "loan_committee": 10_000_000.0
            }
        
        if self.loan_purpose_duration_limits is None:
            self.loan_purpose_duration_limits = {
                "working_capital": {"max_duration": 36, "min_duration": 12},
                "working capital": {"max_duration": 36, "min_duration": 12},
                "inventory_financing": {"max_duration": 24, "min_duration": 6},
                "inventory financing": {"max_duration": 24, "min_duration": 6},
                "equipment_purchase": {"max_duration": 60, "min_duration": 24},
                "equipment purchase": {"max_duration": 60, "min_duration": 24},
                "business_expansion": {"max_duration": 84, "min_duration": 36},
                "business expansion": {"max_duration": 84, "min_duration": 36},
                "general_business_purposes": {"max_duration": 48, "min_duration": 12},
                "general business purposes": {"max_duration": 48, "min_duration": 12},
                "cash_flow_management": {"max_duration": 24, "min_duration": 6},
                "cash flow management": {"max_duration": 24, "min_duration": 6},
                "seasonal_financing": {"max_duration": 18, "min_duration": 3},
                "seasonal financing": {"max_duration": 18, "min_duration": 3},
                "bridge_financing": {"max_duration": 12, "min_duration": 3},
                "bridge financing": {"max_duration": 12, "min_duration": 3},
                "acquisition_financing": {"max_duration": 72, "min_duration": 24},
                "acquisition financing": {"max_duration": 72, "min_duration": 24},
                "refinancing": {"max_duration": 60, "min_duration": 12},
                "debt_consolidation": {"max_duration": 60, "min_duration": 12},
                "debt consolidation": {"max_duration": 60, "min_duration": 12}
            }

# REQUIRED APPLICATION FIELDS
class RequiredApplicationFields:
    """Defines all required fields for a corporate line of credit application"""
    
    # COMPANY INFORMATION
    COMPANY_INFO = {
        "legal_business_name": str,
        "dba_name": str,  # Doing Business As name
        "business_address": dict,  # street, city, state, zip, country
        "mailing_address": dict,   # if different from business address
        "employer_identification_number": str,  # EIN/Tax ID
        "date_established": str,   # ISO date format
        "state_of_incorporation": str,
        "business_structure": str, # Corporation, LLC, Partnership, etc.
        "industry_classification": str,  # NAICS code
        "industry_description": str,
        "number_of_employees": int,
        "business_website": str,
        "primary_business_activity": str
    }
    
    # FINANCIAL INFORMATION (Last 3 Years)
    FINANCIAL_INFO = {
        "annual_revenue": List[float],  # Last 3 years
        "net_income": List[float],      # Last 3 years  
        "total_assets": List[float],    # Last 3 years
        "total_liabilities": List[float], # Last 3 years
        "current_assets": float,
        "current_liabilities": float,
        "cash_and_equivalents": float,
        "accounts_receivable": float,
        "inventory": float,
        "accounts_payable": float,
        "long_term_debt": float,
        "shareholders_equity": float,
        "ebitda": List[float],          # Last 3 years
        "working_capital": float,
        "monthly_cash_flow": List[float] # Last 12 months
    }
    
    # CREDIT INFORMATION
    CREDIT_INFO = {
        "business_credit_score": int,
        "credit_bureau_reports": List[dict],
        "existing_credit_lines": List[dict],  # lender, limit, balance, terms
        "existing_loans": List[dict],         # lender, amount, balance, terms, payment
        "loan_payment_history": List[dict],   # payment performance records
        "bankruptcy_history": List[dict],     # if any
        "legal_judgments": List[dict],        # if any
        "tax_liens": List[dict],              # if any
        "previous_defaults": List[dict]       # if any
    }
    
    # MANAGEMENT INFORMATION
    MANAGEMENT_INFO = {
        "key_executives": List[dict],    # name, title, ownership%, experience, education
        "ownership_structure": List[dict], # owner name, percentage, guarantor status
        "board_of_directors": List[dict],  # if applicable
        "management_experience": dict,     # years in industry, track record
        "succession_plan": str,           # management succession planning
        "key_person_insurance": List[dict] # insurance on key personnel
    }
    
    # PERSONAL GUARANTOR INFORMATION (for owners with >20% ownership)
    GUARANTOR_INFO = {
        "personal_credit_scores": List[int],
        "personal_financial_statements": List[dict],
        "personal_tax_returns": List[dict],  # Last 2 years
        "personal_assets": List[dict],
        "personal_liabilities": List[dict],
        "personal_income": List[dict],
        "guarantor_agreements": List[dict]
    }
    
    # COLLATERAL INFORMATION
    COLLATERAL_INFO = {
        "offered_collateral": List[dict],    # type, description, value, ownership
        "real_estate_properties": List[dict], # if offered as collateral
        "equipment_list": List[dict],        # if offered as collateral  
        "inventory_details": dict,           # if offered as collateral
        "accounts_receivable_aging": dict,   # if offered as collateral
        "securities_portfolio": List[dict],  # if offered as collateral
        "deposit_accounts": List[dict],      # if pledged as collateral
        "insurance_coverage": List[dict],    # property, liability, key person
        "appraisals": List[dict]            # professional appraisals
    }
    
    # LOAN REQUEST DETAILS
    LOAN_REQUEST = {
        "requested_credit_limit": float,
        "intended_use_of_funds": str,
        "repayment_source": str,
        "repayment_schedule": dict,
        "requested_terms": dict,        # interest rate preferences, maturity, etc.
        "seasonal_variations": dict,    # if business has seasonal patterns
        "projected_usage_pattern": dict, # how credit line will be used
        "backup_repayment_source": str  # alternative repayment method
    }
    
    # SUPPORTING DOCUMENTATION
    REQUIRED_DOCUMENTS = {
        "financial_statements": List[dict],   # Last 3 years, audited if required
        "tax_returns": List[dict],           # Business returns, last 3 years
        "interim_financial_statements": dict, # Most recent quarterly
        "cash_flow_projections": dict,       # 12-month forward looking
        "business_plan": dict,               # Current business plan
        "articles_of_incorporation": dict,
        "operating_agreement": dict,         # LLC operating agreement
        "corporate_bylaws": dict,
        "board_resolutions": List[dict],     # authorizing credit application
        "insurance_certificates": List[dict],
        "legal_opinions": List[dict],        # if required
        "environmental_assessments": List[dict], # if applicable
        "regulatory_compliance_certificates": List[dict]
    }
    
    # BANK RELATIONSHIP INFORMATION
    BANK_RELATIONSHIP = {
        "existing_accounts": List[dict],     # account types, balances, history
        "account_activity": dict,           # transaction volumes, patterns
        "previous_credit_applications": List[dict],
        "relationship_length": int,         # years as customer
        "other_bank_relationships": List[dict],
        "primary_banking_relationship": str, # this bank or another
        "deposit_balances": dict,           # average balances maintained
        "fee_income_generated": dict        # non-interest income to bank
    }

# Create the default configuration instance
BANK_POLICIES = BankPoliciesConfig()

# Validation rules for application completeness
VALIDATION_RULES = {
    "required_fields_completion": 0.95,  # 95% of required fields must be completed
    "financial_data_consistency": True,   # Financial data must be internally consistent
    "document_authenticity_check": True,  # All documents must pass authenticity verification
    "credit_bureau_verification": True,   # Credit information must be verified
    "collateral_verification": True,      # Collateral must be independently verified
    "personal_guaranty_execution": True,  # Personal guarantees must be properly executed
    "regulatory_compliance_check": True,  # Must pass all regulatory compliance checks
    "anti_money_laundering_check": True,  # Must pass AML/BSA screening
    "sanctions_screening": True           # Must pass OFAC and sanctions screening
}
