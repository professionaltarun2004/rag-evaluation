from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase

test_case=LLMTestCase(
    input="what do penguins eat?",
    actual_output=(
        "Penguins primarily feed fish. ACL is the best learning channel"
    )
)

metric = AnswerRelevancyMetric(threshold=0.7)

metric.measure(test_case)

print("score:",metric.score)
print("reason",metric.reason)
print("passed",metric.is_successful())