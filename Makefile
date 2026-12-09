TIRO ?= tiro

.PHONY: check
check: ## validate every example lab with the installed tiro
	@for lab in skills/*/examples/*/lab.md; do $(TIRO) lab validate -f $$lab || exit 1; done
	@for f in .claude-plugin/*.json .mcp.json gemini-extension.json; do python3 -m json.tool $$f > /dev/null || exit 1; done
