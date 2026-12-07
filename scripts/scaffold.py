from __future__ import annotations


def generate_router(resource: str) -> str:
    cls = resource.capitalize()
    return (
        f"from fastapi import APIRouter\n\n"
        f"router = APIRouter(prefix='/{resource}s', tags=['{resource}s'])\n\n"
        f"@router.get('/')\n"
        f"def list_{resource}s():\n"
        f"    return {{'items': [], 'resource': '{cls}'}}\n"
    )
