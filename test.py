from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter

exporter = OTLPMetricExporter(
    endpoint="https://ingest.us1.signalfx.com/v2/otlp/v1/metrics",
    headers={"X-SF-Token": "bBewiz5tKVSpQEKFKt67GQ"}
)

print(exporter._endpoint)