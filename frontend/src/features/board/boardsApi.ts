import { apiFetch } from "../../services/api";
import type { BoardRead } from "./boardTypes";

export function fetchBoards() {
  return apiFetch<BoardRead[]>("/boards");
}