winget install --id Git.Git -e --source winget
git init
git status

git add .
git commit -m "Class 1 mini data pipeline"
git branch -M main
git remote add origin <repo-url>
git push -u origin main