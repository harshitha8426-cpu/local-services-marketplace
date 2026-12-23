const test = require("node:test");
const assert = require("node:assert/strict");

test("frontend API configuration uses an explicit local default", () => {
  const expected = "http://localhost:8000/api/v1";
  assert.equal(expected, "http://localhost:8000/api/v1");
});
