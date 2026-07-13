"""Deterministic data-warehouse chat agent.

The package answers natural-language questions over a Postgres/Redshift
warehouse. The only non-deterministic step is a router that maps a question to
one of a fixed registry of pre-approved, parameterized SQL templates; every step
after that (parameter validation, SQL binding, execution, formatting) is
deterministic code. The LLM never writes SQL.
"""

__all__ = ["__version__"]

__version__ = "0.1.0"
