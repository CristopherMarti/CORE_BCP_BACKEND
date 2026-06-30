from pydantic import BaseModel

# Lo que envía el Frontend (React)
class LoginRequest(BaseModel):
    matricula: str
    password: str

# Lo que responde el Backend (FastAPI)
class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    usuario: dict