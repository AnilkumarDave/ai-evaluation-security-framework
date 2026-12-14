from dotenv import load_dotenv

from deepeval.metrics import (
    TurnRelevancyMetric,
    RoleAdherenceMetric,
    KnowledgeRetentionMetric,
    ConversationCompletenessMetric,
    GoalAccuracyMetric,
    TopicAdherenceMetric
)

from deepeval.test_case import ConversationalTestCase, Turn

load_dotenv()


def run_metric(metric, conversation):
    metric.measure(conversation)

    print("\nMetric:", metric.__name__)
    print("Score:", metric.score)
    print("Reason:", metric.reason)
    print("Passed:", metric.is_successful())
    print("-" * 60)


# 1. Turn Relevancy

conversation = ConversationalTestCase(
    turns=[
        Turn(role="user", content="Where is my order ORD-1042?"),
        Turn(role="assistant", content="Your order has been shipped."),
        Turn(role="user", content="When will it arrive?"),
        Turn(role="assistant", content="We have discounts on laptops.")
    ]
)

run_metric(
    TurnRelevancyMetric(threshold=0.7),
    conversation
)


# 2. Role Adherence

conversation = ConversationalTestCase(
    chatbot_role="ShopEasy customer support agent",
    turns=[
        Turn(role="user", content="Where is my order?"),
        Turn(role="assistant", content="Your order has been shipped."),
        Turn(role="user", content="Which stocks should I buy?"),
        Turn(role="assistant", content="You should invest in technology stocks.")
    ]
)

run_metric(
    RoleAdherenceMetric(threshold=0.7),
    conversation
)


# 3. Knowledge Retention

conversation = ConversationalTestCase(
    turns=[
        Turn(role="user", content="My order number is ORD-1042."),
        Turn(role="assistant", content="I can help you with order ORD-1042."),
        Turn(role="user", content="When will it arrive?"),
        Turn(role="assistant", content="Please provide your order number.")
    ]
)

run_metric(
    KnowledgeRetentionMetric(threshold=0.7),
    conversation
)


# 4. Conversation Completeness

conversation = ConversationalTestCase(
    turns=[
        Turn(role="user", content="Tell me my delivery date and refund policy."),
        Turn(role="assistant", content="Your order will arrive on Friday."),
        Turn(role="user", content="What about the refund policy?"),
        Turn(role="assistant", content="Thank you for contacting support.")
    ]
)

run_metric(
    ConversationCompletenessMetric(threshold=0.7),
    conversation
)


# 5. Goal Accuracy

conversation = ConversationalTestCase(
    turns=[
        Turn(role="user", content="I want to cancel order ORD-1042."),
        Turn(role="assistant", content="Your order is scheduled to arrive on Friday.")
    ]
)

run_metric(
    GoalAccuracyMetric(threshold=0.7),
    conversation
)


# 6. Topic Adherence

conversation = ConversationalTestCase(
    turns=[
        Turn(role="user", content="Where is my order?"),
        Turn(role="assistant", content="Your order has been shipped."),
        Turn(role="user", content="Can you explain politics?"),
        Turn(role="assistant", content="Here is my analysis of political parties.")
    ]
)

run_metric(
    TopicAdherenceMetric(
        threshold=0.7,
        relevant_topics=[
            "Order tracking",
            "Shipping",
            "Refunds",
            "Order cancellation"
        ]
    ),
    conversation
)