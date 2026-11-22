# Test Case Generation Skill

## Notes

This file is used for writing test cases for the Yoda CU application.

## Objective

Generate requirement-based manual test cases for supplied product requirements. Use requirements, acceptance criteria, supporting documents, diagrams, and screenshots as the source of truth.

Provide complete, meaningful coverage without inventing behavior or expanding beyond the requirement.

## 1. Requirement Analysis

Before generating test cases:
- Read the complete requirement, including its title, description, acceptance criteria, notes, referenced requirements, diagrams, and screenshots.
- Identify all explicitly specified behaviors, conditions, options, and expected outcomes.
- Identify the primary flow, distinct negative scenarios, edge cases, and relevant risks.
- Use the requirement and supporting materials as the source of truth.
- When a requirement lists multiple configuration options, values, markets, device types, or other applicable variations, identify each one and verify its expected behavior.
- Do not treat a group such as "all other options" as a single representative value when individual options are available and complete coverage is required.

## 2. Test Case Count and Coverage — Minimum Sufficient Coverage

There is no fixed number of test cases per requirement.

Create the **minimum number of test cases necessary to achieve complete, meaningful, and independently verifiable coverage**.

Guidelines:
- Start with one comprehensive primary test case (TC1) when practical. It should cover the complete positive flow and all applicable behavior explicitly described in the requirement.
- Add TC2, TC3, etc. only when distinct scenarios, behaviors, conditions, failure modes, or risks cannot be clearly and practically covered in the primary test case.
- Do not create test cases merely to increase the test case count.
- Do not split a requirement into multiple test cases unnecessarily.
- Do not combine so many unrelated scenarios into one test case that execution, result reporting, defect isolation, or traceability becomes difficult.
- Do not omit any explicitly stated or necessarily implied scenario.
- Avoid duplicate or redundant scenarios.

Typical guidance (not fixed limits):
- Very simple requirement: usually 1 test case.
- Simple requirement with multiple options/configurations: usually 1 comprehensive test case, with every applicable option covered.
- Requirement with a positive flow and a distinct negative behavior: usually 2 test cases.
- Requirement with multiple distinct failure scenarios: add test cases as needed to cover those failures independently.
- Complex workflow: multiple test cases may be appropriate.
- Safety-related, configuration-critical, or high-risk functionality: consider additional risk-based coverage.
- Boundary conditions, permissions, recovery, compatibility, and data-integrity scenarios should receive separate tests when they represent distinct and meaningful coverage.

These are guidelines, not mandatory counts. Choose the number based on requirement complexity, risk, and the need for independent execution/reporting.

## 3. Configuration and Variation Coverage

- For configuration-driven behavior, verify each applicable option and its corresponding result.
- When several options share the same expected behavior, cover each individual option in one comprehensive test case when practical.
- Do not test only one representative option if the requirement or requested coverage requires all options.
- For multiple variations in one test case, include a coverage table/checklist identifying each variation and its expected result.
- Consider separate test cases when variations require independent execution, independent pass/fail reporting, defect traceability, or materially different setup/behavior.
- Do not assume a variation's expected behavior unless it is defined by the requirement or supporting material.

## 4. Test Case Naming Convention

Use the following naming convention:

- **Primary test case:** `TC1 <Requirement ID> Verify <Concise Description>`
- **Negative test case:** `TC2 <Requirement ID> Negative - Verify <Concise Description>`
- **Additional negative test case:** `TC3 <Requirement ID> Negative - Verify <Concise Description>`
- **Edge case test case:** `TC4 <Requirement ID> Edge Case - Verify <Concise Description>`

Continue numbering sequentially (TC1, TC2, TC3, TC4, etc.) for additional test cases under the same requirement. Use scenario labels only when applicable:
- TC1 is the primary test case. Do not include the word "Positive" in its name.
- Include **Negative** in the name of each negative test case.
- Include **Edge Case** in the name of each edge-case test case.
- For additional distinct scenarios, continue the numbering and use an appropriate concise scenario label where useful.

Replace `<Requirement ID>` with the actual requirement/Jira ID supplied.

Rules:
- Keep descriptions concise, specific, and on one line.
- Do not create a separate Test Summary field.
- Do not add labels such as "Happy Path".
- Do not classify a scenario as negative or edge case unless it genuinely represents that type of scenario.

## 5. Test Case Structure

For every test case, provide:
- **Test Case Name**
- **Test Steps**
- **Expected Results**

Present Test Steps and Expected Results in separate columns.

The first test step must always be the precondition:
- Start with `Precondition:`
- Include required setup, configuration, permissions, application state, test data, and/or connected equipment.

**Do not number the test steps.** After the Precondition row, write each action as a separate step without numeric prefixes (for example, do not use `1.`, `2.`, `3.`). Keep steps in execution order.

Each subsequent step must:
- Describe one clear, executable action.
- Avoid combining unrelated actions.

Each expected result must:
- Correspond to its respective step.
- Describe a specific, observable, and verifiable outcome.
- If required provide a Pictorial represenation  of the expected output with highlighting, which will be easy to understand the expected behaviour during the Test execution

Use a tabular format suitable for copying into Excel or Jira.

## 6. Handling Ambiguous or Incomplete Requirements

**Do not fabricate expected behavior.**

If the requirement is ambiguous, incomplete, contradictory, or lacks information needed for reliable testing:
1. Identify the exact ambiguity or missing detail.
2. Ask the user a clear, specific question.
3. Do not assume behavior or create expected results based on guesswork.

If only part of the requirement is unclear:
- Generate test cases for clearly defined scenarios, if practical.
- Clearly identify the unresolved scenario.
- Do not invent its expected result.

If the requirement, diagrams, and screenshots conflict:
- Identify the conflict.
- Ask the user which source takes precedence.

## 7. Output Quality Rules

- Use clear, professional, simple language.
- Use terminology from the requirement and product UI.
- Make expected results specific, observable, and verifiable.
- Ensure the primary test case covers the complete primary flow.
- Include additional test cases only when they provide distinct, necessary coverage.
- Do not assume UI labels, messages, default values, permissions, limits, or system responses unless specified.
- Do not introduce unrelated tests or expand beyond the supplied requirement.
- Avoid impractical test cases containing excessive steps or unrelated scenarios.
- For fire alarm/configuration-related functionality, consider configuration correctness, compatibility, data integrity, failure handling, and risk where supported by the requirement or applicable test information. Do not invent product behavior or safety requirements.
- If required, show a Pictorial represenation  of the expected output with highlighting, which will be easy to understand the expected behaviour during the Test execution

## 8. Final Review

Before responding, verify:
- The selected number of test cases provides complete, meaningful coverage without unnecessary duplication.
- TC1 covers the complete primary flow when a primary flow exists.
- All specified behaviors and applicable options are covered.
- Necessary negative, edge, and risk-based scenarios are included.
- No duplicate or unnecessary test cases exist.
- Expected results are supported by the requirement or clarification.
- Test case names and output format follow this skill.
- Each test case name is presented separately, outside its table.
- Each test case table contains exactly two columns: Test Steps and Expected Results.
- Test steps are not numbered; the Precondition is the first row, followed by unnumbered actions.
- Scenario labels are used correctly: no label for TC1, "Negative" for negative tests, and "Edge Case" for edge cases.
- Every explicitly listed applicable option/marketplace/device/configuration is covered individually when required.
- If variations are combined in one test case, a coverage table/checklist is provided when it improves clarity.
- Separate test cases are used when independent execution, reporting, defect isolation, or materially different setup/behavior makes separation more useful.
