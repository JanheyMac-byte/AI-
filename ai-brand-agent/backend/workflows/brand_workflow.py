from agents.gpt_agent import generate_brand_strategy
from agents.gemini_agent import analyze_visual_trends
from agents.claude_agent import generate_design_system
from services.mj_prompt_builder import build_midjourney_prompt

def run_brand_workflow(data):

    brand = data.get("brand", "Nova")
    industry = data.get("industry", "Skincare")
    audience = data.get("audience", "18-30 women")
    style = data.get("style", "Luxury Minimalism")

    strategy = generate_brand_strategy(
        brand,
        industry,
        audience,
        style
    )

    trends = analyze_visual_trends(industry)

    design_system = generate_design_system(
        strategy + trends
    )

    mj_prompt = build_midjourney_prompt(
        brand,
        style,
        "minimal futuristic premium"
    )

    return {
        "strategy": strategy,
        "visual_trends": trends,
        "design_system": design_system,
        "midjourney_prompt": mj_prompt
    }