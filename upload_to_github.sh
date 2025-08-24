#!/bin/bash

echo "🎭 StudioLink GitHub Upload Script"
echo "=================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}📋 This script will help you upload StudioLink to GitHub${NC}"
echo ""

# Check if we're in the right directory
if [[ ! -f "studiolink.py" ]]; then
    echo -e "${RED}❌ Error: studiolink.py not found. Please run this from the StudioLink project directory.${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Found studiolink.py - we're in the right directory${NC}"
echo ""

# Prompt for GitHub username
echo -e "${YELLOW}🔹 What's your GitHub username?${NC}"
read -p "GitHub username: " GITHUB_USERNAME

if [[ -z "$GITHUB_USERNAME" ]]; then
    echo -e "${RED}❌ GitHub username is required${NC}"
    exit 1
fi

echo ""
echo -e "${BLUE}🔹 Setting up repository for: https://github.com/$GITHUB_USERNAME/StudioLink${NC}"
echo ""

# Check if remote already exists
if git remote get-url origin >/dev/null 2>&1; then
    echo -e "${YELLOW}⚠️  Remote 'origin' already exists. Removing it...${NC}"
    git remote remove origin
fi

# Add the GitHub remote
echo -e "${BLUE}🔗 Adding GitHub remote...${NC}"
git remote add origin "https://github.com/$GITHUB_USERNAME/StudioLink.git"

# Ensure we're on main branch
echo -e "${BLUE}🌿 Ensuring we're on main branch...${NC}"
git branch -M main

echo ""
echo -e "${GREEN}✅ Setup complete!${NC}"
echo ""
echo -e "${YELLOW}📋 NEXT STEPS:${NC}"
echo ""
echo -e "${BLUE}1.${NC} Create the GitHub repository:"
echo -e "   ${BLUE}→${NC} Go to: ${BLUE}https://github.com/new${NC}"
echo -e "   ${BLUE}→${NC} Repository name: ${GREEN}StudioLink${NC}"
echo -e "   ${BLUE}→${NC} Description: ${GREEN}🎭 Seamlessly bridge LM Studio and OpenWebUI with zero configuration${NC}"
echo -e "   ${BLUE}→${NC} Make it ${GREEN}Public${NC} ✅"
echo -e "   ${BLUE}→${NC} ${RED}Do NOT${NC} initialize with README/license (we have them)"
echo -e "   ${BLUE}→${NC} Click ${GREEN}'Create repository'${NC}"
echo ""
echo -e "${BLUE}2.${NC} Push your code:"
echo -e "   Run: ${GREEN}git push -u origin main${NC}"
echo ""
echo -e "${BLUE}3.${NC} When prompted for credentials:"
echo -e "   ${BLUE}→${NC} Username: ${GREEN}$GITHUB_USERNAME${NC}"
echo -e "   ${BLUE}→${NC} Password: Use a ${YELLOW}Personal Access Token${NC} (not your GitHub password)"
echo ""
echo -e "${YELLOW}💡 Need a Personal Access Token?${NC}"
echo -e "   ${BLUE}→${NC} Go to: ${BLUE}https://github.com/settings/tokens${NC}"
echo -e "   ${BLUE}→${NC} Click 'Generate new token (classic)'"
echo -e "   ${BLUE}→${NC} Select 'repo' scope"
echo -e "   ${BLUE}→${NC} Use the token as your password"
echo ""
echo -e "${GREEN}🚀 After upload, your plugin will be available at:${NC}"
echo -e "   ${BLUE}https://github.com/$GITHUB_USERNAME/StudioLink${NC}"
echo ""
echo -e "${GREEN}📦 Users can install it from:${NC}"
echo -e "   ${BLUE}https://raw.githubusercontent.com/$GITHUB_USERNAME/StudioLink/main/studiolink.py${NC}"
echo ""
echo -e "${YELLOW}📋 Installation: Settings → Admin Settings → Functions → + → Paste URL${NC}"
echo ""
echo -e "${GREEN}🎉 Ready to push? Run: ${YELLOW}git push -u origin main${NC}"
