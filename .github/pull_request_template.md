### Related

<!-- Issues or PRs this relates to, e.g. "Fixes #123". Write "none" if there are none. -->

### Why

<!-- The problem this solves or the need it addresses. -->

### What

<!-- What changes, from the user's point of view first. Mention anything reviewers should look at closely. -->

### Tests

<!-- How this was tested: new or updated tests, and any manual checks (include commands, screenshots for viewer changes). -->

### Checklist

- [ ] `poetry run just lint` passes (black, isort, and mypy)
- [ ] `poetry run just test` passes, with tests added/updated as needed
- [ ] `CHANGELOG.md` updated
- [ ] Examples added/updated, if needed
- [ ] Documentation added/updated, if needed:
    - [ ] docs build with no error (`poetry run just docs-build`)
