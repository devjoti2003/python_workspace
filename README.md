# Python programming env

This is your personal environment to write and learn Python programming. This directory is configured with git (or maybe not), so the commands below explain how to sync to GitHub, and get the directory back in a new system whenever you want. If not, the steps to setup the directory with git is mentioned.

## Directory Structure

Python doesn't need extensive directory structure to make things work. Yeah, it's smart, unlike you. 

- The `README.md` is... oh that's this file! You're a moron if you didn't figure that out.
- The `.py` files are simply put at the root of this directory. They are simply run in a file scope. You can't fuck this up.
- The `/data` directory is where data files are, or should be kept (you wish, idc). Any dataset you work on, you'll keep in this directory and access it in your code, to keep the workspace clean. That is, if you're a good boy.

## Git Sync

After making changes, you will need to sync your work on GitHub to make sure your changes are reflected and available for download later. The following commands explain that.

### Check remote URL

To sync changes to your GitHub Repo, the local git repo needs to know where it's located, i.e. the URL of your GitHub repo. And that's done by remote URLs.

Check if git contains the remote url:

```bash
git remote -v
```

If the remote url is present there, then skip to [next step](#create-a-local-checkpoint-commit).

Now if it isn't present, let's add it:

```bash
git remote add origin https://your_repo_url
```

This will add the remote url with the name `origin`.

### Create a local checkpoint (commit)

To create a git commit, simply run these commands:

```bash
git add .
```

This line adds all changed files to the stage. If it says something with "`CRLF` to `LF`", just run the command again. Yeah, repeating something does give better results here unlike your love life.

Now that changes are staged, run this command to finalize the changes and create a new checkpoint with a message explaining changes:

```bash
git commit -m "A message explaining the new changes"
```

### Uploading checkpoint to Cloud (push)

Now that you have your changes added to a new checkpoint, you'll want to upload the checkpoint to GitHub to automatically reflect your changes online. Simply execute this command:

```bash
git push origin main
```

This pushes your changes in `main` branch to the `origin` remote url. This remote url points to your GitHub repository.

## Setup workspace

In case you switch your system and need your workspace back (coz you're loyal), OR you want to replicate your workspace on some other system, follow these steps.

### Setup directory

Wherever you want to create your workspace, create a folder for it and get inside it. Name it whatever you want, idc. And if you can't even do that you dummy, here it is:

```bash
mkdir code
cd code
```

This will create a directory named `code` and get into it. Now to get the workspace inside this directory, you'll need the GitHub Repo URL (the url of the homepage of the repo).

Once you have that, just run this command:

```bash
git clone https://whatever_url_you_have .
```

This will clone the repository in the current directory. Now it's a good practice to check if the remote URL is setup (refer [Check Remote URL](#check-remote-url))

Now that the directory is set up, let's fetch the latest changes from the remote repository:

```bash
git pull origin main
```

And that's it. The workspace should be set up. To sync changes, refer [Git Sync](#git-sync) again.