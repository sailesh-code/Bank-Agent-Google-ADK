#!/usr/bin/env python3
"""
Comprehensive test script for the complete bank loan processing workflow
Tests both PASS (loan offer generation) and FAIL (rejection analysis) scenarios
"""

from sum_agent.tools import (
    perform_initial_risk_assessment, 
    calculate_interest_rate_and_offer,
    calculate_final_approved_amount,
    calculate_approved_repayment_duration,
    generate_loan_offer_json
)
import json

def test_complete_pass_workflow():
    """Test complete workflow for an application that should PASS and get a loan offer"""
    
    print("=" * 80)
    print("TESTING COMPLETE PASS WORKFLOW")
    print("=" * 80)
    
    # Step 1: Initial Risk Assessment
    print("\n🔍 STEP 1: Initial Risk Assessment")
    print("-" * 40)
    
    risk_result = perform_initial_risk_assessment(
        intent_id="WORKFLOW-001",
        sender_name="GreenTech Manufacturing Inc",
        amount_value=3000000.0,  # $3M
        jurisdiction="US", 
        industry_code="336",  # Manufacturing
        financials_annual_revenue=12000000.0,  # $12M revenue
        financials_net_income=1440000.0,       # $1.44M profit (12% margin)
        financials_assets_total=20000000.0,    # $20M assets
        financials_liabilities_total=8000000.0  # $8M liabilities (40% ratio)
    )
    
    print(f"Risk Assessment Status: {risk_result['overall_status']}")
    print(f"Summary: {risk_result['assessment_summary']}")
    
    # Step 2A: If PASS, generate loan offer
    if risk_result['overall_status'] == 'PASS':
        print(f"\n✅ PASSED! Proceeding to loan offer generation...")
        
        print("\n💰 STEP 2: Interest Rate Calculation & Loan Offer")
        print("-" * 50)
        
        loan_offer = calculate_interest_rate_and_offer(
            intent_id="WORKFLOW-001",
            sender_name="GreenTech Manufacturing Inc",
            amount_value=3000000.0,
            repayment_duration=36,  # 3 years
            industry_code="336",
            financials_annual_revenue=12000000.0,
            financials_net_income=1440000.0,
            financials_assets_total=20000000.0,
            financials_liabilities_total=8000000.0,
            esg_certifications="ISO14001,B-CORP",  # Good ESG credentials
            collateral_description="Manufacturing equipment and real estate valued at $5M",
            carbon_emissions=1800.0,  # 1,800 tons CO2e (good performance)
            esg_reporting_url="https://greentech.com/sustainability"
        )
        
        print(f"Loan Status: {loan_offer['status']}")
        print(f"Interest Rate: {loan_offer['rate_calculation']['final_rate']}%")
        print(f"Risk Category: {loan_offer['risk_analysis']['risk_category']}")
        print(f"Monthly Payment: ${loan_offer['loan_offer']['monthly_payment']:,.2f}")
        print(f"Total Interest: ${loan_offer['loan_offer']['total_interest']:,.2f}")
        
        print(f"\n📊 Rate Breakdown:")
        print(f"  Base Rate: {loan_offer['rate_calculation']['base_rate']}%")
        print(f"  Risk Premium: +{loan_offer['rate_calculation']['risk_premium']}%")
        print(f"  ESG Discount: -{loan_offer['rate_calculation']['esg_discount']}%")
        print(f"  Final Rate: {loan_offer['rate_calculation']['final_rate']}%")
        
        print(f"\n🎯 Risk Analysis:")
        print(f"  Weighted Score: {loan_offer['risk_analysis']['weighted_risk_score']}/5.0")
        print(f"  Profitability: {loan_offer['risk_analysis']['financial_metrics']['profitability_margin']}")
        print(f"  Leverage: {loan_offer['risk_analysis']['financial_metrics']['leverage_ratio']}")
        print(f"  Scale: {loan_offer['risk_analysis']['financial_metrics']['company_scale']}")
        
        print(f"\n🌍 ESG Analysis:")
        esg = loan_offer['esg_analysis']
        print(f"  ESG Score: {esg['final_esg_score']}/100")
        print(f"  ESG Category: {esg['esg_category']}")
        print(f"  Carbon Performance: {esg['carbon_performance']['performance_category']}")
        print(f"  Emissions Intensity: {esg['carbon_performance']['emissions_intensity']} tons/$M")
        print(f"  Certifications: {len(esg['qualitative_performance']['certifications'])} recognized")
        
        print(f"\n💰 STEP 3: Final Approved Amount Calculation")
        print("-" * 45)
        
        # Calculate final approved amount using the scores from the loan offer
        final_amount_result = calculate_final_approved_amount(
            intent_id="WORKFLOW-001",
            sender_name="GreenTech Manufacturing Inc",
            requested_amount=3000000.0,
            annual_revenue=12000000.0,
            weighted_risk_score=loan_offer['risk_analysis']['weighted_risk_score'],
            final_esg_score=loan_offer['esg_analysis']['final_esg_score']
        )
        
        print(f"Approval Status: {final_amount_result['approval_decision']['approval_status']}")
        print(f"Requested Amount: ${final_amount_result['approval_decision']['requested_amount']:,.2f}")
        print(f"Final Approved Amount: ${final_amount_result['approval_decision']['final_approved_amount']:,.2f}")
        print(f"Adjusted Lending Ratio: {final_amount_result['calculation_details']['adjusted_lending_ratio']:.1%}")
        print(f"Utilization Rate: {final_amount_result['lending_capacity']['utilization_rate']}")
        
        print(f"\n⏰ STEP 4: Repayment Duration Calculation")
        print("-" * 45)
        
        # Calculate approved repayment duration
        duration_result = calculate_approved_repayment_duration(
            intent_id="WORKFLOW-001",
            sender_name="GreenTech Manufacturing Inc",
            preferred_repayment_duration=36,  # 3 years preferred
            purpose="Working capital and expansion",
            weighted_risk_score=loan_offer['risk_analysis']['weighted_risk_score'],
            final_approved_amount=final_amount_result['approval_decision']['final_approved_amount']
        )
        
        print(f"Duration Status: {duration_result['duration_decision']['approval_status']}")
        print(f"Preferred Duration: {duration_result['duration_decision']['preferred_duration_months']} months")
        print(f"Final Approved Duration: {duration_result['duration_decision']['final_approved_duration_months']} months")
        print(f"Purpose: {duration_result['calculation_details']['normalized_purpose']}")
        print(f"Risk Adjustment: {duration_result['calculation_details']['risk_adjustment_factor']:.0%}")
        print(f"Estimated Monthly Payment: ${duration_result['payment_details']['estimated_monthly_payment']:,.2f}")
        
        print(f"\n📄 STEP 5: Generate Final Loan Offer JSON")
        print("-" * 45)
        
        # Generate comprehensive loan offer JSON
        loan_offer_json = generate_loan_offer_json(
            intent_id="WORKFLOW-001",
            sender_name="GreenTech Manufacturing Inc",
            interest_rate_result=loan_offer,
            approved_amount_result=final_amount_result,
            duration_result=duration_result
        )
        
        print(f"Offer Status: {loan_offer_json['summary']['offer_status']}")
        print(f"Offer ID: {loan_offer_json['loan_offer']['offer_id']}")
        print(f"Protocol Version: {loan_offer_json['loan_offer']['protocol_version']}")
        print(f"Modifications: {loan_offer_json['summary']['modifications_count']}")
        
        print(f"\n📋 Final Loan Offer Summary:")
        print(f"  Amount: ${loan_offer_json['summary']['approved_amount']:,.2f}")
        print(f"  Interest Rate: {loan_offer_json['summary']['interest_rate']}%")
        print(f"  Duration: {loan_offer_json['summary']['duration_months']} months")
        print(f"  Monthly Payment: ${loan_offer_json['summary']['monthly_payment']:,.2f}")
        
        if loan_offer_json['loan_offer'].get('offer_modifications'):
            print(f"\n⚠️  Offer Modifications:")
            for mod in loan_offer_json['loan_offer']['offer_modifications']:
                print(f"    {mod['type']}: {mod['original_value']} → {mod['approved_value']}")
                print(f"    Reason: {mod['reason']}")
        
        print(f"\n💾 Complete JSON Offer Available (truncated for display)")
        print(f"    Full JSON contains {len(loan_offer_json['loan_offer'])} main sections")
        print(f"    Including: terms, risk_assessment, lending_details, compliance, etc.")


def test_complete_fail_workflow():
    """Test complete workflow for an application that should FAIL and get rejection analysis"""
    
    print("\n" + "=" * 80)
    print("TESTING COMPLETE FAIL WORKFLOW")
    print("=" * 80)
    
    # Step 1: Initial Risk Assessment
    print("\n🔍 STEP 1: Initial Risk Assessment")
    print("-" * 40)
    
    risk_result = perform_initial_risk_assessment(
        intent_id="WORKFLOW-002",
        sender_name="Risky Ventures LLC", 
        amount_value=75000.0,  # Below minimum
        jurisdiction="CN",  # Risky jurisdiction
        industry_code="713",  # Gambling - high risk
        financials_annual_revenue=800000.0,   # Below $1M minimum
        financials_net_income=-50000.0,      # Losing money
        financials_assets_total=300000.0,    # $300K assets
        financials_liabilities_total=270000.0  # 90% debt ratio
    )
    
    print(f"Risk Assessment Status: {risk_result['overall_status']}")
    print(f"Summary: {risk_result['assessment_summary']}")
    
    # Step 2B: If FAIL, let LLM analyze rejection reasons from risk assessment results
    if risk_result['overall_status'] == 'FAIL':
        print(f"\n❌ FAILED! Risk assessment results available for LLM analysis...")
        
        print("\n📋 STEP 2: Risk Assessment Results (for LLM Analysis)")
        print("-" * 55)
        
        failed_checks = [result for result in risk_result['detailed_results'] if result["status"] == "FAIL"]
        passed_checks = [result for result in risk_result['detailed_results'] if result["status"] == "PASS"]
        
        print(f"Application Status: {risk_result['overall_status']}")
        print(f"Summary: {risk_result['assessment_summary']}")
        print(f"Failed Checks: {len(failed_checks)}")
        print(f"Passed Checks: {len(passed_checks)}")
        
        print(f"\n🚫 Failed Criteria:")
        for i, check in enumerate(failed_checks, 1):
            print(f"  {i}. {check['check']}: {check['reason']}")
        
        print(f"\n✅ Passed Criteria:")
        for i, check in enumerate(passed_checks, 1):
            print(f"  {i}. {check['check']}: {check['reason']}")
        
        print(f"\n💭 Note: LLM will analyze these results and provide:")
        print("  - Detailed rejection explanation")
        print("  - Categorized concerns")
        print("  - Specific improvement recommendations")
        print("  - Next steps and reapplication guidance")


def test_interest_rate_calculation_examples():
    """Test different scenarios for interest rate calculations"""
    
    print("\n" + "=" * 80)
    print("TESTING INTEREST RATE CALCULATION EXAMPLES")
    print("=" * 80)
    
    scenarios = [
        {
            "name": "Excellent Company (ESG Leader)",
            "data": {
                "intent_id": "RATE-001",
                "sender_name": "Tech Giant Corp",
                "amount_value": 5000000.0,
                "repayment_duration": 24,
                "industry_code": "541",  # Software - low carbon benchmark
                "financials_annual_revenue": 100000000.0,  # $100M
                "financials_net_income": 25000000.0,      # 25% margin
                "financials_assets_total": 150000000.0,   # $150M assets
                "financials_liabilities_total": 15000000.0,  # 10% leverage
                "esg_certifications": "B-CORP,CARBON NEUTRAL,ISO14001,SBTI",
                "collateral_description": "Prime real estate portfolio",
                "carbon_emissions": 200.0,  # Very low emissions (2 tons/$M)
                "esg_reporting_url": "https://techgiant.com/sustainability"
            }
        },
        {
            "name": "Average Company (ESG Average)",
            "data": {
                "intent_id": "RATE-002", 
                "sender_name": "Mid-Market Services LLC",
                "amount_value": 1500000.0,
                "repayment_duration": 30,
                "industry_code": "541",  # Software
                "financials_annual_revenue": 8000000.0,   # $8M
                "financials_net_income": 560000.0,       # 7% margin
                "financials_assets_total": 12000000.0,   # $12M assets
                "financials_liabilities_total": 6000000.0,  # 50% leverage
                "esg_certifications": "ISO14001",
                "collateral_description": "Equipment and receivables",
                "carbon_emissions": 100.0,  # Average emissions (12.5 tons/$M)
                "esg_reporting_url": "https://midmarket.com/esg"
            }
        },
        {
            "name": "Sub-par Company (ESG Laggard)",
            "data": {
                "intent_id": "RATE-003",
                "sender_name": "Struggling Manufacturing Co",
                "amount_value": 500000.0,
                "repayment_duration": 18,
                "industry_code": "336",  # Manufacturing
                "financials_annual_revenue": 2000000.0,   # $2M
                "financials_net_income": 40000.0,        # 2% margin
                "financials_assets_total": 3000000.0,    # $3M assets
                "financials_liabilities_total": 2400000.0,  # 80% leverage
                "esg_certifications": "None",
                "collateral_description": "Aging equipment",
                "carbon_emissions": 500.0,  # High emissions (250 tons/$M - at benchmark)
                "esg_reporting_url": ""
            }
        }
    ]
    
    for scenario in scenarios:
        print(f"\n📈 {scenario['name']}")
        print("-" * (len(scenario['name']) + 4))
        
        offer = calculate_interest_rate_and_offer(**scenario['data'])
        
        if offer.get('status') == 'APPROVED':
            print(f"  Final Interest Rate: {offer['rate_calculation']['final_rate']}%")
            print(f"  Risk Category: {offer['risk_analysis']['risk_category']}")
            print(f"  Monthly Payment: ${offer['loan_offer']['monthly_payment']:,.2f}")
            print(f"  Risk Score: {offer['risk_analysis']['weighted_risk_score']}/5.0")
            print(f"  ESG Score: {offer['esg_analysis']['final_esg_score']}/100 ({offer['esg_analysis']['esg_category']})")
            print(f"  ESG Discount: {offer['rate_calculation']['esg_discount']}%")
            print(f"  Carbon Performance: {offer['esg_analysis']['carbon_performance']['performance_category']}")
            
            # Test final approved amount for this scenario
            requested_amount = scenario['data']['amount_value']
            annual_revenue = scenario['data']['financials_annual_revenue']
            
            final_amount_result = calculate_final_approved_amount(
                intent_id=scenario['data']['intent_id'],
                sender_name=scenario['data']['sender_name'],
                requested_amount=requested_amount,
                annual_revenue=annual_revenue,
                weighted_risk_score=offer['risk_analysis']['weighted_risk_score'],
                final_esg_score=offer['esg_analysis']['final_esg_score']
            )
            
            print(f"  Approved Amount: ${final_amount_result['approval_decision']['final_approved_amount']:,.2f} ({final_amount_result['approval_decision']['approval_status']})")
            print(f"  Lending Ratio: {final_amount_result['calculation_details']['adjusted_lending_ratio']:.1%}")
            
            # Test repayment duration for different purposes
            test_purposes = {
                "Excellent Company (ESG Leader)": "equipment purchase",
                "Average Company (ESG Average)": "working capital", 
                "Sub-par Company (ESG Laggard)": "equipment purchase"
            }
            
            purpose = test_purposes.get(scenario['name'], "general business purposes")
            preferred_duration = 48 if "equipment" in purpose else 24
            
            duration_result = calculate_approved_repayment_duration(
                intent_id=scenario['data']['intent_id'],
                sender_name=scenario['data']['sender_name'],
                preferred_repayment_duration=preferred_duration,
                purpose=purpose,
                weighted_risk_score=offer['risk_analysis']['weighted_risk_score'],
                final_approved_amount=final_amount_result['approval_decision']['final_approved_amount']
            )
            
            print(f"  Duration: {duration_result['duration_decision']['final_approved_duration_months']} months ({duration_result['duration_decision']['approval_status']})")
            print(f"  Purpose: {purpose} | Risk Adj: {duration_result['calculation_details']['risk_adjustment_factor']:.0%}")
            
            # Generate final loan offer JSON for this scenario
            loan_offer_json = generate_loan_offer_json(
                intent_id=scenario['data']['intent_id'],
                sender_name=scenario['data']['sender_name'],
                interest_rate_result=offer,
                approved_amount_result=final_amount_result,
                duration_result=duration_result
            )
            
            print(f"  Final Offer: {loan_offer_json['summary']['offer_status']} | Modifications: {loan_offer_json['summary']['modifications_count']}")
        else:
            print(f"  Status: {offer.get('status', 'ERROR')}")
            print(f"  Error: {offer.get('error', 'Unknown error')}")


if __name__ == "__main__":
    print("Bank Loan Processing - Complete Workflow Test Suite")
    print("=" * 80)
    
    try:
        # Test complete workflows
        test_complete_pass_workflow()
        test_complete_fail_workflow()
        
        # Test interest rate calculation examples
        test_interest_rate_calculation_examples()
        
        print("\n" + "=" * 80)
        print("✅ ALL WORKFLOW TESTS COMPLETED SUCCESSFULLY!")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
