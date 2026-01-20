# SentinelStream – Software Requirements Specification (Week 1–2)

Version: 1.0 
Scope: Week 1 and Week 2 implementation only

## 1. Introduction

SentinelStream is a backend transaction validation service designed to process
high-frequency financial transactions in real time. The system acts as an
intermediate validation layer between a client-facing payment request and the
bank’s internal ledger.

For Weeks 1 and 2, the focus is on correctness, reliability, and performance of
the core transaction pipeline, excluding intelligence layers such as machine
learning or rule-based fraud detection.

This phased approach ensures a stable and verifiable foundation before
introducing advanced fraud detection logic in later stages.


## 2. Problem Statement

Financial transaction systems must handle high request volumes while ensuring
data consistency, preventing duplicate processing, and maintaining low
response latency. Network retries, client failures, or timeouts can result in
duplicate transaction requests, leading to incorrect double charges if not
handled correctly.

SentinelStream addresses this problem by providing a deterministic, idempotent,
and low-latency transaction validation and recording service.

## 3. Scope

### 3.1 In Scope (Week 1–2)

- Single FastAPI-based backend service
- REST API to submit financial transactions
- Idempotency mechanism to prevent duplicate processing
- PostgreSQL-based immutable transaction ledger
- Redis-based caching and idempotency storage
- Local load testing to validate throughput and latency
- Transaction processing limited to validation and recording, not actual fund settlement


### 3.2 Out of Scope

- Machine learning-based fraud detection
- Dynamic rule engine
- External payment gateway integration
- UI dashboards
- Distributed streaming systems (Kafka, Flink)

## 4. System Actors

- Client Application: Sends transaction requests to SentinelStream.
- SentinelStream API: Validates, processes, and records transactions.
- PostgreSQL Database: Stores immutable transaction records.
- Redis Cache: Stores idempotency keys and frequently accessed user data.



## 5. Functional Requirements

FR-1: The system shall accept transaction requests via a REST API endpoint.

FR-2: The system shall validate incoming transaction payloads for correctness.

FR-3: The system shall prevent duplicate transaction processing using an
idempotency key provided by the client.

FR-4: The system shall record every transaction attempt in an append-only
ledger.

FR-5: The system shall return a deterministic response for repeated requests
with the same idempotency key.

FR-6: The system shall return appropriate error responses for invalid or
malformed transaction requests.



## 6. Non-Functional Requirements

NFR-1: The system shall respond to transaction requests within 200 milliseconds
under normal operating conditions.

NFR-2: The system shall support at least 100 requests per second in a local development
environment.

NFR-3: The system shall ensure data consistency and prevent double charging.

NFR-4: The transaction ledger shall be immutable after insertion.

NFR-5: The system shall log all transaction processing outcomes for audit
purposes.

## 7. Assumptions and Constraints

- The system operates in a single-region environment.
- All services run on local or single-node infrastructure.
- Authentication and authorization are out of scope.
- Currency conversion is not handled by the system.


## 8. High-Level Workflow

1. Client sends a transaction request with an idempotency key.
2. SentinelStream checks for existing idempotency records.
3. If the request is a duplicate, the stored response is returned.
4. If the request is new, the transaction is validated and recorded.
5. The response is stored and returned to the client.















