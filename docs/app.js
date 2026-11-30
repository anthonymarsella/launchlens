const MARKS = [
  ["useful", "Useful"],
  ["irrelevant", "Irrelevant"],
  ["already_hired", "Already hired"],
  ["outcome_unknown", "Outcome unknown"],
];
const STORE = "launchlens-marks";

const list = document.querySelector("#list");
const query = document.querySelector("#query");
const resultLine = document.querySelector("#result-line");
let records = [];
let view = "candidates";

function marks() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORE) || "{}");
    return saved && typeof saved === "object" ? saved : {};
  } catch {
    return {};
  }
}

function saveMark(id, label) {
  const saved = marks();
  if (saved[id] === label) delete saved[id];
  else saved[id] = label;
  localStorage.setItem(STORE, JSON.stringify(saved));
  draw();
}

function counts() {
  const tally = { candidates: 0, held: 0, excluded: 0, all: records.length };
  records.forEach((record) => { tally[record.bucket] += 1; });
  Object.entries(tally).forEach(([key, value]) => {
    const node = document.querySelector(`#count-${key}`);
    if (node) node.textContent = String(value);
  });
}

function visible() {
  const needle = query.value.trim().toLowerCase();
  return records.filter((record) => {
    if (view !== "all" && record.bucket !== view) return false;
    if (!needle) return true;
    return [record.address, record.contractor, record.permit, record.description]
      .join(" ")
      .toLowerCase()
      .includes(needle);
  });
}

function card(record, saved) {
  const article = document.createElement("article");
  article.id = `p-${record.id}`;
  const chosen = saved[record.id] || "";
  const quote = record.evidence
    ? `<blockquote>${escapeHtml(record.evidence)}</blockquote><p>${escapeHtml(record.analysis)}</p><p class="meta">Timing: unknown. Buying intent: unknown.</p>`
    : "";
  article.innerHTML = `
    <p class="meta">${escapeHtml(record.issued)} · Permit ${escapeHtml(record.permit)} · ${escapeHtml(record.status)}</p>
    <h2>${escapeHtml(record.address)}</h2>
    <p><b>General contractor:</b> ${escapeHtml(record.contractor)}</p>
    <p class="stage"><b>Milestone:</b> ${escapeHtml(record.milestone)} · <b>Source status:</b> ${escapeHtml(record.source_status)}<br>${escapeHtml(record.stage)}</p>
    <p class="description">${escapeHtml(record.description)}</p>
    ${quote}
    <p class="meta">Reported construction cost: ${escapeHtml(record.cost)}. This is not a cleaning contract value.</p>
    <p><a href="${escapeHtml(record.url)}">Open the City record</a></p>
    <div class="marks"></div>
    <p class="mark-note">${chosen ? "Saved in this browser." : ""}</p>
  `;
  const marksRow = article.querySelector(".marks");
  MARKS.forEach(([key, label]) => {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = label;
    button.setAttribute("aria-pressed", chosen === key ? "true" : "false");
    button.addEventListener("click", () => saveMark(record.id, key));
    marksRow.appendChild(button);
  });
  return article;
}

function escapeHtml(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function draw() {
  const saved = marks();
  const rows = visible();
  list.replaceChildren();
  if (!rows.length) {
    const empty = document.createElement("p");
    empty.className = "empty";
    empty.textContent = "Nothing in this view.";
    list.appendChild(empty);
  } else {
    rows
      .sort((a, b) => b.issued.localeCompare(a.issued) || b.id.localeCompare(a.id))
      .forEach((record) => list.appendChild(card(record, saved)));
  }
  const label = { candidates: "worth a closer look", held: "held", excluded: "screened out", all: "reviewed" }[view];
  resultLine.textContent = `${rows.length} ${label}`;
}

document.querySelectorAll(".views button").forEach((button) => {
  button.addEventListener("click", () => {
    view = button.dataset.view;
    document.querySelectorAll(".views button").forEach((item) => {
      item.setAttribute("aria-selected", item === button ? "true" : "false");
    });
    draw();
  });
});

query.addEventListener("input", draw);

fetch("records.json")
  .then((response) => response.json())
  .then((payload) => {
    records = payload.records;
    counts();
    draw();
  })
  .catch(() => {
    resultLine.textContent = "The record file did not load.";
  });
