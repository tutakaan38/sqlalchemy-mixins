from typing import List, Optional

from sqlalchemy.orm import Query
from sqlalchemy.orm.strategy_options import Load

from sqlalchemy_mixins.session import SessionMixin


JOINED: str
SUBQUERY: str


def eager_expr(schema: dict, model_class: Optional[type] = ...) -> List[Load]: ...

def _flatten_schema(schema: dict) -> dict: ...

def _eager_expr_from_flat_schema(flat_schema: dict, model_class: Optional[type] = ...) -> List[Load]: ...


class EagerLoadMixin(SessionMixin):

    @classmethod
    def with_(cls, schema: dict) -> Query: ...

    @classmethod
    def with_joined(cls, *paths: List[str]) -> Query: ...

    @classmethod
    def with_subquery(cls, *paths: List[str]) -> Query: ...