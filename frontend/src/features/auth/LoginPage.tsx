import { useState, type SubmitEventHandler } from "react";
import { Link, useNavigate } from "react-router-dom";
import { setAccessToken } from "../../services/api";
import { loginRequest } from "./authApi";

export function LoginPage() {
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);

  const handleSubmit: SubmitEventHandler<HTMLFormElement> = async (e) => {
    e.preventDefault();
    setError(null);
    try {
      const data = await loginRequest(email, password);
      setAccessToken(data.access_token);
      navigate("/", { replace: true });
    } catch (err) {
      setError(err instanceof Error ? err.message : "Login failed");
    }
  };

  return (
    <div className="mx-auto flex min-h-screen max-w-sm flex-col justify-center gap-4 p-6">
      <h1 className="text-xl font-semibold">Log in</h1>
      <form onSubmit={handleSubmit} className="flex flex-col gap-3">
        <input
          className="rounded border border-slate-600 bg-slate-900 px-3 py-2 text-slate-100"
          type="email"
          autoComplete="email"
          placeholder="Email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          required
        />
        <input
          className="rounded border border-slate-600 bg-slate-900 px-3 py-2 text-slate-100"
          type="password"
          autoComplete="current-password"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
        />
        {error && <p className="text-sm text-red-400">{error}</p>}
        <button
          type="submit"
          className="rounded bg-indigo-600 px-3 py-2 font-medium text-white hover:bg-indigo-500"
        >
          Log in
        </button>
      </form>
      <p className="text-sm text-slate-400">
        No account? <Link className="text-indigo-400 underline" to="/signup">Sign up</Link>
      </p>
    </div>
  );
}