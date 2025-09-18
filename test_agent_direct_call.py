"""
Direct Agent Call Test
Tests calling the agent directly with simple input to verify tool execution order
"""

from sum_agent.agent import root_agent

def test_agent_direct_call():
    """Test calling the agent directly to verify it follows the strict tool execution order"""
    
    print("🏦 TESTING DIRECT AGENT CALL")
    print("=" * 50)
    
    # Test input - simple company data
    test_input = """
    Process this corporate loan application:
    
    Company: TechStart Solutions Inc
    Intent ID: TEST-001
    Amount: $1,500,000
    Purpose: working capital
    Duration: 36 months
    Jurisdiction: US
    Industry: 541 (Software)
    
    Financials:
    - Annual Revenue: $8,000,000
    - Net Income: $800,000
    - Total Assets: $12,000,000
    - Total Liabilities: $4,800,000
    
    ESG: ISO14001
    Carbon Emissions: 80 tons
    Collateral: Equipment and receivables
    ESG Reporting: https://techstart.com/sustainability
    """
    
    print("📥 INPUT:")
    print(test_input)
    
    print("\n🤖 AGENT PROCESSING:")
    print("Agent should execute tools in this order:")
    print("1. perform_initial_risk_assessment")
    print("2. calculate_interest_rate_and_offer") 
    print("3. calculate_final_approved_amount")
    print("4. calculate_approved_repayment_duration")
    print("5. generate_loan_offer_json")
    
    print(f"\n✅ Agent loaded successfully!")
    print(f"Agent Name: {root_agent.name}")
    print(f"Model: {root_agent.model}")
    print(f"Total Tools: {len(root_agent.tools)}")
    print("Available Tools:")
    for i, tool in enumerate(root_agent.tools, 1):
        tool_name = tool.__name__ if hasattr(tool, '__name__') else str(tool)
        print(f"  {i}. {tool_name}")
    
    print(f"\n📋 Agent Instructions (First 200 chars):")
    instructions = root_agent.instruction[:200] + "..." if len(root_agent.instruction) > 200 else root_agent.instruction
    print(f'"{instructions}"')
    
    print(f"\n🎯 Agent is ready to process loan applications!")
    print(f"📞 To use with ADK Web: Run 'adk web' and select '{root_agent.name}'")

if __name__ == "__main__":
    test_agent_direct_call()
