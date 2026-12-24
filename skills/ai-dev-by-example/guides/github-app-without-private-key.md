---
title: Use a GitHub App without storing its private key
tool: GitHub
summary: Let a GitHub Actions workflow act as your GitHub App, with no private key saved in secrets.
new: GitHub Apps can now trust a workflow directly, in public preview (December 18, 2026).
doc: https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/workload-federation-in-github-apps
added: 2026-12-24
checked: 2026-12-24
tried: no
---

# GitHub: use a GitHub App without storing its private key

## What it is

A workflow sometimes needs to reach another repository. Many teams use a GitHub App for this. Until now, you had to save the app's private key as a secret and replace it from time to time. If the key leaked, anyone could act as your app.

Now you can tell the app to trust one workflow. When that workflow runs, GitHub gives it a short-lived token. There is no key to store.

## How to start

1. Ask an organization owner to add a **workload federation policy** to the app. They need the repository, the workflow file, the branch and the events, such as `push`.
2. Save the app's client ID as a variable named `APP_CLIENT_ID`.
3. Change your workflow as shown in the first example.

## Real examples

### 1. Remove the key from a workflow you already have

Delete the `private-key` line and add the `id-token: write` permission:

```yaml
jobs:
  my-job:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write
    steps:
      - id: app-token
        uses: actions/create-github-app-token@v3
        with:
          client-id: ${{ vars.APP_CLIENT_ID }}
```

When every workflow has moved, delete the old key from your secrets.

### 2. Open an issue in another repository

After each release, you want a reminder in your docs repository. Install the app on that repository and let it write issues. Then name the repository in the token step and use the token:

```yaml
      - id: app-token
        uses: actions/create-github-app-token@v3
        with:
          client-id: ${{ vars.APP_CLIENT_ID }}
          owner: ${{ github.repository_owner }}
          repositories: docs
      - run: gh issue create --repo "$GITHUB_REPOSITORY_OWNER/docs" --title "Update the docs for the new release" --body "A new version is out."
        env:
          GH_TOKEN: ${{ steps.app-token.outputs.token }}
```

### 3. Give the token less power

The token can do everything the app can do. If this job only reads files, say so:

```yaml
        with:
          client-id: ${{ vars.APP_CLIENT_ID }}
          permission-contents: read
```

## Watch out

- **It is for organizations only.** The app must be private and belong to your organization.
- **One policy covers one workflow file on one branch.** An app can have up to 10 policies.
- **Use `client-id`, not `app-id`.** The older `app-id` input still needs the private key.
- **A 401 error usually means the policy does not match.** Compare the repository, the file and the branch.

## Official docs

- [Workload federation for GitHub Apps](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/workload-federation-in-github-apps)
- [Announcement](https://blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/)
