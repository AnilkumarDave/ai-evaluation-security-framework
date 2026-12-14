from dotenv import load_dotenv
from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCase, SingleTurnParams

load_dotenv()

test_case = LLMTestCase(
    input="Generate a Playwright TypeScript test for login functionality.",
    actual_output="""
import { test, expect } from '@playwright/test';

test('Valid login', async ({ page }) => {
    await page.goto('https://example.com/login');
    await page.locator('#username').fill('testuser');
    await page.locator('#password').fill('testpassword');
    await page.locator('#login').click();
    await expect(page).toHaveURL(/dashboard/);
});
"""
)

metric = GEval(
    name="Playwright Code Quality",
    evaluation_steps=[
        "Check that the code uses Playwright and TypeScript.",
        "Check that the code opens the login page.",
        "Check that it enters the username and password.",
        "Check that it clicks the login button.",
        "Check that it verifies successful login."
    ],
    evaluation_params=[
        SingleTurnParams.INPUT,
        SingleTurnParams.ACTUAL_OUTPUT
    ],
    threshold=0.7,
    model="gpt-4o"
)

metric.measure(test_case)

print("Score:", metric.score)
print("Reason:", metric.reason)
print("Passed:", metric.is_successful())