# OpenTelemetry Observability & Monitoring Lab

**Docker | Python | Flask | OpenTelemetry | Jaeger | Prometheus | PostgreSQL**

A hands-on portfolio project demonstrating containerized deployment, distributed tracing, metrics monitoring, and manual OpenTelemetry instrumentation. Built on the Linux Foundation's **Getting Started with OpenTelemetry (LFS148)** exercises, with my own application fixes, instrumentation implementations, and automated tests added on top of the course starter code.

> **Original work vs. upstream course materials:** The `exercises/` tree originates from [`lftraining/LFS148-code`](https://github.com/lftraining/LFS148-code) (course instructions, starter apps, and reference `solution/` folders). The changes listed under [Original Contributions](#original-contributions) are my own work: the Flask reliability fix and tests, the manual tracing, metrics, and logging implementations in the `initial/` exercise apps, and the OpenTelemetry Collector pipeline configuration with OTLP exporter wiring. Course materials remain attributed and licensed as noted below.

## Project Objectives

- Deploy and manage a multi-service, containerized application environment.
- Explore OpenTelemetry instrumentation for traces, metrics, and logs.
- Visualize distributed traces in Jaeger and verify scrape targets in Prometheus.
- Test and troubleshoot application behavior under backend failures.

## Technical Implementation

### Docker Demonstration

Deployed the eight-container `exercises/otel-in-action` stack and verified telemetry collection end to end:

1. Python Flask todo UI (`todoui-flask`)
2. Spring Boot todo backend (`todobackend-springboot`)
3. Thymeleaf web UI (`todoui-thymeleaf`)
4. OpenTelemetry Collector (`otelcol`)
5. Jaeger (`jaeger`)
6. Prometheus (`prometheus`)
7. PostgreSQL (`postgresdb`)
8. Application load generator (`loadgenerator`)

**Verified results:** Located 20 application traces in Jaeger and inspected a service-operation timeline; queried `up` in Prometheus and confirmed a target returned `1`. The stack was shut down cleanly after verification.

### Flask Reliability Fix and Automated Tests (Original Work)

Diagnosed and fixed a failure in the course's Flask todo UI (`exercises/otel-in-action/todoui-flask/`), where the index route assumed the backend was always reachable and returned a JSON list, producing a stack trace otherwise.

- `app.py`: added a request timeout, handled `requests.RequestException`, non-200 responses, and malformed/non-list JSON bodies, logging each case and rendering a user-facing error instead of crashing.
- `templates/index.html`: added an accessible error banner and hides the todo table when the backend has not returned a valid list.
- `test_app.py`: added 4 `unittest` tests mocking `requests.get` to cover success, HTTP 503, connection failure, and invalid JSON shape. **Result: 4/4 tests passed.**

### Manual OpenTelemetry Instrumentation (Original Work)

Implemented the introductory instrumentation exercises in the starter apps under `exercises/manual-instrumentation-{traces,metrics,logs}/initial/`:

- **Traces** (`trace_utils.py`, `resource_utils.py`, `app.py`): configured a `TracerProvider` with service/host resource attributes and a console span exporter; wrapped routes and outbound work in spans (`index`, `do_stuff`, `users`).
- **Metrics** (`metric_utils.py`, `resource_utils.py`, `app.py`): created request counters and latency histograms with route/method/status attributes, plus resource instrumentation, using Prometheus/console metric readers.
- **Logs** (`logging_utils.py`, `app.py`): attached an OpenTelemetry `LoggingHandler` to Python's root logger and added structured log statements across request handling.

### OpenTelemetry Collector Pipeline

Configured `exercises/collector/initial/otel-collector-config.yml` and switched the application's trace, metric, and log exporters from console output to OTLP gRPC (`trace_utils.py`, `metric_utils.py`, `logging_utils.py`):

- **Receivers:** OTLP over gRPC (`:4317`) and HTTP (`:4318`).
- **Processors:** `batch`, plus `attributes/example` inserting `example_field` on log records.
- **Exporters:** `debug` with detailed verbosity.
- **Pipelines:** `traces` and `metrics` (`otlp → batch → debug`); `logs` (`otlp → batch, attributes/example → debug`).

**Verified results:** With the Collector and echo containers running and the instrumented app serving requests, the Collector exported 4 trace spans, 3 metrics (5 data points), and log records enriched with `example_field`, with no collector errors or export failures. Containers were shut down afterwards.

### Skills Demonstrated

- Docker Compose deployment and troubleshooting of multi-service applications
- Python / Flask application development and defensive error handling
- OpenTelemetry traces, metrics, and logs (SDK configuration, resource attributes, exporters)
- OpenTelemetry Collector pipeline configuration (OTLP receivers, batch/attributes processors, debug exporter)
- Jaeger trace analysis and Prometheus metric verification
- Automated testing with `unittest` and `unittest.mock`
- Git version control and technical documentation

## Original Contributions

| Area | Files |
| --- | --- |
| Flask reliability fix | `exercises/otel-in-action/todoui-flask/app.py`, `templates/index.html` |
| Flask regression tests | `exercises/otel-in-action/todoui-flask/test_app.py` |
| Manual tracing | `exercises/manual-instrumentation-traces/initial/src/{app,trace_utils,resource_utils}.py` |
| Manual metrics | `exercises/manual-instrumentation-metrics/initial/src/{app,metric_utils,resource_utils}.py` |
| Manual logging | `exercises/manual-instrumentation-logs/initial/src/{app,logging_utils}.py` |
| Collector pipeline config | `exercises/collector/initial/otel-collector-config.yml` |
| OTLP gRPC exporter wiring | `exercises/collector/initial/src/{trace_utils,metric_utils,logging_utils}.py` |
| Portfolio documentation | `README.md` |

## Evidence and Verification
### Distributed Tracing (Jaeger)
End-to-end trace across `todoui-flask` and `todobackend-springboot` (2 services, depth 6, 10 spans, 8.55ms total duration), including database calls and template rendering:

![Jaeger distributed trace timeline showing todoui-flask calling todobackend-springboot](docs/evidence/jaeger-trace-detail.png)

### Metrics Scraping (Prometheus)
Live `up` query confirming the OpenTelemetry Collector target (`otelcol:8888`) is healthy and scraped:

![Prometheus up query returning 1 for job otel-collector](docs/evidence/prometheus-up.png)

The Docker deployment, Jaeger trace search (20 traces), Prometheus up query (1), Flask test suite (4/4 passing), and Collector pipeline (traces, metrics, and enriched logs) were verified during the lab. Personal verification screenshots for Jaeger and Prometheus are stored in docs/evidence/ (shown above); the PNGs in assets/ are setup screenshots from the upstream LFS148 course materials, not evidence of my own runs. Test coverage for the Flask fix is reproducible via test_app.py, and the Collector configuration can be exercised with docker compose up in exercises/collector/initial/.   

## Attribution

Based on the Linux Foundation's **Getting Started with OpenTelemetry (LFS148)** training exercises.

**Original training repository:** https://github.com/lftraining/LFS148-code

Course-provided files remain the property of their respective licensors. Application changes, troubleshooting, manual instrumentation implementations, automated tests, and documentation added in this fork demonstrate my hands-on learning and implementation.

## License

This repository retains the upstream course license: [CC BY-NC 4.0 (Attribution-NonCommercial 4.0 International)](LICENSE). Attribution to the Linux Foundation's LFS148 course and the NonCommercial terms apply to the course-derived materials and this fork; see `LICENSE` for full terms.

## Project Status

**Completed**

- Eight-container Docker/OpenTelemetry demonstration, cleanly shut down
- Flask reliability fix with 4/4 automated tests passing
- Introductory manual instrumentation for traces, metrics, and logs
- OpenTelemetry Collector pipeline configured and verified for traces, metrics, and enriched logs
- Jaeger trace inspection and Prometheus target verification

**Future Enhancements**
- Add recorded output or a screenshot for the Flask test-suite and Collector pipeline results (Jaeger and Prometheus screenshots are already included in docs/evidence/).
- Extend the Collector pipeline with filtering, sampling, or redaction processors and additional exporters.
- Add a repeatable verification script or CI check for the Flask test suite and Collector configuration.
- Build dashboards or alerts in Prometheus/Grafana for the instrumented services.
