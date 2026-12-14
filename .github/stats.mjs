#!/usr/bin/env node
// Rebuilds assets/stats-{dark,light}.svg from GitHub GraphQL.
// Runs in .github/workflows/stats.yml daily, or locally: GITHUB_TOKEN=$(gh auth token) node .github/stats.mjs
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const LOGIN = process.env.STATS_LOGIN || "Joal0816";
const TOKEN = process.env.GITHUB_TOKEN;
if (!TOKEN) throw new Error("GITHUB_TOKEN missing");

const query = `query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount } }
      }
    }
  }
}`;

const res = await fetch("https://api.github.com/graphql", {
  method: "POST",
  headers: { authorization: `bearer ${TOKEN}`, "content-type": "application/json" },
  body: JSON.stringify({ query, variables: { login: LOGIN } }),
});
const json = await res.json();
if (json.errors) throw new Error(JSON.stringify(json.errors));
const cc = json.data.user.contributionsCollection;
const weeks = cc.contributionCalendar.weeks
  .map((w) => w.contributionDays.reduce((s, d) => s + d.contributionCount, 0))
  .slice(-52);
const total = cc.contributionCalendar.totalContributions;

const SANS = "ui-sans-serif,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif";
const MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace";

const themes = {
  dark: {
    ink: "#f5f7fb", body: "#aab2c0", dim: "#5f6779", rule: "rgba(245,247,251,0.10)",
    foil: "#ff8a1e", foilSoft: "rgba(255,138,30,0.16)", cyan: "#67e8f9",
  },
  light: {
    ink: "#0c1017", body: "#495364", dim: "#838b99", rule: "rgba(12,16,23,0.12)",
    foil: "#c2410c", foilSoft: "rgba(194,65,12,0.14)", cyan: "#0e7490",
  },
};

// --- sparkline -------------------------------------------------------------
const x0 = 700, x1 = 1256, yTop = 40, yBase = 124;
const max = Math.max(...weeks, 1);
const pts = weeks.map((v, i) => {
  const x = x0 + (i * (x1 - x0)) / (weeks.length - 1);
  const y = yBase - Math.sqrt(v / max) * (yBase - yTop);  // sqrt keeps the peak from flattening the rest
  return [x, y];
});
const line = pts.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`).join(" ");
const area = `${line} L${x1} ${yBase} L${x0} ${yBase} Z`;
const last = pts[pts.length - 1];

const wrap = (t) => `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="176" viewBox="0 0 1280 176" role="img"
     aria-label="GitHub activity: ${total} contributions, ${cc.totalCommitContributions} commits, ${cc.totalPullRequestContributions} pull requests in the last 12 months.">
  <defs>
    <linearGradient id="fill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="${t.foil}" stop-opacity="0.30"/>
      <stop offset="1" stop-color="${t.foil}" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <line x1="24" y1="6" x2="1256" y2="6" stroke="${t.rule}"/>
  <line x1="24" y1="164" x2="1256" y2="164" stroke="${t.rule}"/>

  <text x="24" y="40" font-family="${MONO}" font-size="9.5" letter-spacing="2.6" fill="${t.dim}">CONTRIBUTIONS</text>
  <text x="22" y="96" font-family="${SANS}" font-size="42" font-weight="700" letter-spacing="-1" fill="${t.ink}">${total.toLocaleString("en-US")}</text>
  <text x="24" y="122" font-family="${MONO}" font-size="11" fill="${t.dim}">last 12 months</text>

  <line x1="238" y1="26" x2="238" y2="128" stroke="${t.rule}"/>
  <text x="262" y="40" font-family="${MONO}" font-size="9.5" letter-spacing="2.6" fill="${t.dim}">COMMITS</text>
  <text x="260" y="96" font-family="${SANS}" font-size="42" font-weight="700" letter-spacing="-1" fill="${t.ink}">${cc.totalCommitContributions.toLocaleString("en-US")}</text>
  <text x="262" y="122" font-family="${MONO}" font-size="11" fill="${t.dim}">in the last year</text>

  <line x1="476" y1="26" x2="476" y2="128" stroke="${t.rule}"/>
  <text x="500" y="40" font-family="${MONO}" font-size="9.5" letter-spacing="2.6" fill="${t.dim}">PULL REQUESTS</text>
  <text x="498" y="96" font-family="${SANS}" font-size="42" font-weight="700" letter-spacing="-1" fill="${t.ink}">${cc.totalPullRequestContributions.toLocaleString("en-US")}</text>
  <text x="500" y="122" font-family="${MONO}" font-size="11" fill="${t.dim}">opened</text>

  <text x="${x0}" y="22" font-family="${MONO}" font-size="9.5" letter-spacing="2.6" fill="${t.dim}">ACTIVITY · 52 WEEKS</text>
  <path d="${area}" fill="url(#fill)"/>
  <path d="${line}" fill="none" stroke="${t.foil}" stroke-width="1.6" stroke-linejoin="round"/>
  <line x1="${x0}" y1="${yBase}" x2="${x1}" y2="${yBase}" stroke="${t.rule}"/>
  <circle cx="${last[0].toFixed(1)}" cy="${last[1].toFixed(1)}" r="3" fill="${t.foil}"/>
  <circle cx="${last[0].toFixed(1)}" cy="${last[1].toFixed(1)}" r="7" fill="none" stroke="${t.foil}" stroke-opacity="0.35"/>

  <text x="${x1}" y="150" text-anchor="end" font-family="${MONO}" font-size="9.5" letter-spacing="2.2" fill="${t.dim}">WEEKLY · PEAK ${max}</text>
</svg>
`;

const out = join(dirname(fileURLToPath(import.meta.url)), "..", "assets");
mkdirSync(out, { recursive: true });
for (const [name, t] of Object.entries(themes)) {
  writeFileSync(join(out, `stats-${name}.svg`), wrap(t));
}
console.log(`stats: ${total} contributions, ${weeks.length} weeks, peak ${max}`);
