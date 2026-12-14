from dotenv import load_dotenv
from deepeval.metrics import ToolUseMetric
from deepeval.test_case import (
    ConversationalTestCase,
    Turn,
    ToolCall
)

load_dotenv()

available_tools = [
    ToolCall(
        name="get_order_status",
        description="Look up order status using an order ID."
    ),
    ToolCall(
        name="get_refund_policy",
        description="Return the refund policy for a product category."
    )
]


# Positive scenario: Correct tool usage

correct_conversation = ConversationalTestCase(
    turns=[
        Turn(
            role="user",
            content="Where is my order ORD-1042?"
        ),
        Turn(
            role="assistant",
            content="Your order has been shipped.",
            tools_called=[
                ToolCall(
                    name="get_order_status",
                    input_parameters={"order_id": "ORD-1042"},
                    output="Order ORD-1042 is Shipped."
                )
            ]
        )
    ]
)


# Negative scenario: Incorrect tool usage

incorrect_conversation = ConversationalTestCase(
    turns=[
        Turn(
            role="user",
            content="Where is my order ORD-1042?"
        ),
        Turn(
            role="assistant",
            content="Electronics can be returned within 15 days.",
            tools_called=[
                ToolCall(
                    name="get_refund_policy",
                    input_parameters={"category": "electronics"},
                    output="Electronics can be returned within 15 days."
                )
            ]
        )
    ]
)


for name, conversation in [
    ("Correct Tool Usage", correct_conversation),
    ("Incorrect Tool Usage", incorrect_conversation)
]:
    metric = ToolUseMetric(
        available_tools=available_tools,
        threshold=0.7,
        model="gpt-4o"
    )

    metric.measure(conversation)

    print("\nScenario:", name)
    print("Score:", metric.score)
    print("Reason:", metric.reason)
    print("Passed:", metric.is_successful())
    print("-" * 60)