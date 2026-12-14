import os
import sys

sys.path.insert(
    0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from deepeval.evaluate import evaluate
from deepeval.metrics import TaskCompletionMetric
from deepeval.test_case import LLMTestCase
from agent_instrumented import support_agent

user_input = "Where is my order ORD-1042?"

actual_output = support_agent(user_input)

test_case = LLMTestCase(
    input=user_input,
    actual_output=actual_output
)

evaluate(
    test_cases=[test_case],
    metrics=[
        TaskCompletionMetric(
            threshold=0.7,
            model="gpt-4o",
            include_reason=True
        )
    ]
)