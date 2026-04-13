from pydantic import BaseModel, ConfigDict, EmailStr, Field


# App hashes with SHA-256 then bcrypt (see app.core.security); cap length for sane API limits.
_PASSWORD_MAX_LEN = 128


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=_PASSWORD_MAX_LEN)


class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=_PASSWORD_MAX_LEN)


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str