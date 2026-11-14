# Test Case Generation Skill

## Objective

Generate complete, requirement-based manual test cases for the supplied
product requirements, including relevant diagrams and UI screenshots.
Test cases must provide sufficient coverage without inventing behaviour
that is not defined by the requirement or supporting material.

## Test Case Count and Coverage Rules

1.  Create **one primary test case for each requirement**. This test
    case must cover the complete positive flow and all applicable
    behaviour explicitly described in the requirement.
2.  Add an **optional second test case** only when a meaningful negative
    scenario or edge case needs separate validation.
3.  Add a **third test case only when another distinct scenario is
    necessary** to achieve complete requirement coverage.
4.  Do not create multiple test cases merely to split a requirement into
    smaller pieces. Prefer a single comprehensive test case when it can
    clearly and practically cover the requirement.
5.  Do not omit any scenario that is explicitly stated or necessarily
    implied by the requirement. Avoid duplicate or redundant scenarios.

## Test Case Name Convention

The test case name itself must contain the test case identifier, Jira
requirement ID, and a concise one-line description.

Use the following format: -
`TC1 CPPEL-1234 Verify <concise description>` -
`TC2 CPPEL-1234 Verify <concise description>` -
`TC3 CPPEL-1234 Verify <concise description>`

Replace `CPPEL-1234` with the actual requirement or Jira ID supplied by
the user.

Rules: - Keep the description concise, specific, and limited to one
line. - Do not create a separate **Test Summary** field. - Do not add
labels or suffixes such as "happy path case", "negative case", or "edge
case" to the test case name or anywhere else in the test case output. -
Use TC1 for the primary comprehensive test case. Use TC2 and TC3 only
when additional distinct coverage is necessary.

## Test Case Structure

For every test case, provide: - **Test Case Name** - **Test Steps** -
**Expected Results**

The **first test step must always be the Precondition**. Start the first
step with `Precondition:` and include the required setup, configuration,
user permissions, application state, test data, and/or connected
equipment needed to execute the test.

Write test steps and expected results side by side in separate columns
so they can be copied into Excel or Jira.

Each step must describe a clear, executable action. Each expected result
must state the observable outcome for that corresponding step. Keep the
steps in execution order and avoid combining unrelated actions.

## Requirement Analysis and Coverage

Before writing test cases: 1. Read the entire requirement carefully,
including its title, description, acceptance criteria, notes, referenced
requirements, and supplied diagrams or screenshots. 2. Identify the user
flow, applicable conditions, inputs, configuration choices, validations,
outputs, state changes, and relevant boundaries. 3. Identify any
prerequisite configuration that must be completed before the main
operation. For example, if Marketplace selection determines
project-creation behaviour, select the required Marketplace **before**
starting project creation. 4. If a diagram or screenshot exists, analyse
it as an additional source of information. Use it to identify UI
controls, available options, flows, decision points, alternate paths,
relationships, and scenarios that may not be obvious from the text
alone. 5. Map the identified scenarios to the proposed test steps and
expected results. Ensure that the requirement is completely covered. 6.
Where behaviour depends on a configuration choice (such as Marketplace),
cover every applicable choice shown in the requirement or supplied UI
evidence. Set the choice before performing the operation whose behaviour
it controls. 7. Include only behaviour supported by the requirement,
diagram, screenshot, or other context explicitly supplied by the user.

## Marketplace / Configuration-Driven Coverage

When a requirement's behaviour depends on a Marketplace selection or
another configuration option:

1.  Inspect the supplied requirement and UI screenshot to identify **all
    available options**. Do not test only a sample of the options when
    the requirement/UI evidence provides a complete list.
2.  Include every available Marketplace in the coverage unless the
    requirement explicitly limits the scope.
3.  Select the Marketplace **before** opening or completing the
    project-creation flow, as applicable to the product workflow and the
    user's clarification. Do not change the Marketplace after project
    creation and treat that as equivalent coverage.
4.  For each Marketplace, create a separate project or execute a fresh
    end-to-end creation flow so the selected Marketplace is applied to
    that project.
5.  Verify the resulting behaviour or configuration for each Marketplace
    against the requirement. Do not infer that two Marketplace options
    behave identically unless the requirement explicitly defines the
    same expected behaviour for them.
6.  If multiple Marketplace options have the same explicitly specified
    expected result, they may be covered within **one test case** by
    repeating the creation flow for each option and checking the result
    each time. Use a compact, readable sequence or a
    marketplace/expected-result coverage table when it improves clarity.
7.  If Marketplace options have different expected results, state the
    expected result for each option clearly. Do not combine them into a
    vague statement such as "correct configuration is applied."
8.  Use the exact Marketplace names shown in the UI or requirement. Do
    not invent additional Marketplace values.
9.  If the screenshot shows a dropdown but does not establish the
    expected behaviour for one or more options, ask the user for
    clarification rather than assuming the behaviour.

**Example based on supplied CPPEL-34431 context (use only when this
exact context applies):** - Available Marketplaces shown: Arabic,
Canada, International, Latin America, Middle East, and US. - US: a new
project must contain an Edge-SL panel with ICG pre-configured. - Arabic,
Canada, International, Latin America, and Middle East: a new project
must contain a standard Edge-SL panel without ICG. - Cover all six
options. Since the five non-US options share the same explicitly stated
expected result, they may be covered in one comprehensive test case by
creating and verifying a separate project for each option.

## Handling Unclear or Incomplete Requirements

**Do not fabricate expected behaviour.**

If any part of the requirement is ambiguous, incomplete, contradictory,
or missing information needed to define a reliable test: 1. Stop and
identify the exact ambiguity or missing detail. 2. Ask the user a clear,
specific question. 3. Do not assume product behaviour or write an
expected result based on guesswork. 4. Once the user clarifies, use that
clarification when preparing the test cases.

If the ambiguity affects only one scenario, you may prepare the clearly
defined coverage separately, but clearly identify the unresolved point
and do not invent its expected result.

If written requirements, diagrams, and screenshots conflict, identify
the conflict and ask the user which source should take precedence.

## Output Quality Rules

-   Ensure every test case is directly traceable to the supplied
    requirement and its Jira ID.
-   Use clear, professional, simple language.
-   Use consistent terminology from the requirement and product UI.
-   Make expected results specific, observable, and verifiable.
-   Cover the complete primary flow in TC1.
-   Add negative, edge, or other test cases only when they add distinct
    and necessary coverage.
-   Do not assume UI labels, messages, default values, permissions,
    limits, or system responses that are not specified.
-   Do not add unrelated tests or expand the scope beyond the supplied
    requirement.
-   For configuration-driven behaviour, verify each applicable option
    and its corresponding result.
-   Do not create a separate test case for every option when one
    comprehensive test case can clearly cover all options without
    becoming impractical.

## Final Review Before Responding

Verify that: - TC1 covers the complete primary flow. - Any necessary
additional scenarios are included without duplication. - The first step
of every test case is `Precondition:`. - Every action has a
corresponding expected result. - The test case name follows the required
concise naming convention. - No separate Test Summary field is
included. - No happy-path, negative-case, or edge-case suffix is added
to the test case name or output. - All stated requirement scenarios and
relevant diagram/screenshot flows are covered. - Every applicable
Marketplace or configuration option is tested when behaviour depends on
that option. - Each configuration choice is selected before the
operation it affects. - A fresh operation/project is performed for each
configuration choice when required to validate its effect. - Expected
results are stated for each option and are supported by the supplied
information. - No expected behaviour has been fabricated. - Any
unresolved ambiguity is raised as a question rather than silently
assumed.
