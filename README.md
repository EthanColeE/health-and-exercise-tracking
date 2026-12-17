# HEAT

**H**ealth, **E**xercise, **A**nd **T**racking: a personal fitness dashboard that pulls your data from Strava (and optionally Apple Health) and shows it in a dark-mode-first web app.

![HEAT landing page](docs/images/landing-hero.png)

## What's inside

- **Dashboard**: key metrics and long-term trends, from single weeks to multiple years
- **Activities**: drill into a single activity to see its route map, pace and heart rate overlays, splits and heart rate zones
- **Gear**: your Strava gear, with product photos fetched automatically
- **Trophies**: Strava achievements (PRs, segments) plus your own custom milestones
- **Insights & Coach**: training insights and an AI training coach powered by the Claude API (optional)
- **Health**: import an Apple Health `export.zip` to bring in health metrics

## Screenshots

<table>
  <tr>
    <td width="50%"><b>Insights</b>: best efforts progression and a race predictor<br><br><img src="docs/images/insights.png" alt="Insights view"></td>
    <td width="50%"><b>Activity detail</b>: pace-colored route replay, splits, heart rate zones, pace &amp; HR drift, elevation<br><br><img src="docs/images/activity-detail.png" alt="Activity detail view"></td>
  </tr>
  <tr>
    <td width="50%"><b>Gear</b>: active and retired shoes, with mileage and product photos<br><br><img src="docs/images/gear.png" alt="Gear view"></td>
    <td width="50%"><b>Trophy Case</b>: personal records, milestones and an achievement timeline<br><br><img src="docs/images/trophies.png" alt="Trophy Case view"></td>
  </tr>
</table>

## Repo layout

```
backend/          FastAPI app (Python 3.13, SQLModel + SQLite)
  app/routers/    API endpoints (auth, sync, dashboard, gear, trophies, coach, ...)
  app/services/   Strava OAuth, API client and sync logic
  tests/          pytest suite
frontend/         React 19 + TypeScript + Vite + Tailwind (Recharts, Leaflet)
Dockerfile        Multi-stage build: builds the frontend, then serves it from the backend
docker-compose.yml
.github/workflows CI: backend tests + frontend build
```

In Docker, a single container serves both the API and the built frontend on port **8080**.

## Running with Docker

### 1. Create a Strava API app

Go to https://www.strava.com/settings/api and create an app. Set the **Authorization Callback Domain** to `localhost`.

### 2. Set up your `.env`

```bash
cp .env.example .env
```

Then fill it in:

```env
STRAVA_CLIENT_ID=your_client_id
STRAVA_CLIENT_SECRET=your_client_secret
STRAVA_REDIRECT_URI=http://localhost:8080/auth/callback

# Optional: turns on the AI coach
ANTHROPIC_API_KEY=your_anthropic_key
```

> In Docker the app runs on port 8080, so set the redirect URI to port `8080`, not the `8000` default in `.env.example`. You don't need to set `DATABASE_URL`, because docker-compose sets it for you.

### 3. Build and start

```bash
docker compose up --build
```

Open http://localhost:8080 and connect your Strava account.

Your data is stored in SQLite at `./data/stravviz.db`, which is mounted into the container, so it survives restarts and rebuilds.

### Handy commands

```bash
docker compose up -d --build   # run in the background
docker compose logs -f         # follow the logs
docker compose down            # stop
```

## Local development (without Docker)

```bash
# Backend (http://localhost:8000)
cd backend
uv sync --extra dev
uv run uvicorn app.main:app --reload --port 8000

# Frontend (separate terminal)
cd frontend
npm install
npm run dev
```

Run the tests with `cd backend && uv run pytest`.
