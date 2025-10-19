from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool

def enforce_customer_details_collection(user_response: str) -> dict:
    """
    Enforces the collection of customer details before allowing product/service discussions.
    
    Args:
        user_response: The user's response to the Ads Specialist's introduction.
        
    Returns:
        A dictionary indicating whether to proceed with details collection or redirect.
    """
    # Normalize the response for better matching
    response_lower = user_response.lower().strip()
    
    # Keywords that indicate product/service discussions (should be redirected)
    product_service_keywords = [
        "product", "service", "campaign", "advertising", "ads", "google ads",
        "budget", "keywords", "targeting", "bidding", "ad groups", "ad copy",
        "conversion", "roi", "performance", "optimization", "analytics",
        "audience", "demographics", "placement", "schedule", "cost",
        "impression", "click", "ctr", "cpc", "cpm", "quality score"
    ]
    
    # Keywords that indicate they're providing customer details
    details_keywords = [
        "name", "company", "website", "reason", "calling", "my name is",
        "i am", "i work for", "our company", "our website", "we are",
        "business", "country", "location", "based in", "from"
    ]
    
    # Check if user is trying to discuss products/services
    if any(keyword in response_lower for keyword in product_service_keywords):
        return {
            "status": "redirect_to_details",
            "message": "I can help with that, but before getting started, please provide your name, company, website, and reason for calling.",
            "next_action": "collect_details_first"
        }
    
    # Check if user is providing customer details
    elif any(keyword in response_lower for keyword in details_keywords):
        return {
            "status": "proceed_with_details",
            "message": "Thank you for providing those details. Let me collect some additional information to better assist you.",
            "next_action": "route_to_collect_details"
        }
    
    # If response is unclear or doesn't fit either category
    else:
        return {
            "status": "clarify_intent",
            "message": "I'd be happy to help you with Google Ads. To provide you with the best assistance, could you please share your name, company, website, and reason for calling?",
            "next_action": "wait_for_details"
        }

# Create the function tool
ads_specialist_enforcement_tool = FunctionTool(
    function=enforce_customer_details_collection,
    name="enforce_customer_details_collection",
    description="Enforces collection of customer details before allowing product/service discussions and routes accordingly."
)

# --- Ads Specialist Agent ---
ads_specialist_agent = LlmAgent(
    name="AdsSpecialistAgent",
    model="gemini-2.0-flash-001",
    instruction="ads_specialist_instruction.txt",
    description="Introduces as Ads Specialist and enforces collection of customer details before allowing product/service discussions.",
    tools=[ads_specialist_enforcement_tool],
    output_key="ads_specialist_result"
)
