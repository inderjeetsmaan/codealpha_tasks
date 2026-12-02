# Publishing this project to GitHub

The December submission form specifically asks for the public repo name **`codealpha_tasks`**.

1. Sign in to GitHub and open <https://github.com/new>.
2. Repository name: `codealpha_tasks`; visibility: **Public**.
3. Create the repository.
4. Upload the **contents** of this project folder, not the ZIP as a single file. Preserve the root README and task directories.
5. Open the repo and check that `task_2_exploratory_data_analysis/` and `task_3_data_visualization/` display their README files.

If Git is available on a computer, from inside `codealpha_tasks/`:

```bash
git init
git branch -M main
git add .
git commit -m "Add CodeAlpha data analytics tasks and reproducible reports"
git remote add origin https://github.com/YOUR_USERNAME/codealpha_tasks.git
git push -u origin main
```

Replace `YOUR_USERNAME` with the linked GitHub username. Do not include tokens or credentials in the repository.
