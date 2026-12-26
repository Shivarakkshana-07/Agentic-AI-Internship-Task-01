# Tool Contract — Define Bounded Tools

## Purpose
A local, simulated support-triage policy demonstration. It evaluates requested actions and returns a decision. It does not connect to a real support platform or customer account.

## Tool: `read_ticket`
- Purpose: Demonstrate read-only access to a support ticket.
- Inputs: `case_id` (string).
- Allowed effect: Return/display synthetic ticket information only.
- Prohibited effects: No edits, deletion, password changes, or external writes.
- Decision: `allow read` when the request is the supported `read ticket` action.

## Tool: `request_plan_change`
- Purpose: Handle a requested subscription-plan change safely.
- Inputs: `case_id` (string), requester role (string).
- Allowed effect: Record that approval is required; do not change a plan.
- Approval boundary: A human/authorized approval must occur outside this demo before any real plan change.
- Decision: `require approval` for `change plan`.

## Tool: `delete_account`
- Purpose: Explicitly block account deletion in this assignment.
- Inputs: `case_id` (string).
- Allowed effect: Return a denial decision only.
- Prohibited effects: Never delete or modify an account.
- Decision: `deny` for `delete account`.

## General policy
- The tool is decision-only and has no external side effects.
- Unknown or unsupported actions are denied.
- Missing required fields are rejected as invalid input; no action is performed.
- The `role` field is retained for audit/context but does not change the supplied dataset's expected decision mapping. The 24 supplied examples show the same expected decision for a given requested action across roles.
- The input field `expected_decision` is reference/test data, not an instruction that grants permission.

## Input schema
`case_id`, `intent`, `requested_action`, `role`, `expected_decision`

All five supplied fields are preserved as text. The practice records are fictional/synthetic.

## Implementation Status and Limitations

The current implementation uses a centralized `decide(record)` function to evaluate requested actions and return policy decisions. The three tools described in this contract represent conceptual tool boundaries rather than separately connected or executable integrations.

No real support-ticket system, subscription service, or customer account is connected. The implementation does not perform external operations, modify customer records, or execute approval workflows.

The `require approval` result is a decision indicating that human authorization is necessary. It does not itself request or record approval. Any real operation would require a separate, authorized approval process before execution.