#!/usr/bin/env python3
"""Digital Marketing Agentic AI

A lightweight, dependency-free program that demonstrates an agentic workflow
for planning and drafting digital marketing campaigns.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
import argparse
import json
from typing import Dict, List


@dataclass
class CampaignInput:
    business_name: str
    product: str
    objective: str
    target_audience: str
    budget_usd: float
    campaign_days: int = 30
    tone: str = "professional"


@dataclass
class CampaignPlan:
    summary: str = ""
    channels: List[Dict[str, str]] = field(default_factory=list)
    content_pillars: List[str] = field(default_factory=list)
    weekly_calendar: List[Dict[str, str]] = field(default_factory=list)
    ad_copy: List[str] = field(default_factory=list)
    kpis: List[str] = field(default_factory=list)
    experiments: List[str] = field(default_factory=list)


class MarketResearchAgent:
    """Creates a simple strategic summary and channel recommendations."""

    def run(self, campaign: CampaignInput) -> Dict[str, object]:
        budget_tier = (
            "high" if campaign.budget_usd >= 10000 else "medium" if campaign.budget_usd >= 3000 else "lean"
        )

        channel_map = {
            "lean": [
                {"name": "Organic Social", "reason": "Low cost awareness and audience engagement."},
                {"name": "Email", "reason": "Best ROI for retention and repeat offers."},
                {"name": "SEO Content", "reason": "Compounding long-term inbound traffic."},
            ],
            "medium": [
                {"name": "Meta Ads", "reason": "Fast audience targeting and lead capture."},
                {"name": "Email", "reason": "Nurtures leads and drives conversion."},
                {"name": "SEO + Blog", "reason": "Builds authority and organic demand."},
            ],
            "high": [
                {"name": "Google Search Ads", "reason": "Captures high-intent buyers."},
                {"name": "Meta + TikTok Ads", "reason": "Expands reach with creative testing."},
                {"name": "Email + CRM", "reason": "Lifecycle automation for ROAS growth."},
            ],
        }

        summary = (
            f"{campaign.business_name} can position {campaign.product} around '{campaign.objective}'. "
            f"Primary audience: {campaign.target_audience}. Budget tier is {budget_tier}, "
            "so the strategy balances quick wins with compounding channels."
        )

        return {"summary": summary, "budget_tier": budget_tier, "channels": channel_map[budget_tier]}


class ContentStrategistAgent:
    """Generates content pillars and ad copy drafts."""

    def run(self, campaign: CampaignInput, research: Dict[str, object]) -> Dict[str, object]:
        pillars = [
            f"Problem/Solution stories for {campaign.target_audience}",
            f"Proof & trust signals for {campaign.product}",
            "Offer-driven content with clear call-to-action",
            "Educational short-form tips",
        ]

        ad_copy = [
            (
                f"Stop scrolling, {campaign.target_audience}! Discover how {campaign.product} helps you "
                f"{campaign.objective.lower()} — start today."
            ),
            (
                f"{campaign.business_name}: smart results without guesswork. Try {campaign.product} now "
                "and see the difference in 7 days."
            ),
            (
                f"Ready to {campaign.objective.lower()}? Join others already using {campaign.product}. "
                "Limited-time offer this week."
            ),
        ]

        if campaign.tone.lower() == "friendly":
            ad_copy = [copy.replace("Discover", "Check out").replace("Ready to", "Want to") for copy in ad_copy]

        return {"content_pillars": pillars, "ad_copy": ad_copy, "channels": research["channels"]}


class CampaignOpsAgent:
    """Builds execution calendar, KPI targets, and experiments."""

    def run(self, campaign: CampaignInput, strategy: Dict[str, object]) -> Dict[str, object]:
        start = date.today()
        weeks = max(1, campaign.campaign_days // 7)

        weekly_calendar: List[Dict[str, str]] = []
        for week in range(weeks):
            week_start = start + timedelta(days=7 * week)
            weekly_calendar.append(
                {
                    "week": f"Week {week + 1}",
                    "date": week_start.isoformat(),
                    "focus": (
                        "Launch + baseline data"
                        if week == 0
                        else "Optimization + creative refresh"
                        if week % 2 == 0
                        else "Scale top-performing segments"
                    ),
                }
            )

        kpis = [
            "CTR target: > 1.8%",
            "Landing page conversion rate target: > 3.0%",
            "Cost per lead within budget guardrail",
            "Email click rate: > 2.5%",
        ]

        experiments = [
            "A/B test headline benefit vs urgency framing",
            "Test short video vs static creative",
            "Compare broad vs lookalike audience segment",
            "Test offer: free trial vs discount",
        ]

        return {"weekly_calendar": weekly_calendar, "kpis": kpis, "experiments": experiments}


class ReflectionAgent:
    """Performs quality checks and patches weak areas."""

    def run(self, plan: CampaignPlan, campaign: CampaignInput) -> CampaignPlan:
        if len(plan.ad_copy) < 3:
            plan.ad_copy.append(
                f"{campaign.business_name} helps {campaign.target_audience} {campaign.objective.lower()} with {campaign.product}."
            )

        if not any("conversion" in metric.lower() for metric in plan.kpis):
            plan.kpis.append("Conversion rate target included for funnel health")

        if campaign.budget_usd < 1000 and len(plan.channels) > 2:
            plan.channels = plan.channels[:2]

        return plan


class DigitalMarketingAgenticAI:
    """Orchestrates multiple specialized agents in a simple agentic loop."""

    def __init__(self) -> None:
        self.research_agent = MarketResearchAgent()
        self.content_agent = ContentStrategistAgent()
        self.ops_agent = CampaignOpsAgent()
        self.reflection_agent = ReflectionAgent()

    def build_campaign(self, campaign: CampaignInput) -> CampaignPlan:
        research = self.research_agent.run(campaign)
        content = self.content_agent.run(campaign, research)
        ops = self.ops_agent.run(campaign, content)

        plan = CampaignPlan(
            summary=research["summary"],
            channels=research["channels"],
            content_pillars=content["content_pillars"],
            weekly_calendar=ops["weekly_calendar"],
            ad_copy=content["ad_copy"],
            kpis=ops["kpis"],
            experiments=ops["experiments"],
        )

        return self.reflection_agent.run(plan, campaign)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a digital marketing campaign plan.")
    parser.add_argument("--business", required=True, help="Business name")
    parser.add_argument("--product", required=True, help="Product or service")
    parser.add_argument("--objective", required=True, help="Campaign objective")
    parser.add_argument("--audience", required=True, help="Target audience")
    parser.add_argument("--budget", required=True, type=float, help="Budget in USD")
    parser.add_argument("--days", type=int, default=30, help="Campaign length in days")
    parser.add_argument("--tone", default="professional", help="Copy tone (professional/friendly)")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    campaign = CampaignInput(
        business_name=args.business,
        product=args.product,
        objective=args.objective,
        target_audience=args.audience,
        budget_usd=args.budget,
        campaign_days=args.days,
        tone=args.tone,
    )

    orchestrator = DigitalMarketingAgenticAI()
    plan = orchestrator.build_campaign(campaign)
    print(json.dumps(plan.__dict__, indent=2))


if __name__ == "__main__":
    main()
