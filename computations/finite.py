"""Run both sets of exact checks in their own namespaces."""
import runpy

if __name__ == "__main__":
    runpy.run_module("polynomials", run_name="__main__")
    runpy.run_module("scalar_checks", run_name="__main__")
