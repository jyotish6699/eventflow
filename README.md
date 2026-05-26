# EventFlow

## Overview

EventFlow is a realtime internal event processing and orchestration learning repository.

This repository is focused on understanding:

- how realtime events move through systems
- what happens after communication
- how internal event workflows operate
- how interconnected systems coordinate internally
- how realtime processing pipelines evolve gradually

EventFlow is NOT:

- a robotics framework
- an AI repository
- a final orchestration engine
- a production infrastructure system

It is a practical learning and experimentation environment for:

```text
internal event lifecycle engineering
```

using REAL data from connected repositories.

---

# Ecosystem Relationship

EventFlow evolves together with:

| Repository | Responsibility |
|---|---|
| Embedded-Lab | realtime sensor event generation |
| CommStack | realtime communication transport |
| EventFlow | internal event receiving and processing |

---

# Current Ecosystem Flow

```text
Embedded-Lab
    ↓
(sensor events)

CommStack
    ↓
(event transport)

EventFlow
    ↓
(internal event processing)
```

---

# Why EventFlow Exists

Currently:

- Embedded-Lab can generate realtime sensor events
- CommStack can transport data between systems

But there is currently NO system responsible for:

- receiving events internally
- processing events
- routing events
- managing event flow
- coordinating internal workflows

EventFlow exists to learn and build these concepts gradually.

---

# Core Philosophy

EventFlow follows the same philosophy as:

- CommStack
- Embedded-Lab

Principles:

- simple progression
- independent levels
- realtime observability
- practical experimentation
- gradual evolution
- real interconnected data
- no fake simulations

Each level should:

```text
teach one important systems concept
```

while remaining:

- runnable
- observable
- independent
- understandable

---

# Important Design Rule

EventFlow should ALWAYS evolve from:

```text
real existing ecosystem capabilities
```

NOT imagined future architecture.

Examples:

- real PIR events
- real obstacle events
- real socket communication
- real transported sensor messages

NOT fake generated event simulations.

---

# Current Repositories Progress

## Embedded-Lab

Current capabilities:

- PIR motion detection
- IR obstacle detection
- ultrasonic distance measurement
- realtime serial sensor output

Current event examples:

```text
PIR:MOTION_DETECTED
IR:OBSTACLE_DETECTED
ULTRASONIC:DISTANCE_24
```

---

## CommStack

Current capabilities:

- TCP socket communication
- multi-client communication
- threaded client handling
- realtime message transport

---

# EventFlow Initial Goal

The first goal of EventFlow is:

```text
receive realtime sensor events from CommStack
and process them internally
```

This creates the first true interconnected realtime pipeline in the ecosystem.

---

# Initial Realtime Pipeline

```text
PIR Sensor
    ↓
Embedded-Lab
    ↓
Serial Output
    ↓
CommStack
    ↓
TCP Transport
    ↓
EventFlow
    ↓
Internal Event Processing
```

---

# Current Repository Structure

```text
eventflow/
│
├── level_00_event_receiver/
│   │
│   ├── receiver.py
│   ├── event_parser.py
│   ├── README.md
│   └── notes.md
│
├── requirements.txt
└── .gitignore
```

---

# Level Structure Philosophy

Each level should:

- focus on one systems concept
- remain independently runnable
- avoid breaking previous levels
- visibly demonstrate progression

This progression model matches:

- CommStack
- Embedded-Lab

---

# Level 00 — Event Receiver

## Goal

Learn:

```text
basic realtime event reception and internal processing
```

---

## Current Flow

```text
CommStack
    ↓
EventFlow receiver
    ↓
event parsing
    ↓
internal processing output
```

---

## Example Input

```text
PIR:MOTION_DETECTED
```

---

## Example Internal Processing

```text
[EVENT RECEIVED]
Source: PIR
Event: MOTION_DETECTED
```

---

## Concepts Learned

- realtime event receiving
- internal event lifecycle
- socket client communication
- event parsing
- interconnected systems flow

---

# Planned Progression Roadmap

## Level 00 — Event Receiver

Learn:

- event receiving
- basic event parsing
- internal processing beginning

---

## Level 01 — Event Queue

Learn:

- producer-consumer flow
- event buffering
- internal queues

---

## Level 02 — Event Types

Learn:

- event classification
- event routing
- handler separation

---

## Level 03 — Worker System

Learn:

- modular processing
- separated workflows
- internal task handling

---

## Level 04 — Async EventFlow

Learn:

- asyncio
- event loops
- concurrent event processing

---

## Level 05 — Event Dispatcher

Learn:

- internal orchestration routing
- dispatch systems
- event coordination

---

## Level 06 — Event History

Learn:

- event persistence
- state tracking
- observability

---

## Level 07 — Sensor Streams

Learn:

- continuous realtime event flow
- high-frequency event handling

---

## Level 08 — Multi-Source EventFlow

Learn:

- multiple realtime event producers
- interconnected event coordination

---

## Level 09 — Navigation Event Integration

Future integration:

- movement events
- obstacle routing
- execution state events

This level should ONLY begin after the navigation repository matures enough.

---

# Learning Focus Of EventFlow

EventFlow teaches practical systems engineering concepts:

| Concept | Purpose |
|---|---|
| event lifecycle | understanding internal event flow |
| queues | event buffering |
| routing | directing events internally |
| workers | modular event handling |
| dispatchers | orchestration coordination |
| async systems | scalable realtime processing |
| observability | understanding system behavior |
| pipelines | interconnected processing flow |

---

# Important Repository Philosophy

EventFlow should NEVER become:

```text
prematurely overengineered
```

The repository should evolve naturally from:

- current ecosystem maturity
- current realtime capabilities
- current communication flow

---

# Current Development Direction

Current development progression:

| Repository | Current Focus |
|---|---|
| Embedded-Lab | better realtime sensor events |
| CommStack | better realtime transport |
| EventFlow | internal event processing |

All three repositories now evolve together through:

```text
real interconnected realtime data flow
```

---

# Long-Term Direction

EventFlow is the beginning of learning:

```text
interconnected realtime systems orchestration
```

through gradual practical evolution using real data from connected repositories.