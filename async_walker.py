import asyncio
import sys
import threading
import traceback
import json


def get_async_stack():
    """Capture active asyncio task await chains."""
    results = []

    try:
        loop = asyncio.get_running_loop()

        for task in asyncio.all_tasks(loop):
            frames = []
            coroutine = task.get_coro()

            while coroutine:
                frame = getattr(coroutine, "cr_frame", None)

                if frame:
                    frames.append({
                        "function": frame.f_code.co_name,
                        "file": frame.f_code.co_filename,
                        "line": frame.f_lineno
                    })

                coroutine = getattr(coroutine, "cr_await", None)

            results.append({
                "task": task.get_name(),
                "status": "done" if task.done() else "running",
                "await_chain": frames
            })

    except RuntimeError:
        pass

    return results


def get_thread_stack():
    """Capture active OS thread stack traces."""
    results = []
    frames = sys._current_frames()

    for thread in threading.enumerate():
        frame = frames.get(thread.ident)

        if frame:
            results.append({
                "thread": thread.name,
                "stack": traceback.format_stack(frame)
            })

    return results


def collect_stacks():
    return {
        "async_tasks": get_async_stack(),
        "threads": get_thread_stack()
    }


async def main():
    print("===== TACHYONPULSE WEEK 2 =====")

    results = collect_stacks()

    print(json.dumps(results, indent=4))
    print("\nWeek 2 stack collection completed!")


if __name__ == "__main__":
    asyncio.run(main())