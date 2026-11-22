# Test Case Generation Skill

## Objective
Generate requirement-based manual test cases for the supplied product requirements. Use requirements, acceptance criteria, supporting documents, diagrams, and screenshots as the source of truth.

Provide complete coverage without inventing behavior or expanding beyond the requirement.

## 1. Requirement Analysis
Before generating test cases:
- Read the complete requirement, including its title, description, acceptance criteria, notes, referenced requirements, diagrams, and screenshots.
- Identify all explicitly specified behaviors, conditions, options, and expected outcomes.
- Determine the complete positive flow and any meaningful negative or edge scenarios.
- Use the requirement and supporting materials as the source of truth.

## 2. Test Case Count and Coverage
- Create **one primary test case (TC1) per requirement**, covering the complete positive flow and all applicable explicitly defined behavior.
- Add **TC2** only when a meaningful negative scenario or edge case requires separate validation.
- Add **TC3** only when another distinct scenario is necessary for complete coverage.
- Do not split a requirement into multiple test cases unnecessarily.
- Do not omit explicitly stated or necessarily implied scenarios.
- Avoid duplicate or redundant coverage.
- For configuration-driven behavior, verify all applicable options and their corresponding results. Cover multiple options in one test case when practical.

## 3. Test Case Naming Convention
Use the following format:
- `TC1 <Requirement ID> Verify <Concise Description>`
- `TC2 <Requirement ID> Verify <Concise Description>`
- `TC3 <Requirement ID> Verify <Concise Description>`

Replace `<Requirement ID>` with the actual requirement/Jira ID provided.

Rules:
- Use TC1 for the primary comprehensive test case.
- Use TC2 and TC3 only for distinct, necessary scenarios.
- Keep descriptions concise, specific, and on one line.
- Do not create a separate Test Summary field.
- Do not add labels such as "Happy Path", "Negative Case", or "Edge Case".

## 4. Test Case Structure
For every test case, provide:
- **Test Case Name**
- **Test Steps**
- **Expected Results**

Present Test Steps and Expected Results in separate columns.

The first step must always be the precondition:
- Start with `Precondition:`
- Include all necessary setup, configuration, permissions, application state, test data, and connected equipment.

Each subsequent step must:
- Describe one clear, executable action.
- Be written in execution order.
- Avoid combining unrelated actions.

Each expected result must:
- Correspond to its respective test step.
- Describe a specific, observable, and verifiable outcome.

Use a tabular format suitable for copying into Excel or Jira.

## 5. Handling Ambiguous or Incomplete Requirements
**Do not fabricate expected behavior.**

If the requirement is ambiguous, incomplete, contradictory, or lacks information needed for reliable testing:
1. Identify the exact ambiguity or missing information.
2. Ask the user a clear, specific question.
3. Do not assume behavior or create expected results based on guesswork.

If only part of the requirement is unclear:
- Generate test cases for the clearly defined scenarios, if practical.
- Clearly identify the unresolved scenario.
- Do not invent its expected result.

If the requirement, diagrams, and screenshots conflict:
- Identify the conflict.
- Ask the user which source takes precedence.

## 6. Output Quality Rules
- Use clear, professional, simple language.
- Use terminology from the requirement and product UI.
- Make expected results specific, observable, and verifiable.
- Ensure TC1 covers the complete primary flow.
- Include additional test cases only when they provide distinct, necessary coverage.
- Do not assume UI labels, messages, default values, permissions, limits, or system responses unless specified.
- Do not introduce unrelated tests or expand beyond the requirement.
- Avoid impractical test cases containing excessive steps or unrelated scenarios.

## 7. Final Review
Before responding, verify:
- TC1 covers the complete primary flow.
- All specified behaviors and applicable options are covered.
- Necessary negative or edge scenarios are included.
- No duplicate or unnecessary test cases exist.
- Expected results are supported by the requirement or clarification.
- Test case names and output format follow this skill.
