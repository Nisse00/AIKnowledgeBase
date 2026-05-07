import time


def main() -> None:
    # v1 scaffold worker loop; replace with RQ/Celery consumer next.
    while True:
        print("worker heartbeat: waiting for jobs", flush=True)
        time.sleep(10)


if __name__ == "__main__":
    main()
