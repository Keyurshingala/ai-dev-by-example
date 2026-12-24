---
title: Read and change drive files without a sandbox
tool: Vercel
summary: Read, upload, and update files in an agent storage drive directly, without keeping a sandbox virtual machine running.
new: The Drives filesystem API and CLI let you access drive files without mounting them in a sandbox (December 23, 2026).
doc: https://vercel.com/docs/drives/files
added: 2026-12-24
checked: 2026-12-24
tried: no
---

# Vercel: read and change drive files without a sandbox

## What it is

AI agents run code inside cloud sandboxes. To keep files across agent runs, you attach a storage drive to the sandbox. Before this update, reading or changing drive files required booting a full sandbox. Now you can read, write, and list drive files directly from your terminal or code. This lets you prepare files before an agent runs, or download results after it finishes.

## How to start

1. Install the latest Vercel CLI: `npm install -g vercel@latest`.
2. Sign in and link your project: run `vercel login` and then `vercel link`.
3. List your drives to find your drive name: `vercel drives ls`.

## Real examples

### 1. Upload input files before an agent runs

You want to seed task instructions and starter files before launching an agent sandbox. Upload the local file with the CLI:

```bash
printf 'Ship the quarterly report\n' > todo.txt
vercel drives files upload workspace-cache /notes/todo.txt --file todo.txt
```

The CLI uploads the file, flushes the drive to save it, and prints the new revision.

### 2. Download results after an agent finishes

The agent completed its task and shut down its sandbox. Download the output report directly to your computer:

```bash
vercel drives files download workspace-cache /notes/report.md
```

The file downloads to your current folder without starting or paying for a sandbox.

### 3. Update files from code with the SDK

Your backend service prepares files before triggering an autonomous agent run. Use the JavaScript SDK to create a folder and save a file:

```typescript
import { Drive } from '@vercel/drives';

const drive = await Drive.get({ name: 'workspace-cache' });
await drive.fs.mkdir('/notes', { recursive: true });
await drive.fs.writeFile('/notes/todo.txt', 'Ship the report\n');
const { revision } = await drive.fs.flush();
console.log(revision);
```

The SDK creates the directory, writes the file, saves the pending changes, and prints the revision ID.

## Watch out

- **One direct write can be up to 3.5 MiB.** To move larger directories or collections, import a tar archive with `vercel drives import` instead.
- **Writes stay pending until you flush the drive.** In the JavaScript SDK or REST API, call `flush()` to save your changes. Unflushed changes can be lost if the drive stops taking writes.
- **You cannot write while a sandbox uses the drive.** A running sandbox that mounts the drive read-write locks it. The filesystem API returns an error until the sandbox detaches the drive.
- **Mounting as a local folder requires Linux.** The `vercel drives mount` command needs FUSE 3 (`fuse3`) on Linux. It does not work on macOS or Windows yet.

## Official docs

- [Read and Write Drive Files](https://vercel.com/docs/drives/files)
- [Vercel Drives Overview](https://vercel.com/docs/drives)
- [Vercel Drives Changelog](https://vercel.com/changelog/vercel-drives-are-now-accessible-without-a-sandbox)
