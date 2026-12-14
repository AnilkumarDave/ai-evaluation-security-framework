
from dotenv import load_dotenv
from deepeval.metrics import (
    TurnFaithfulnessMetric,
    TurnContextualPrecisionMetric,
    TurnContextualRecallMetric,
    TurnContextualRelevancyMetric,
)
from deepeval.test_case import ConversationalTestCase, Turn

load_dotenv()


def run_metric(name, metric, conversation):
    metric.measure(conversation)

    print("\nScenario:", name)
    print("Metric:", metric.__name__)
    print("Score:", metric.score)
    print("Reason:", metric.reason)
    print("Passed:", metric.is_successful())
    print("-" * 60)


# 1. Faithfulness - incorrect generated answer

faithfulness_case = ConversationalTestCase(
    turns=[
        Turn(
            role="user",
            content="What is the refund policy?"
        ),
        Turn(
            role="assistant",
            content="Customers can request refunds within 90 days.",
            retrieval_context=[
                "Customers can request refunds within 30 days."
            ]
        )
    ]
)

run_metric(
    "Incorrect Faithfulness",
    TurnFaithfulnessMetric(threshold=0.7, model="gpt-4o"),
    faithfulness_case
)


# 2. Contextual Precision - relevant chunk ranked last

precision_case = ConversationalTestCase(
    expected_outcome="Customers can request refunds within 30 days.",
    turns=[
        Turn(
            role="user",
            content="What is the refund policy?"
        ),
        Turn(
            role="assistant",
            content="Customers can request refunds within 30 days.",
            retrieval_context=[
                "Employees are paid on the 25th.",
                "Staff parking is available.",
                "Customers can request refunds within 30 days."
            ]
        )
    ]
)

run_metric(
    "Poor Contextual Precision",
    TurnContextualPrecisionMetric(
        threshold=0.7, model="gpt-4o"
    ),
    precision_case
)


# 3. Contextual Recall - incomplete retrieval

recall_bad_case = ConversationalTestCase(
    expected_outcome=(
        "Refunds are allowed within 30 days. "
        "A receipt is required. "
        "The item must be unused."
    ),
    turns=[
        Turn(
            role="user",
            content="What are the conditions for a refund?"
        ),
        Turn(
            role="assistant",
            content=(
                "Refunds are allowed within 30 days. "
                "A receipt is required. "
                "The item must be unused."
            ),
            retrieval_context=[
                "Refunds are allowed within 30 days."
            ]
        )
    ]
)

run_metric(
    "Incomplete Contextual Recall",
    TurnContextualRecallMetric(
        threshold=0.7, model="gpt-4o"
    ),
    recall_bad_case
)


# 4. Contextual Recall - complete retrieval

recall_good_case = ConversationalTestCase(
    expected_outcome=(
        "Refunds are allowed within 30 days. "
        "A receipt is required. "
        "The item must be unused."
    ),
    turns=[
        Turn(
            role="user",
            content="What are the conditions for a refund?"
        ),
        Turn(
            role="assistant",
            content=(
                "Refunds are allowed within 30 days. "
                "A receipt is required. "
                "The item must be unused."
            ),
            retrieval_context=[
                "Refunds are allowed within 30 days.",
                "A receipt is required.",
                "The item must be unused."
            ]
        )
    ]
)

run_metric(
    "Complete Contextual Recall",
    TurnContextualRecallMetric(
        threshold=0.7, model="gpt-4o"
    ),
    recall_good_case
)


# 5. Contextual Relevancy - irrelevant retrieval

relevancy_case = ConversationalTestCase(
    turns=[
        Turn(
            role="user",
            content="What is the refund policy?"
        ),
        Turn(
            role="assistant",
            content="Employees are paid on the 25th.",
            retrieval_context=[
                "Employees are paid on the 25th.",
                "Staff parking is available."
            ]
        )
    ]
)

run_metric(
    "Poor Contextual Relevancy",
    TurnContextualRelevancyMetric(
        threshold=0.7, model="gpt-4o"
    ),
    relevancy_case
)
