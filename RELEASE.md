# Release process

1. Commit a version bump
   - release candidate: `uv version --bump rc`
   - final release: `uv version --bump stable`
   - patch release (from a final version): `uv version --bump patch`
   - finalize `CHANGELOG.md` (must be clean as it is included in the release docs)
     - `git log <last tag>..HEAD --pretty=format:"%s"`
2. Check CI ok
3. Tag the commit with `X.Y.Z[aW]` (e.g. `1.2.0a1`) and push tag to `origin`
4. Edit & publish GH release
5. Check PyPI is ok
6. Commit a version bump
   - `uv version --bump minor --bump alpha`
   - template for next release in `CHANGELOG.md`
   - link to annotated release notes (if any)
