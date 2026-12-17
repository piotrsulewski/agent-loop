import json
from pathlib import Path
import tomllib
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = Path("skills/agent-loop/SKILL.md")
ROLES = ("lab-researcher", "lab-implementer", "lab-reviewer")


def frontmatter(path: Path) -> dict[str, str]:
    opening, metadata, prompt = path.read_text(encoding="utf-8").split("---", 2)
    if opening.strip() or not prompt.strip():
        raise ValueError(f"Invalid metadata or empty instructions in {path}")
    return dict(line.split(": ", 1) for line in metadata.strip().splitlines())


class PackageTests(unittest.TestCase):
    def test_both_harnesses_load_the_same_skill_content(self):
        codex = ROOT / ".agents" / SKILL
        claude = ROOT / ".claude" / SKILL
        self.assertEqual(codex.read_bytes(), claude.read_bytes())
        metadata = frontmatter(codex)
        self.assertEqual(metadata["name"], "agent-loop")
        self.assertTrue(0 < len(metadata["description"]) <= 1024)

    def delegation_sections(self):
        skill = (ROOT / ".agents" / SKILL).read_text(encoding="utf-8")
        delegation = skill.partition("## Native delegation")[2].partition("\n|")[0]
        selection, separator, fallback = delegation.partition("### Fallback procedure")
        self.assertTrue(separator, "Missing fallback procedure")
        procedure, separator, failure = fallback.partition("### Failure handling")
        self.assertTrue(separator, "Missing fallback failure handling")
        return selection, procedure, failure

    def test_fallback_role_sources(self):
        _, procedure, _ = self.delegation_sections()
        self.assertIn(".codex/agents/<role-name>.toml", procedure)
        self.assertIn("developer_instructions", procedure)
        self.assertIn(".claude/agents/<role-name>.md", procedure)
        self.assertIn("frontmatter", procedure)
        self.assertIn("commit", procedure)

    def test_automatic_fallback_and_failure_handling(self):
        selection, steps, failure = self.delegation_sections()
        self.assertRegex(selection, r"automatic\w* [^.]*generic subagent")
        self.assertRegex(selection, r"without [^.]*confirmation")
        self.assertLess(steps.index("tool restrictions"), steps.index("generic subagent"))
        self.assertIn("fresh context", steps)
        self.assertIn("verbatim", steps)
        self.assertIn("reasoning effort", steps)
        self.assertIn("role definition", failure)
        self.assertIn("tool restrictions", failure)
        self.assertRegex(failure, r"wait [^.]*user")
        self.assertRegex(failure.lower(), r"(never|do not) [^.]*retry")
        self.assertRegex(failure.lower(), r"(never|do not) [^.]*simulate")

    def test_each_role_has_a_native_definition_in_both_harnesses(self):
        for role in ROLES:
            with self.subTest(role=role):
                codex_path = ROOT / ".codex" / "agents" / f"{role}.toml"
                claude_path = ROOT / ".claude" / "agents" / f"{role}.md"
                codex = tomllib.loads(codex_path.read_text(encoding="utf-8"))
                claude = frontmatter(claude_path)
                self.assertEqual(codex["name"], role)
                self.assertEqual(claude["name"], role)
                self.assertTrue(codex["description"].strip())
                self.assertTrue(claude["description"].strip())
                self.assertTrue(codex["developer_instructions"].strip())

    def test_claude_reading_roles_only_receive_reading_tools(self):
        allowed = {"Read", "Glob", "Grep", "WebFetch", "WebSearch"}
        for role in ("lab-researcher", "lab-reviewer"):
            with self.subTest(role=role):
                path = ROOT / ".claude" / "agents" / f"{role}.md"
                tools = set(json.loads(frontmatter(path)["tools"]))
                self.assertIn("Read", tools)
                self.assertLessEqual(tools, allowed)


if __name__ == "__main__":
    unittest.main()
