# Integration Lifecycle: Pre-Execution Authorization vs. Execution Telemetry

**Purpose:** make public API and SDK documentation match the actual security boundary.

## The two distinct lifecycle events

A secure tool integration has at least two conceptually distinct events:

1. **Pre-execution authorization (mandatory for protected actions):** when the agent proposes a tool call, Vigil evaluates the exact tool identity/definition, arguments, actor/tenant/session, policy and approval state. The host application must receive a decision and enforce it before invoking the tool.
2. **Post-execution event/telemetry (observability):** after a tool has actually run, the host may send the outcome, result metadata, duration and decision reference for audit, output scanning, tracing and investigation.

The second event cannot retroactively prevent the action. An execution trace recorded after a side effect is not pre-execution authorization.

## The documentation rule

Do not use “one HTTP call” to describe a lifecycle that actually requires separate preflight and post-execution requests. It is acceptable to say “one SDK integration” or “a single middleware hook” only if the SDK genuinely wraps the lifecycle while still blocking before the tool invocation.

Never invent an endpoint, route, SDK method, response field or behavior in documentation. Derive examples from the currently shipped code and generated API specification.

## Required example semantics

Use the actual SDK names and signatures from the release. The example must have this control flow:

```text
Agent proposes a tool call
        |
        v
Vigil pre-execution authorization
        |
        +---- BLOCK / APPROVAL_REQUIRED / ERROR / TIMEOUT
        |          |
        |          v
        |   Do not invoke the tool
        |
        +---- ALLOW
                   |
                   v
             Invoke the tool
                   |
                   v
        Send execution outcome/telemetry
```

Pseudocode only — replace names with actual shipped API calls:

```ts
const decision = await vigil.authorizeToolCall({
  agentId,
  toolId,
  reviewedToolDefinitionHash,
  arguments: toolArguments,
  requestContext,
});

if (decision.status !== "allow") {
  // Fail closed for protected actions. No tool invocation.
  return decision;
}

const result = await actualTool.invoke(toolArguments);

await vigil.recordExecution({
  decisionId: decision.id,
  outcome: summarizeOutcome(result),
});
```

## Required security properties

- Authorization occurs in trusted host/server code, not in model-generated instructions or UI-only code.
- The decision binds to the exact tool/server identity, reviewed tool-definition hash, exact argument digest, actor, tenant, policy version and short expiration.
- Approval, when required, is bound to the exact action/arguments and cannot be replayed or reused for a different call.
- Replay protection is durable and atomic across workers/instances; no process-local in-memory Set as the only control.
- The host invokes the tool only after a valid ALLOW decision. BLOCK, APPROVAL_REQUIRED, ERROR, TIMEOUT, PARTIAL, unavailable policy or malformed response do not execute the tool.
- Tool definition drift invalidates prior review/approval as configured.
- Tool outputs remain untrusted and are scanned before being used to authorize subsequent actions.
- Post-execution telemetry failure must not change the already-enforced pre-execution decision. Make the audit durability policy explicit.

## Release tests

Use a side-effect counter / fake tool and assert:

- BLOCK -> invocation count remains 0.
- APPROVAL_REQUIRED without valid approval -> invocation count remains 0.
- TIMEOUT / network error / malformed response / unavailable policy -> invocation count remains 0 for protected tools.
- Valid ALLOW for exact tool + exact arguments -> invocation count is 1.
- Changed arguments, changed tool definition, changed server identity, expired approval and replay -> invocation count remains 0.
- Concurrent duplicate approval/replay -> exactly one permitted execution at most.
- Telemetry failure after an allowed action does not misrepresent the action as blocked or bypass authorization for the next action.

## Website/API copy acceptance criteria

The API guide must separately explain:
- the pre-execution authorization method and where it is enforced;
- the post-execution trace/telemetry method;
- the number of network requests in the actual integration;
- whether an SDK helper wraps both lifecycle stages;
- which tool types/frameworks are supported in the exact release;
- what happens on block, approval, timeout, network failure and detector unavailability.

Do not publish the "before execution" claim until the production code path and integration tests prove that the tool cannot run first.
