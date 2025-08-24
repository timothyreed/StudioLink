# 🚀 Upload StudioLink to GitHub

## 📋 Step-by-Step Instructions

### 1. Create GitHub Repository

1. **Go to GitHub**: Open [github.com/new](https://github.com/new)
2. **Repository Details**:
   - **Repository name**: `StudioLink`
   - **Description**: `🎭 Seamlessly bridge LM Studio and OpenWebUI with zero configuration`
   - **Visibility**: ✅ **Public** (so others can use it)
   - **Initialize**: ❌ **Do NOT check** any initialization options (README, .gitignore, license)
3. **Click**: "Create repository"

### 2. Copy Repository Commands

After creating the repo, GitHub will show you commands like:
```bash
git remote add origin https://github.com/YOUR_USERNAME/StudioLink.git
git branch -M main
git push -u origin main
```

### 3. Execute Upload Commands

In your terminal (from `/Users/timothyreed/Projects/StudioLink`):

```bash
# Add your GitHub repository as remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/StudioLink.git

# Ensure we're on main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

### 4. Authentication

If prompted for credentials:
- **Username**: Your GitHub username
- **Password**: Use a **Personal Access Token** (not your GitHub password)

#### Creating a Personal Access Token:
1. Go to [GitHub Settings > Developer settings > Personal access tokens](https://github.com/settings/tokens)
2. Click "Generate new token (classic)"
3. Select scopes: `repo` (full control of private repositories)
4. Copy the token and use it as your password

### 5. Verify Success

After pushing, your repository will be available at:
`https://github.com/YOUR_USERNAME/StudioLink`

## 🎯 What Users Will Get

Once uploaded, users can install StudioLink by:

1. **Copy Raw File URL**: 
   `https://raw.githubusercontent.com/YOUR_USERNAME/StudioLink/main/studiolink.py`

2. **Install in OpenWebUI**:
   - Go to Settings → Admin Settings → Functions
   - Click "+" to add new function
   - Paste the raw URL or code
   - Save and enable

## 🌟 Ready Files

Your project includes:
- ✅ `studiolink.py` - Main function code
- ✅ `README.md` - Complete documentation
- ✅ `logo.svg` - Beautiful logo
- ✅ `LICENSE` - MIT license
- ✅ `CONTRIBUTING.md` - Contribution guidelines
- ✅ Git history with proper commits

## 🚨 Troubleshooting

**Authentication Issues**:
- Use Personal Access Token, not password
- Ensure token has `repo` permissions

**Remote Already Exists**:
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/StudioLink.git
```

**Branch Issues**:
```bash
git branch -M main
```

## 🎉 After Upload

1. **Test the Raw URL**: Make sure `https://raw.githubusercontent.com/YOUR_USERNAME/StudioLink/main/studiolink.py` works
2. **Update README**: If needed, update any URLs to point to your repository
3. **Share**: Post in OpenWebUI Discord/community!

Your StudioLink plugin is ready to help the entire OpenWebUI community! 🚀
