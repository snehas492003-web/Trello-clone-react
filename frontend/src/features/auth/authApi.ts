import { apiFetch } from "../../services/api";

export type TokenResponse = {
  access_token: string;
  token_type: string;
};

export type UserRead = {
  id: number;
  email: string;
};

export async function loginRequest(email: string, password: string) {
  return apiFetch<TokenResponse>("/auth/login", {
    method: "POST",
    body: JSON.stringify({ email, password }),
  });
}

export async function signupRequest(email: string, password: string) {
  return apiFetch<UserRead>("/auth/signup", {
    method: "POST",
    body: JSON.stringify({ email, password }),
  });
}