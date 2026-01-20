# SentinelStream – System Architecture (Week 1–2)

## Overview
SentinelStream is implemented as a single backend service exposing a REST API
for transaction validation and recording. The architecture prioritizes
deterministic behavior, idempotency, and data consistency over architectural
complexity.

For Weeks 1 and 2, the system is intentionally designed as a single service to
ensure rapid development, easier debugging, and reliable integration.

## Components

### Client
The client represents any external system or application that initiates a
transaction request. Each request includes an idempotency key to safely handle
retries caused by network failures or timeouts.

### SentinelStream API
The SentinelStream API is a FastAPI-based backend responsible for:
- Validating incoming transaction requests
- Enforcing idempotency
- Processing transactions
- Generating deterministic responses

This service acts as the central coordinator for all transaction flows.

### Redis
Redis is used for two purposes:
- Storing idempotency keys and corresponding responses
- Caching frequently accessed user or account data to reduce database load

Redis enables low-latency reads and helps the system maintain performance under
high request rates.

### PostgreSQL
PostgreSQL serves as the immutable transaction ledger. Every transaction attempt
is recorded as a new row in the ledger. Records are append-only and are never
updated or deleted, ensuring auditability and data integrity.

## Design Rationale
A single-service architecture was selected for Weeks 1 and 2 to minimize
operational overhead while focusing on correctness, idempotency, and ledger
safety. This foundation allows the system to be extended with additional
intelligence layers in later phases without compromising core reliability.
