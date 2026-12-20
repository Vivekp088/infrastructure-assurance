"""Compatibility entry point for assurance.restore."""
if __name__ == "__main__":
    from runpy import run_module

    run_module("assurance.restore", run_name="__main__")
else:
    from assurance.restore import scan, compare, check, Path

    __all__ = ["scan","compare","check","Path"]
