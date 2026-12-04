# Mansi Vasani: portfolio website

Plain HTML, CSS and JavaScript. No framework and no build step needed to deploy.

## Preview locally
    python3 -m http.server 8000      # then open http://localhost:8000

## Deploy free on Vercel
Option A (GitHub): push this folder to a new repository, then on vercel.com choose
Add New > Project, import it, set Framework Preset to "Other", leave build settings empty, Deploy.

Option B (terminal):  npm i -g vercel   then run   vercel --prod   inside this folder.

## Before you publish
1. Check every project description and add your role, process and outcome (they show as dashed boxes).
   Set SHOW_PLACEHOLDERS = False in tools/content.py to hide the boxes until they are ready.
2. Set SITE_URL in tools/content.py after your first deploy to add canonical links, share image and sitemap.
3. The downloadable resume (assets/Mansi-Vasani-Resume.pdf) includes your phone number. Replace the file to update it.

## Editing
Edit text in tools/content.py (or tools/build.py for section copy), then run:  python3 tools/build.py
The build overwrites index.html and projects/*.html, so don't mix it with hand edits to those files.
Styles: css/style.css. Behaviour: js/main.js.

## Project images
Each project uses assets/mockups/<project>.webp (1448x1086, 4:3) and a smaller <project>-760.webp.
To change one, replace both files, keeping the names and the 4:3 shape.

The Mobile App UI and SaaS & Dashboard UI cards are set in APPS in tools/content.py (Figma link, text and
image name). Their images follow the same rule: mobile-app-ui and saas-dashboard-ui, .webp and -760.webp.
