import { useNavigate } from "react-router-dom";
import { clearAccessToken } from "../../services/api";

export function BoardsHome() {
  const navigate = useNavigate();

  function handleLogout() {
    clearAccessToken();
    navigate("/login", { replace: true });
  }

  return (
    <div className="min-h-screen bg-slate-950 p-6 text-slate-100">
      <header className="mx-auto flex max-w-3xl items-center justify-between">
        <h1 className="text-xl font-semibold">Boards</h1>
        <button
          type="button"
          onClick={handleLogout}
          className="rounded border border-slate-600 px-3 py-1.5 text-sm hover:bg-slate-800"
        >
          Log out
        </button>
      </header>
      <p className="mx-auto mt-8 max-w-3xl text-slate-400">
        Your board list will go here (next step: fetch from{" "}
        <code className="text-slate-300">GET /boards</code>).
      </p>
    </div>
  );
}
