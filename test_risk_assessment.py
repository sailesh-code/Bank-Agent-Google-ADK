#!/usr/bin/env python3
"""
Test script for the bank risk assessment tool
"""

from sum_agent.tools import perform_initial_risk_assessment
import json

def test_passing_application():
    """Test a corporate application that should pass all checks"""
    
    print("=== Testing PASSING Application ===")
    
    result = perform_initial_risk_assessment(
        intent_id="TEST-001",
        sender_name="TechCorp Solutions Inc",
        amount_value=2500000.0,  # $2.5M
        jurisdiction="US",
        industry_code="541",  # Professional Services - Low Risk
        financials_annual_revenue=5000000.0,  # $5M revenue
        financials_net_income=750000.0,       # $750K profit
        financials_assets_total=8000000.0,    # $8M assets
        financials_liabilities_total=4000000.0 # $4M liabilities (50% ratio)
    )
    
    print(f"Overall Status: {result['overall_status']}")
    print(f"Assessment Summary: {result['assessment_summary']}")
    print(f"Next Steps: {result['next_steps']}")
    print("\nDetailed Results:")
    for check in result['detailed_results']:
        print(f"  ✓ {check['check']}: {check['status']} - {check['reason']}")
    print()


def test_failing_application():
    """Test a corporate application that should fail multiple checks"""
    
    print("=== Testing FAILING Application ===")
    
    result = perform_initial_risk_assessment(
        intent_id="TEST-002",
        sender_name="High Risk Ventures LLC",
        amount_value=50000.0,  # Below minimum
        jurisdiction="CN",  # High-risk jurisdiction
        industry_code="522",  # Cryptocurrency - Very High Risk
        financials_annual_revenue=500000.0,   # Below $1M minimum
        financials_net_income=-100000.0,     # Losing money
        financials_assets_total=200000.0,    # $200K assets
        financials_liabilities_total=180000.0 # 90% debt ratio
    )
    
    print(f"Overall Status: {result['overall_status']}")
    print(f"Assessment Summary: {result['assessment_summary']}")
    print(f"Next Steps: {result['next_steps']}")
    print("\nDetailed Results:")
    for check in result['detailed_results']:
        status_icon = "✗" if check['status'] == "FAIL" else "✓"
        print(f"  {status_icon} {check['check']}: {check['status']} - {check['reason']}")
    print()


def test_marginal_application():
    """Test a borderline application"""
    
    print("=== Testing MARGINAL Application ===")
    
    result = perform_initial_risk_assessment(
        intent_id="TEST-003",
        sender_name="Manufacturing Co Ltd",
        amount_value=1200000.0,  # Just above minimum
        jurisdiction="UK",  # Acceptable jurisdiction
        industry_code="336",  # Manufacturing - Medium Risk
        financials_annual_revenue=1100000.0,  # Just above $1M minimum
        financials_net_income=50000.0,        # Low but positive profit
        financials_assets_total=2000000.0,    # $2M assets  
        financials_liabilities_total=1500000.0 # 75% debt ratio (borderline)
    )
    
    print(f"Overall Status: {result['overall_status']}")
    print(f"Assessment Summary: {result['assessment_summary']}")
    print(f"Next Steps: {result['next_steps']}")
    print("\nDetailed Results:")
    for check in result['detailed_results']:
        status_icon = "✗" if check['status'] == "FAIL" else "✓"
        print(f"  {status_icon} {check['check']}: {check['status']} - {check['reason']}")
    print()


if __name__ == "__main__":
    print("Bank Risk Assessment Tool - Test Suite")
    print("=" * 50)
    
    try:
        test_passing_application()
        test_failing_application() 
        test_marginal_application()
        
        print("All tests completed successfully!")
        
    except Exception as e:
        print(f"Test failed with error: {e}")
        import traceback
        traceback.print_exc()
