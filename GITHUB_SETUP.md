# GitHub Setup Guide

Follow these steps to push your project to GitHub.

## Step 1: Create a GitHub Repository

1. Go to [GitHub.com](https://github.com) and sign in
2. Click the **"+"** icon in the top right corner
3. Select **"New repository"**
4. Fill in the repository details:
   - **Repository name**: `text2sql-chatbot` (or your preferred name)
   - **Description**: "Multi-Agent Text2SQL Chatbot for E-commerce Database"
   - **Visibility**: Choose Public or Private
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
5. Click **"Create repository"**

## Step 2: Connect Local Repository to GitHub

After creating the repository, GitHub will show you commands. Use these commands in your terminal:

### Option A: If you haven't created the repository yet (recommended)

```bash
# Add the remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/text2sql-chatbot.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

### Option B: If repository already exists

```bash
# Add the remote repository
git remote add origin https://github.com/YOUR_USERNAME/text2sql-chatbot.git

# Push to GitHub
git push -u origin main
```

## Step 3: Verify

1. Go to your GitHub repository page
2. You should see all your files there
3. The README.md will be displayed on the repository homepage

## Additional Steps (Optional)

### Add a License

If you want to add a license:

```bash
# Create LICENSE file (MIT License example)
# Or download from GitHub when creating the repo
git add LICENSE
git commit -m "Add MIT license"
git push
```

### Update README with Badges

You can add badges to your README.md:

```markdown
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
```

### Set up GitHub Actions (Optional)

Create `.github/workflows/ci.yml` for automated testing:

```yaml
name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      - name: Run tests
        run: |
          python setup_database.py
```

## Troubleshooting

### Authentication Issues

If you get authentication errors:

1. **Use Personal Access Token**:
   - Go to GitHub Settings > Developer settings > Personal access tokens
   - Generate a new token with `repo` permissions
   - Use the token as password when pushing

2. **Use SSH instead**:
   ```bash
   # Change remote URL to SSH
   git remote set-url origin git@github.com:YOUR_USERNAME/text2sql-chatbot.git
   ```

### Branch Name Issues

If you're on `master` branch and GitHub expects `main`:

```bash
git branch -M main
git push -u origin main
```

## Next Steps

1. **Add topics/tags** to your repository on GitHub for better discoverability
2. **Create releases** when you have stable versions
3. **Add collaborators** if working with a team
4. **Enable GitHub Pages** if you want to host documentation
5. **Set up branch protection** for the main branch

## Quick Reference Commands

```bash
# Check status
git status

# Add changes
git add .

# Commit changes
git commit -m "Your commit message"

# Push to GitHub
git push

# Pull latest changes
git pull

# View remote
git remote -v
```
