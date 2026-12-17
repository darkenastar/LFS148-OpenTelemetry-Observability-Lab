# LFS148 - exercise repository


OpenTelemetry Observability & Monitoring Lab
Docker | Python | Flask | OpenTelemetry | Jaeger | Prometheus | PostgreSQL
Project Overview
A hands-on technical project demonstrating application observability through containerized deployment, distributed tracing, performance monitoring, and manual OpenTelemetry instrumentation.
Developed using Linux Foundation LFS148 training exercises, this project involved configuring and troubleshooting a multi-service environment, validating telemetry collection, and testing application functionality.
Project Objectives
Deploy and manage containerized application services.
Explore OpenTelemetry instrumentation.
Visualize distributed application traces.
Verify monitoring targets using Prometheus.
Implement basic tracing, metrics, and logging.
Test and troubleshoot application behavior.
Technical Implementation
Docker Deployment
Successfully deployed an eight-container environment containing:
Python Flask application
Spring Boot backend
Thymeleaf web interface
OpenTelemetry Collector
Jaeger
Prometheus
PostgreSQL
Application load generator
Distributed Tracing
Used Jaeger to examine application execution and service operations.
Verified result: Located 20 application traces and examined a service-operation timeline.
Metrics Monitoring
Accessed Prometheus and executed the up query.
Verified result: A monitoring target returned 1, indicating that it was responding successfully.
Manual Instrumentation
Completed introductory exercises involving:
Trace generation and spans
Application metric exposure
OpenTelemetry logging
Application Testing
Validated the Flask application using automated tests.
Results: 4 tests passed out of 4 executed.
Skills Demonstrated
Container deployment and troubleshooting
Python application development
Observability fundamentals
OpenTelemetry instrumentation
Distributed tracing
Prometheus monitoring
Application testing
Git version control
Project Results
Successfully launched, tested, and safely shut down a containerized observability demonstration.
Verified application traces, monitoring availability, and introductory manual instrumentation exercises.
Project Evidence
Screenshots documenting the implementation:
Docker container deployment
Jaeger trace search results
Distributed trace timeline
Prometheus monitoring results
Flask test results
Attribution
Based on the Linux Foundation's Getting Started with OpenTelemetry (LFS148) training exercises.
Original training repository:
https://github.com/lftraining/LFS148-code
Application changes, troubleshooting, instrumentation exercises, and testing documented in this portfolio demonstrate my hands-on learning and implementation.
Status
Completed: Containerized demonstration, application testing, and introductory tracing, metrics, and logging exercises.
Future enhancements: Additional Collector configuration, telemetry processing, and advanced monitoring dashboards.

