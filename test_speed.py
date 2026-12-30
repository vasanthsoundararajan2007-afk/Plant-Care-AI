import time
import importlib

modules = [
    "pages.login",
    "chatbot",
    "pages.dashboard",
    "pages.insights",
    "pages.predict"
]

for module in modules:
    start = time.perf_counter()

    importlib.import_module(module)

    elapsed = time.perf_counter() - start
    print(f"{module}: {elapsed:.2f} seconds")