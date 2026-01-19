# Quick Start: Push to GitHub

## Step 1: Configure Git (One-time setup)

First, set your Git identity:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

Replace with your actual name and email (the email should match your GitHub account).

## Step 2: Create Initial Commit

```bash
git commit -m "Initial commit: Multi-Agent Text2SQL Chatbot for E-commerce Database"
```

## Step 3: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `text2sql-chatbot` (or your choice)
3. Description: "Multi-Agent Text2SQL Chatbot for E-commerce Database"
4. Choose Public or Private
5. **DO NOT** check "Initialize with README" (we already have one)
6. Click "Create repository"

## Step 4: Connect and Push

After creating the repo, GitHub will show you commands. Run these (replace YOUR_USERNAME):

```bash
# Add remote repository
git remote add origin https://github.com/YOUR_USERNAME/text2sql-chatbot.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

## Done! 🎉

Your repository is now on GitHub. Visit: `https://github.com/YOUR_USERNAME/text2sql-chatbot`

## Need Help?

See `GITHUB_SETUP.md` for detailed instructions and troubleshooting.
