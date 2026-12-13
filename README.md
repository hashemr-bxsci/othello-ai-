# Corner Compass

Othello AI in Pygame, running in the browser on GitHub Pages.

**Team:** Barack, Sha, Rehan, Aiden

```
.github/workflows/pages.yml    builds the game and publishes it
corner_compass/
    main.py                    start here (asyncio)
    model.py                   board and rules - Barack
    view.py                    drawing - Sha
    controller.py              input and game loop - Rehan
    agent.py                   minimax bot - Aiden
```

## Put it online

1. On github.com click **New repository**. Name it (say `corner-compass`), keep it **Public**, create it.
2. Upload everything from this folder, including the hidden-looking `.github` folder.
   Easiest way, from a terminal inside this folder:
   ```
   git init
   git add .
   git commit -m "corner compass"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/corner-compass.git
   git push -u origin main
   ```
3. In the repo go to **Settings > Pages**. Under **Build and deployment**, set **Source** to **GitHub Actions**.
4. Open the **Actions** tab. Wait for "Deploy Corner Compass" to get a green check (1-3 minutes).
   If it ran before you did step 3, click it and press **Re-run all jobs**.
5. Your game is at `https://YOUR-USERNAME.github.io/corner-compass/`

The first load downloads the Python runtime, so give it a few seconds, then click the page when it says it is ready.

## Test it on your own computer first

```
python -m pip install pygbag
python -m pygbag corner_compass
```
Then open http://localhost:8000 in your browser.

## Desktop version

```
python -m pip install pygame
cd corner_compass
python main.py
```
