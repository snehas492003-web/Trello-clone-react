import { Navigate } from "react-router-dom";
import { getAccessToken } from "../../services/api";

type Props = { children: React.ReactNode };

export function ProtectedRoute({ children }: Props) {
  if (!getAccessToken()) {
    return <Navigate to="/login" replace />;
  }
  return <>{children}</>;
}