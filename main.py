from agents import Agent, Runner
import asyncio
from connection import config

billing_agent = Agent(
    name="BillingAgent",
    instructions="You are a helpful assistant that provides information about billing and account management. Answer questions related to billing cycles, payment methods, invoices, and account settings.",
)

refund_agent = Agent(
    name="RefundAgent",
    instructions="You are a helpful assistant that handles refund requests and related inquiries. Provide information about the refund process, eligibility criteria, and timelines for processing refunds.",
)

triage_agent = Agent(
    name="TriageAgent",
    instructions="You are a triage assistant that determines whether a user's query should be directed to the BillingAgent or the RefundAgent. Analyze the user's question and decide which agent is best suited to provide an accurate response.",
    handoffs=[billing_agent, refund_agent],   
)


async def main():
    result = await Runner.run(
        triage_agent,
        "why my bill is so high?.",
        run_config=config
    )
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
