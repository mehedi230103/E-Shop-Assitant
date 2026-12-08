import test from "node:test";
import assert from "node:assert/strict";
import { resolveApiOrigin } from "../../src/frontend/config/api-origin.ts";
import { parseLiveness } from "../../src/frontend/src/lib/health.ts";

test("API origin defaults to local backend", () => {
  assert.equal(resolveApiOrigin(undefined), "http://127.0.0.1:8000");
});
test("API origin accepts explicit HTTP(S) origins", () => {
  assert.equal(resolveApiOrigin(" https://api.example.org/ "), "https://api.example.org");
  assert.equal(resolveApiOrigin("http://localhost:8765"), "http://localhost:8765");
});
for (const value of ["ftp://example.org", "https://user:pass@example.org", "https://example.org/api", "https://example.org/?token=secret", "https://example.org/#hash", "bad-url"]) {
  test(`API origin rejects unsafe destination: ${value}`, () => assert.throws(() => resolveApiOrigin(value)));
}
test("liveness parser accepts the API contract", () => {
  assert.deepEqual(parseLiveness({status: "ok", service: "SmartStock API"}), {status: "ok", service: "SmartStock API"});
});
test("liveness parser rejects errors and incomplete responses", () => {
  for (const value of [null, [], {}, {status: "error", service: "API"}, {status: "ok", service: " "}, {status: "ok", service: 1}]) {
    assert.throws(() => parseLiveness(value));
  }
});
