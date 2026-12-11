# Adding a resource

1. Copy `_template/` to `<category>/<name>/` (categories match the website: skills, prompts, templates, ...). Use lowercase names with hyphens.
2. Put the readable source in the folder. Plain text where possible. Put downloads (zips, `.skill`, PDFs) in `download/`.
3. Fill in the README, including the "reads, writes, never does" block. Add a `VERSION` file.
4. Add a row to the table in the root `README.md` and an entry in `CHANGELOG.md`.
5. Commit, then tag a release: `git tag <name>-v1.0.0 && git push --tags`. On GitHub, create a Release from the tag and attach the files from `download/`.
6. On the website page, link to:
   - the folder, so people can read before they download: `https://github.com/lanasharesnotes/resources/tree/main/<category>/<name>`
   - the latest download, which never changes between versions: `https://github.com/lanasharesnotes/resources/releases/latest/download/<file>` (works while the repo has one latest release per file name; for several resources, link to the tagged release page instead).

## Checklist before publishing
- No secrets, personal data or client names anywhere (search before you push).
- Any script is optional, short, and says whether it uses the network.
- Say what you tested, and what you didn't.
- Footer and licence name are yours.
