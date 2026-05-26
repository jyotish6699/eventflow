# Level 00 — Event Receiver

## Overview

Level 00 is the first realtime internal event processing level of EventFlow.

This level introduces the beginning of:

```text
internal event lifecycle processing
```

using REAL events generated from connected repositories.

---

# Current Ecosystem Connection

Current realtime flow:

```text
Embedded-Lab
    ↓
(sensor event generation)

CommStack
    ↓
(TCP event transport)

EventFlow
    ↓
(event receiving + internal processing)
```

---

# Goal Of Level 00

The goal of this level is:

```text
receive realtime events from CommStack
and process them internally
```

This is the first step toward:

- internal event orchestration
- realtime processing pipelines
- interconnected systems flow

---

# What This Level Teaches

Level 00 introduces:

- realtime socket receiving
- event lifecycle beginning
- internal event processing
- event parsing
- realtime interconnected systems flow

---

# Current Event Format

Current events use a simple format:

```text
SOURCE:EVENT
```

Examples:

```text
PIR:MOTION_DETECTED
IR:OBSTACLE_DETECTED
ULTRASONIC:DISTANCE_24
```

This format is intentionally simple for:

- readability
- debugging
- realtime observation
- gradual progression

---

# Current Folder Structure

```text
level_00_event_receiver/
│
├── receiver.py
├── event_parser.py
├── README.md
└── notes.md
```

---

# File Responsibilities

## receiver.py

Responsibilities:

- connect to CommStack server
- receive realtime messages
- forward raw event data for processing

---

## event_parser.py

Responsibilities:

- parse incoming event strings
- extract source and event type
- display processed event information

---

## notes.md

Used for:

- observations
- event flow understanding
- debugging notes
- realtime behavior analysis

---

# Current Realtime Flow

## Step 1 — Embedded-Lab

Sensor generates event:

```text
PIR:MOTION_DETECTED
```

---

## Step 2 — CommStack

CommStack transports the message through TCP communication.

---

## Step 3 — EventFlow Receiver

receiver.py receives the event.

---

## Step 4 — Internal Processing

event_parser.py processes event internally.

Example output:

```text
[EVENT RECEIVED]
Source: PIR
Event: MOTION_DETECTED
```

---

# Why Level 00 Is Important

Before this level:

```text
communication ended after transport
```

After this level:

```text
communication becomes internal processing
```

This is the beginning of understanding:

```text
internal event orchestration systems
```

---

# Current Scope Limitations

Level 00 intentionally does NOT include:

- queues
- workers
- async processing
- event routing
- dispatchers
- state systems

Those concepts will evolve gradually in future levels.

---

# Current Learning Focus

Level 00 focuses ONLY on:

```text
event reception and internal processing
```

using REAL connected ecosystem data.

---

# Environment Setup

## Create Virtual Environment

### Linux

```bash
python -m venv venv
source venv/bin/activate
```

---

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

# Requirements

Current level uses only:

```text
Python standard library
```

No external dependencies required yet.

---

# Current Execution Flow

## Start CommStack Server

Run CommStack multi-client server first.

---

## Start EventFlow Receiver

Run:

```bash
python receiver.py
```

---

## Send Realtime Sensor Events

CommStack forwards events to EventFlow.

---

# Example Realtime Output

```text
[CONNECTED TO COMMSTACK]

[EVENT RECEIVED]
Source: PIR
Event: MOTION_DETECTED

[EVENT RECEIVED]
Source: IR
Event: OBSTACLE_DETECTED
```

---

# Current Repository Relationship

| Repository | Current Role |
|---|---|
| Embedded-Lab | sensor event generation |
| CommStack | event transport |
| EventFlow | internal event processing |

---

# Future Progression

Level 00 prepares the foundation for future levels:

| Future Level | Concept |
|---|---|
| Level 01 | event queues |
| Level 02 | event types and routing |
| Level 03 | worker systems |
| Level 04 | async processing |
| Level 05 | dispatch systems |

---

# Important Philosophy

This level uses:

```text
REAL interconnected realtime events
```

NOT fake simulated data.

That is a core EventFlow philosophy.