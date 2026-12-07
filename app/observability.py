"""Tracing and latency metrics. Logs go to CloudWatch when deployed on AWS."""
import functools
import json
import logging
import time

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("observability")


def trace(name):
    def wrap(fn):
        @functools.wraps(fn)
        def inner(*args, **kwargs):
            start = time.time()
            status = "ok"
            try:
                return fn(*args, **kwargs)
            except Exception:
                status = "error"
                raise
            finally:
                log.info(json.dumps({"span": name, "status": status,
                                     "latency_ms": round((time.time() - start) * 1000)}))
        return inner
    return wrap
