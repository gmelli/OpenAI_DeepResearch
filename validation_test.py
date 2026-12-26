#!/usr/bin/env python3
"""
Quick check that the modules load; no key or model is checked
"""

import os
from openai_research_interface import ResearchInterface, ResearchMethod
from openai_agents_research import DeepResearchSystem
from openai_deep_research_api import OpenAIDeepResearchAPI

def test_imports_and_initialization():
    """Test that all components can be imported and initialized"""
    
    print("🧪 VALIDATION TEST: Component Initialization")
    print("="*50)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ OPENAI_API_KEY not set")
        return False
    
    try:
        # Test 1: Multi-Agent System
        print("1. Testing Multi-Agent System initialization...")
        multi_system = DeepResearchSystem()
        print("   ✅ Multi-Agent System initialized successfully")
        
        # Test 2: Deep Research API
        print("2. Testing Deep Research API initialization...")
        deep_api = OpenAIDeepResearchAPI(model="o4-mini-deep-research-2025-06-26")
        print("   ✅ Deep Research API initialized successfully")
        
        # Test 3: Unified Interface
        print("3. Testing Unified Interface initialization...")
        interface = ResearchInterface()
        print("   ✅ Unified Interface initialized successfully")
        
        # Test 4: Method Selection Logic
        print("4. Testing auto-selection logic...")
        from openai_research_interface import ResearchMethod
        test_interface = ResearchInterface(method=ResearchMethod.AUTO)
        
        # Test query classification
        simple_query = "What is LangChain?"
        complex_query = "Comprehensive analysis of LLM orchestration frameworks"
        
        simple_method = test_interface._auto_select_method(simple_query)
        complex_method = test_interface._auto_select_method(complex_query)
        
        print(f"   Simple query → {simple_method.value}")
        print(f"   Complex query → {complex_method.value}")
        print("   ✅ Auto-selection ran")
        
        print()
        print("All modules load and their objects can be created.")
        print("No key and no model was checked: nothing was sent to OpenAI.")
        print("OpenAI shut down the deep-research models this code calls on July 23, 2026.")
        print("The agents path, billed by OpenAI, until January 14, 2027:")
        print("   python openai_research_interface.py -m openai-agents -q 'your question'")
        
        return True
        
    except Exception as e:
        print(f"❌ Validation failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_imports_and_initialization()