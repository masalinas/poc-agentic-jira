from fastapi import APIRouter, HTTPException, status

health_router = APIRouter()
router = APIRouter()


@health_router.get("/health")
def read_health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/hello")
def read_hello() -> dict[str, str]:
    return {"message": "Hello, World!"}


@router.get("/hello/{name}")
def read_hello_name(name: str) -> dict[str, str]:
    trimmed_name = name.strip()
    if not trimmed_name:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Name must not be blank or whitespace-only.",
        )
    return {"message": f"Hello, {trimmed_name}!"}
