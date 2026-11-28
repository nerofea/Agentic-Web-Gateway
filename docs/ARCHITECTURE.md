# Architecture

Status: proposed; implementation deferred until competition eligibility is confirmed.

## Objective
Expose discoverable commercial capabilities and coordinate permission-controlled browser-executable agent workflows.

## Component boundaries
- `identity`: independent domain module; contract and implementation pending.
- `discovery`: independent domain module; contract and implementation pending.
- `orchestration`: independent domain module; contract and implementation pending.
- `browser`: independent domain module; contract and implementation pending.
- `policy`: independent domain module; contract and implementation pending.

## Integration boundaries
- Open agentic web specification adapter: versioned external interface; no private source or credentials in this repository.
- Commercial service adapters: versioned external interface; no private source or credentials in this repository.
- NFN authorization adapter: versioned external interface; no private source or credentials in this repository.

## Proposed component diagram

```mermaid
flowchart TD
    Client[Demo client] --> Service[Application boundary]
    Service --> M0[identity]
    Service --> M1[discovery]
    Service --> M2[orchestration]
    Service --> M3[browser]
    Service --> M4[policy]
    Service --> Adapter[External adapters]
    Adapter --> External[External services]
```

## Security
Deny unauthorized actions by default. Use isolated test environments and synthetic data; never commit credentials. Validate external inputs and record failures.
