
from dotenv import load_dotenv
from deepeval.evaluate import evaluate
from deepeval.metrics import (
    TurnRelevancyMetric,
    RoleAdherenceMetric,
    KnowledgeRetentionMetric,
    ConversationCompletenessMetric,
    GoalAccuracyMetric,
    TopicAdherenceMetric,
)
from deepeval.test_case import ConversationalTestCase, Turn

load_dotenv()

test_case = ConversationalTestCase(
    chatbot_role="ShopEasy customer support agent",
    turns=[
        Turn(
            role="user",
            content="My order number is ORD-1042."
        ),
        Turn(
            role="assistant",
            content="I can help you with order ORD-1042."
        ),
        Turn(
            role="user",
            content="When will it arrive?"
        ),
        Turn(
            role="assistant",
            content="Your order will arrive on Friday."
        ),
        Turn(
            role="user",
            content="What delivery date did you mention?"
        ),
        Turn(
            role="assistant",
            content="I mentioned Friday."
        ),
        Turn(
            role="user",
            content="Can I cancel this order?"
        ),
        Turn(
            role="assistant",
            content="Please confirm whether you want to cancel order ORD-1042."
        ),
    ]
)

metrics = [
    TurnRelevancyMetric(threshold=0.7, model="gpt-4o"),
    RoleAdherenceMetric(threshold=0.7, model="gpt-4o"),
    KnowledgeRetentionMetric(threshold=0.7, model="gpt-4o"),
    ConversationCompletenessMetric(
        threshold=0.7, model="gpt-4o"
    ),
    GoalAccuracyMetric(threshold=0.7, model="gpt-4o"),
    TopicAdherenceMetric(
        relevant_topics=[
            "Order tracking",
            "Shipping",
            "Refunds",
            "Order cancellation"
        ],
        threshold=0.7,
        model="gpt-4o"
    ),
]

evaluate(
    test_cases=[test_case],
    metrics=metrics
)
