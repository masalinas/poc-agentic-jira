# Hello API Specification

## Purpose

Defines the HTTP API behavior for health checking and versioned greeting endpoints, including default greetings, parameterized greetings, and input validation.

## ADDED Requirements

### Requirement: Root health check endpoint
The API SHALL expose a `GET /health` endpoint at the root path that reports service availability without requiring an API version prefix.

#### Scenario: Service is healthy
- **WHEN** a client sends `GET /health`
- **THEN** the API responds with HTTP status `200` and JSON body `{"status": "ok"}`

### Requirement: Versioned default greeting endpoint
The API SHALL expose a `GET /api/v1/hello` endpoint that returns a default greeting payload.

#### Scenario: Default greeting request
- **WHEN** a client sends `GET /api/v1/hello`
- **THEN** the API responds with HTTP status `200` and JSON body `{"message": "Hello, World!"}`

### Requirement: Versioned parameterized greeting endpoint
The API SHALL expose a `GET /api/v1/hello/{name}` endpoint that returns a personalized greeting using the trimmed `name` path parameter.

#### Scenario: Valid name provided
- **WHEN** a client sends `GET /api/v1/hello/Alice`
- **THEN** the API responds with HTTP status `200` and JSON body `{"message": "Hello, Alice!"}`

#### Scenario: Name with surrounding whitespace provided
- **WHEN** a client sends `GET /api/v1/hello/%20Alice%20`
- **THEN** the API responds with HTTP status `200` and JSON body `{"message": "Hello, Alice!"}`

#### Scenario: Blank or whitespace-only name rejected
- **WHEN** a client sends `GET /api/v1/hello/%20%20%20`
- **THEN** the API responds with HTTP status `422`
