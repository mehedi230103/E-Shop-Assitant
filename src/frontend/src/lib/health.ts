export type Liveness = { status: "ok"; service: string };

export function parseLiveness(value: unknown): Liveness {
  if (
    typeof value !== "object" || value === null ||
    !("status" in value) || value.status !== "ok" ||
    !("service" in value) || typeof value.service !== "string" ||
    !value.service.trim()
  ) {
    throw new Error("Invalid liveness response.");
  }
  return { status: "ok", service: value.service };
}
