html_content = r'''<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
  <title>AMRAP Functional League</title>
  <script src="https://telegram.org/js/telegram-web-app.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Unbounded:wght@600;700;800;900&display=swap" rel="stylesheet">
  <style>
    :root {
      --lime: #BBEF3C;
      --lime-dim: rgba(187, 239, 60, 0.14);
      --blue: #4FA8FF;
      --dark-bg: #071429;
      --card-bg: #0d1f3c;
      --card-bg-2: #0a182f;
      --input-bg: #050f20;
      --white: #ffffff;
      --muted: rgba(255, 255, 255, 0.62);
      --border: rgba(255, 255, 255, 0.1);
      --danger: #ff7676;
      --nav-height: 68px;
    }

    * {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
    }

    html, body {
      margin: 0;
      padding: 0;
      background-color: var(--dark-bg);
      color: var(--white);
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      min-height: 100vh;
      overflow-x: hidden;
    }

    body {
      padding-bottom: calc(var(--nav-height) + env(safe-area-inset-bottom, 0px) + 16px);
    }

    /* ================= HEADER ================= */
    .app-header {
      position: sticky;
      top: 0;
      z-index: 50;
      background: rgba(7, 20, 41, 0.92);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
      padding: 12px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .brand-mark {
      width: 32px;
      height: 32px;
      border-radius: 8px;
      background: var(--lime);
      color: var(--dark-bg);
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: 'Unbounded', sans-serif;
      font-weight: 900;
      font-size: 13px;
      letter-spacing: -0.5px;
      flex-shrink: 0;
    }

    .brand-text {
      display: flex;
      flex-direction: column;
      line-height: 1.1;
    }

    .brand-title {
      font-family: 'Unbounded', sans-serif;
      font-weight: 900;
      font-size: 14px;
      letter-spacing: 0.03em;
      color: var(--lime);
    }

    .brand-sub {
      font-size: 10px;
      color: var(--muted);
      letter-spacing: 0.04em;
    }

    .season-pill {
      font-family: 'Unbounded', sans-serif;
      font-size: 9px;
      font-weight: 700;
      text-transform: uppercase;
      padding: 5px 9px;
      border-radius: 999px;
      background: var(--lime-dim);
      color: var(--lime);
      border: 1px solid rgba(187, 239, 60, 0.35);
    }

    /* ================= MAIN CONTAINER & VIEWS ================= */
    .app-main {
      max-width: 640px;
      margin: 0 auto;
      padding: 16px;
    }

    .view-section {
      display: none;
      animation: fadeIn 0.2s ease;
    }

    .view-section.active {
      display: block;
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(4px); }
      to { opacity: 1; transform: translateY(0); }
    }

    .section-heading {
      font-family: 'Unbounded', sans-serif;
      font-size: 18px;
      font-weight: 800;
      text-transform: uppercase;
      margin: 0 0 6px 0;
      line-height: 1.25;
    }

    .section-heading span {
      color: var(--lime);
    }

    .section-desc {
      font-size: 13px;
      color: var(--muted);
      margin: 0 0 16px 0;
      line-height: 1.45;
    }

    /* ================= HERO & CARDS (EVENTS TAB) ================= */
    .hero-card {
      background: linear-gradient(145deg, #10274c 0%, #071429 100%);
      border: 1px solid rgba(187, 239, 60, 0.32);
      border-radius: 16px;
      padding: 20px 18px;
      margin-bottom: 18px;
      position: relative;
      overflow: hidden;
    }

    .hero-tag {
      display: inline-block;
      font-family: 'Unbounded', sans-serif;
      font-size: 10px;
      font-weight: 700;
      color: var(--blue);
      text-transform: uppercase;
      margin-bottom: 8px;
      letter-spacing: 0.05em;
    }

    .hero-title {
      font-family: 'Unbounded', sans-serif;
      font-size: 21px;
      font-weight: 900;
      text-transform: uppercase;
      line-height: 1.2;
      margin: 0 0 10px 0;
    }

    .hero-title span {
      color: var(--lime);
    }

    .hero-text {
      font-size: 13px;
      color: rgba(255, 255, 255, 0.78);
      line-height: 1.5;
      margin: 0 0 16px 0;
    }

    .btn-primary {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      width: 100%;
      padding: 14px 18px;
      border-radius: 10px;
      border: none;
      background: var(--lime);
      color: var(--dark-bg);
      font-family: 'Unbounded', sans-serif;
      font-size: 12px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.03em;
      cursor: pointer;
      text-decoration: none;
      transition: opacity 0.15s, transform 0.15s;
    }

    .btn-primary:active {
      transform: scale(0.98);
      opacity: 0.9;
    }

    .btn-primary:disabled {
      opacity: 0.45;
      cursor: not-allowed;
      transform: none;
    }

    .btn-secondary {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      width: 100%;
      padding: 12px 16px;
      border-radius: 10px;
      border: 1px solid rgba(187, 239, 60, 0.45);
      background: rgba(187, 239, 60, 0.08);
      color: var(--lime);
      font-family: 'Unbounded', sans-serif;
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      cursor: pointer;
      text-decoration: none;
    }

    .payment-note {
      font-size: 11.5px;
      color: var(--muted);
      text-align: center;
      margin: 10px 0 0 0;
      line-height: 1.4;
    }

    .block-label {
      font-family: 'Unbounded', sans-serif;
      font-size: 12px;
      font-weight: 800;
      text-transform: uppercase;
      color: var(--lime);
      margin: 20px 0 10px 0;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .event-card {
      background: linear-gradient(145deg, #0d1f3c 0%, #091830 100%);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px;
      margin-bottom: 12px;
    }

    .event-card-top {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 10px;
      margin-bottom: 8px;
    }

    .event-card-title {
      font-family: 'Unbounded', sans-serif;
      font-size: 13px;
      font-weight: 700;
      color: var(--white);
      margin: 0;
      line-height: 1.3;
    }

    .event-badge {
      font-size: 10px;
      font-weight: 700;
      text-transform: uppercase;
      padding: 3px 8px;
      border-radius: 6px;
      background: rgba(79, 168, 255, 0.14);
      color: var(--blue);
      white-space: nowrap;
      flex-shrink: 0;
    }

    .event-card-desc {
      font-size: 13px;
      color: rgba(255, 255, 255, 0.78);
      line-height: 1.5;
      margin: 0;
    }

    .distance-chips {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 10px;
    }

    .distance-chip {
      font-family: 'Unbounded', sans-serif;
      font-size: 11px;
      font-weight: 700;
      padding: 6px 12px;
      border-radius: 8px;
      background: var(--input-bg);
      border: 1px solid rgba(187, 239, 60, 0.3);
      color: var(--lime);
    }

    /* ================= SEGMENTED SWITCH & PILLS ================= */
    .sport-switcher {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px;
      background: var(--input-bg);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 4px;
      margin-bottom: 12px;
    }

    .sport-switch-btn {
      background: transparent;
      border: none;
      color: var(--muted);
      font-family: 'Unbounded', sans-serif;
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      padding: 10px 8px;
      border-radius: 8px;
      cursor: pointer;
      transition: all 0.2s;
    }

    .sport-switch-btn.active {
      background: var(--lime);
      color: var(--dark-bg);
    }

    .cat-scroll {
      display: flex;
      gap: 8px;
      overflow-x: auto;
      padding-bottom: 8px;
      margin-bottom: 12px;
      scrollbar-width: none;
    }

    .cat-scroll::-webkit-scrollbar {
      display: none;
    }

    .cat-pill {
      flex-shrink: 0;
      background: var(--card-bg);
      color: var(--white);
      border: 1px solid var(--border);
      padding: 8px 13px;
      border-radius: 8px;
      font-size: 11.5px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s;
    }

    .cat-pill.active {
      background: var(--lime);
      color: var(--dark-bg);
      border-color: var(--lime);
      font-weight: 700;
    }

    .lb-toolbar {
      display: flex;
      gap: 8px;
      margin-bottom: 12px;
    }

    .lb-search {
      flex: 1;
      height: 40px;
      background: var(--input-bg);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 0 12px;
      color: var(--white);
      font-size: 13px;
      outline: none;
    }

    .lb-search:focus {
      border-color: var(--lime);
    }

    .lb-refresh-btn {
      height: 40px;
      padding: 0 12px;
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 10px;
      color: var(--lime);
      font-size: 14px;
      cursor: pointer;
      flex-shrink: 0;
    }

    /* ================= LEADERBOARD CARDS ================= */
    .lb-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .lb-card {
      background: linear-gradient(145deg, #0d1f3c 0%, #091830 100%);
      border: 1px solid var(--border);
      border-radius: 12px;
      overflow: hidden;
      transition: border-color 0.2s;
    }

    .lb-card.top-1 { border-color: rgba(187, 239, 60, 0.65); }
    .lb-card.top-2 { border-color: rgba(79, 168, 255, 0.5); }
    .lb-card.top-3 { border-color: rgba(255, 193, 7, 0.45); }

    .lb-card-main {
      display: flex;
      align-items: center;
      gap: 12px;
      padding: 12px 14px;
      cursor: pointer;
    }

    .lb-rank {
      width: 30px;
      height: 30px;
      border-radius: 8px;
      background: rgba(255, 255, 255, 0.06);
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: 'Unbounded', sans-serif;
      font-size: 12px;
      font-weight: 800;
      flex-shrink: 0;
    }

    .lb-card.top-1 .lb-rank { background: var(--lime); color: var(--dark-bg); }
    .lb-card.top-2 .lb-rank { background: rgba(79, 168, 255, 0.2); color: var(--blue); }
    .lb-card.top-3 .lb-rank { background: rgba(255, 193, 7, 0.2); color: #ffc107; }

    .lb-info {
      flex: 1;
      min-width: 0;
    }

    .lb-name-row {
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .lb-name {
      font-weight: 600;
      font-size: 14px;
      color: var(--white);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .lb-insta-btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      color: var(--lime);
      opacity: 0.8;
      flex-shrink: 0;
    }

    .lb-meta {
      font-size: 11.5px;
      color: var(--muted);
      margin-top: 2px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .lb-score-col {
      text-align: right;
      flex-shrink: 0;
    }

    .lb-score-val {
      font-family: 'Unbounded', sans-serif;
      font-size: 13px;
      font-weight: 800;
      color: var(--lime);
    }

    .lb-score-sub {
      font-size: 10.5px;
      color: var(--blue);
      font-weight: 600;
      margin-top: 2px;
    }

    .lb-details {
      display: none;
      padding: 0 14px 12px 14px;
      border-top: 1px solid rgba(255, 255, 255, 0.06);
      background: rgba(5, 15, 32, 0.55);
    }

    .lb-card.expanded .lb-details {
      display: block;
    }

    .lb-ev-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      padding: 8px 0;
      border-bottom: 1px solid rgba(255, 255, 255, 0.05);
      font-size: 12px;
    }

    .lb-ev-row:last-child {
      border-bottom: none;
      padding-bottom: 0;
    }

    .lb-ev-name {
      color: var(--muted);
      font-weight: 500;
    }

    .lb-ev-vals {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .lb-ev-res {
      font-weight: 700;
      color: var(--white);
    }

    .lb-ev-place {
      color: var(--blue);
      font-weight: 600;
      font-size: 11px;
    }

    .proof-chip {
      background: var(--lime-dim);
      color: var(--lime);
      border: 1px solid rgba(187, 239, 60, 0.35);
      border-radius: 6px;
      padding: 4px 9px;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      text-decoration: none;
    }

    .lb-empty {
      text-align: center;
      padding: 36px 16px;
      color: var(--muted);
      font-size: 13px;
      background: var(--card-bg-2);
      border: 1px dashed var(--border);
      border-radius: 12px;
    }

    /* ================= SUBMIT RESULT FORM ================= */
    .form-card {
      background: linear-gradient(145deg, #0d1f3c 0%, #071429 100%);
      border: 1px solid rgba(187, 239, 60, 0.25);
      border-radius: 14px;
      padding: 18px 16px;
    }

    .field-group {
      margin-bottom: 16px;
    }

    .field-label-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      margin-bottom: 6px;
      flex-wrap: wrap;
    }

    .field-label {
      display: block;
      font-family: 'Unbounded', sans-serif;
      font-size: 10.5px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--lime);
      margin-bottom: 6px;
    }

    .field-label-row .field-label {
      margin-bottom: 0;
    }

    .form-select, .form-input {
      width: 100%;
      height: 44px;
      background-color: var(--input-bg);
      border: 1px solid rgba(255, 255, 255, 0.16);
      border-radius: 10px;
      padding: 0 12px;
      color: var(--white);
      font-family: 'Inter', sans-serif;
      font-size: 14px;
      outline: none;
    }

    .form-select:focus, .form-input:focus {
      border-color: var(--lime);
    }

    .form-select:disabled {
      opacity: 0.5;
    }

    .phone-wrap {
      display: flex;
      align-items: stretch;
      height: 44px;
      background: var(--input-bg);
      border: 1px solid rgba(255, 255, 255, 0.16);
      border-radius: 10px;
      overflow: hidden;
    }

    .phone-wrap:focus-within {
      border-color: var(--lime);
    }

    .phone-wrap.is-valid {
      border-color: rgba(187, 239, 60, 0.65);
    }

    .phone-prefix {
      display: flex;
      align-items: center;
      padding: 0 12px;
      background: rgba(255, 255, 255, 0.04);
      border-right: 1px solid rgba(255, 255, 255, 0.12);
      font-size: 14px;
      font-weight: 600;
    }

    .phone-input {
      flex: 1;
      background: transparent;
      border: none;
      color: var(--white);
      padding: 0 12px;
      font-size: 14px;
      outline: none;
    }

    .phone-pill {
      font-size: 10.5px;
      font-weight: 700;
      padding: 3px 9px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.07);
      color: var(--muted);
      border: 1px solid var(--border);
    }

    .phone-pill.is-valid {
      background: var(--lime-dim);
      color: var(--lime);
      border-color: rgba(187, 239, 60, 0.5);
    }

    .phone-pill.is-error {
      background: rgba(255, 118, 118, 0.14);
      color: var(--danger);
      border-color: rgba(255, 118, 118, 0.45);
    }

    .field-error {
      border-color: var(--danger) !important;
      background-color: rgba(255, 118, 118, 0.08) !important;
    }

    .cf-helper {
      font-size: 12px;
      color: rgba(255, 255, 255, 0.76);
      background: rgba(255, 255, 255, 0.04);
      border-left: 3px solid var(--lime);
      border-radius: 0 8px 8px 0;
      padding: 9px 12px;
      margin-bottom: 14px;
      line-height: 1.45;
    }

    .event-box {
      background: rgba(5, 15, 32, 0.65);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-left: 3px solid rgba(255, 255, 255, 0.22);
      border-radius: 10px;
      padding: 14px;
      margin-bottom: 14px;
    }

    .event-box.is-submitted {
      border-color: rgba(187, 239, 60, 0.35);
      border-left-color: var(--lime);
      background: linear-gradient(145deg, rgba(187, 239, 60, 0.07) 0%, rgba(5, 15, 32, 0.88) 100%);
    }

    .event-box-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      margin-bottom: 10px;
      flex-wrap: wrap;
    }

    .event-box-title {
      font-family: 'Unbounded', sans-serif;
      font-size: 11.5px;
      font-weight: 700;
      text-transform: uppercase;
    }

    .event-box-badge {
      font-size: 10.5px;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.07);
      color: var(--muted);
    }

    .event-box.is-submitted .event-box-badge {
      background: var(--lime-dim);
      color: var(--lime);
    }

    .event-box-note {
      display: none;
      font-size: 11.5px;
      color: rgba(187, 239, 60, 0.9);
      background: rgba(187, 239, 60, 0.07);
      border: 1px dashed rgba(187, 239, 60, 0.3);
      border-radius: 6px;
      padding: 6px 10px;
      margin-bottom: 10px;
      line-height: 1.4;
    }

    .event-box.is-submitted .event-box-note {
      display: block;
    }

    .time-row {
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .time-unit {
      flex: 1;
    }

    .time-unit input {
      text-align: center;
      font-family: 'Unbounded', sans-serif;
      font-weight: 700;
      font-size: 15px;
      padding: 0 4px;
    }

    .time-unit span {
      display: block;
      text-align: center;
      font-size: 9.5px;
      color: var(--muted);
      text-transform: uppercase;
      margin-top: 3px;
    }

    .time-sep {
      font-family: 'Unbounded', sans-serif;
      font-weight: 800;
      color: var(--lime);
      margin-top: -14px;
    }

    .proof-tabs {
      display: inline-flex;
      background: var(--input-bg);
      border: 1px solid var(--border);
      border-radius: 7px;
      padding: 3px;
      margin-bottom: 8px;
    }

    .proof-tab {
      background: transparent;
      border: none;
      color: var(--muted);
      font-size: 11.5px;
      font-weight: 600;
      padding: 5px 10px;
      border-radius: 5px;
      cursor: pointer;
    }

    .proof-tab.active {
      background: var(--lime);
      color: var(--dark-bg);
    }

    .file-input {
      width: 100%;
      background: var(--input-bg);
      border: 1px dashed rgba(187, 239, 60, 0.45);
      border-radius: 8px;
      padding: 9px 10px;
      color: rgba(255, 255, 255, 0.85);
      font-size: 12.5px;
    }

    .pace-badge {
      background: var(--input-bg);
      border: 1px solid rgba(187, 239, 60, 0.25);
      border-left: 3px solid var(--lime);
      border-radius: 8px;
      padding: 10px 14px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: 12px;
    }

    .pace-label {
      font-family: 'Unbounded', sans-serif;
      font-size: 10px;
      font-weight: 700;
      color: var(--lime);
      text-transform: uppercase;
    }

    .pace-val {
      font-family: 'Unbounded', sans-serif;
      font-size: 15px;
      font-weight: 800;
      color: var(--lime);
    }

    .privacy-note {
      background: rgba(255, 193, 7, 0.08);
      border-left: 3px solid #ffc107;
      padding: 10px 12px;
      border-radius: 0 8px 8px 0;
      font-size: 12px;
      color: rgba(255, 255, 255, 0.85);
      line-height: 1.45;
      margin-top: 10px;
    }

    .status-msg {
      margin-top: 14px;
      padding: 12px 14px;
      border-radius: 10px;
      font-size: 13px;
      font-weight: 500;
      text-align: center;
      display: none;
      line-height: 1.45;
    }

    .status-msg.success {
      display: block;
      background: rgba(187, 239, 60, 0.14);
      border: 1px solid var(--lime);
      color: var(--lime);
    }

    .status-msg.error {
      display: block;
      background: rgba(255, 118, 118, 0.12);
      border: 1px solid rgba(255, 118, 118, 0.55);
      color: var(--danger);
    }

    /* ================= RULES ACCORDION ================= */
    .rule-item {
      background: linear-gradient(145deg, #0d1f3c 0%, #091830 100%);
      border: 1px solid var(--border);
      border-radius: 12px;
      margin-bottom: 10px;
      overflow: hidden;
    }

    .rule-header {
      width: 100%;
      background: transparent;
      border: none;
      color: var(--white);
      padding: 14px 16px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      text-align: left;
      font-family: 'Unbounded', sans-serif;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }

    .rule-chevron {
      color: var(--lime);
      font-size: 14px;
      transition: transform 0.2s;
    }

    .rule-item.open .rule-chevron {
      transform: rotate(180deg);
    }

    .rule-body {
      display: none;
      padding: 0 16px 14px 16px;
      font-size: 13px;
      color: rgba(255, 255, 255, 0.8);
      line-height: 1.55;
      border-top: 1px solid rgba(255, 255, 255, 0.06);
    }

    .rule-item.open .rule-body {
      display: block;
      padding-top: 12px;
    }

    .rule-body ul {
      margin: 6px 0 0 0;
      padding-left: 18px;
    }

    .rule-body li {
      margin-bottom: 6px;
    }

    /* ================= PROOF MODAL ================= */
    .proof-modal {
      position: fixed;
      inset: 0;
      background: rgba(4, 11, 24, 0.9);
      backdrop-filter: blur(6px);
      z-index: 200;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 14px;
    }

    .proof-modal.open {
      display: flex;
    }

    .proof-box {
      background: linear-gradient(145deg, #0d1f3c 0%, #071429 100%);
      border: 1px solid rgba(187, 239, 60, 0.35);
      border-radius: 14px;
      width: 100%;
      max-width: 560px;
      max-height: 85vh;
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }

    .proof-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 12px 14px;
      border-bottom: 1px solid var(--border);
      gap: 8px;
    }

    .proof-title {
      font-family: 'Unbounded', sans-serif;
      font-size: 11px;
      font-weight: 700;
      color: var(--lime);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .proof-close {
      background: transparent;
      border: 1px solid rgba(255, 255, 255, 0.2);
      color: var(--white);
      width: 28px;
      height: 28px;
      border-radius: 6px;
      font-size: 18px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .proof-body {
      background: #040b18;
      min-height: 240px;
      display: flex;
      align-items: center;
      justify-content: center;
      overflow: auto;
    }

    .proof-body iframe {
      width: 100%;
      height: 55vh;
      border: none;
    }

    .proof-body img {
      max-width: 100%;
      max-height: 65vh;
      object-fit: contain;
    }

    .proof-fallback {
      padding: 28px 18px;
      text-align: center;
    }

    .proof-fallback p {
      font-size: 13px;
      color: rgba(255, 255, 255, 0.8);
      line-height: 1.5;
      margin: 0 0 16px 0;
    }

    /* ================= BOTTOM NAVIGATION ================= */
    .bottom-nav {
      position: fixed;
      bottom: 0;
      left: 0;
      right: 0;
      z-index: 100;
      background: rgba(7, 20, 41, 0.96);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      border-top: 1px solid var(--border);
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      padding: 6px 6px calc(6px + env(safe-area-inset-bottom, 0px)) 6px;
      height: calc(var(--nav-height) + env(safe-area-inset-bottom, 0px));
    }

    .nav-btn {
      background: transparent;
      border: none;
      color: var(--muted);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 4px;
      cursor: pointer;
      padding: 4px 2px;
      border-radius: 10px;
      transition: color 0.15s;
    }

    .nav-btn svg {
      width: 22px;
      height: 22px;
      stroke: currentColor;
      fill: none;
      stroke-width: 1.9;
      stroke-linecap: round;
      stroke-linejoin: round;
    }

    .nav-btn span {
      font-size: 10px;
      font-weight: 600;
    }

    .nav-btn.active {
      color: var(--lime);
    }

    .hidden {
      display: none !important;
    }
  </style>
</head>
<body>

  <!-- TOP HEADER -->
  <header class="app-header">
    <div class="brand">
      <div class="brand-mark">////</div>
      <div class="brand-text">
        <span class="brand-title">AMRAP</span>
        <span class="brand-sub">functional league</span>
      </div>
    </div>
    <span class="season-pill">Season #1</span>
  </header>

  <main class="app-main">

    <!-- ================= TAB 1: ТУРНІРИ ================= -->
    <section class="view-section active" id="view-events">
      <div class="hero-card">
        <span class="hero-tag">Онлайн-ліга функціонального фітнесу</span>
        <h1 class="hero-title">Змагайся.<br><span>Перемагай.</span><br>Повторюй.</h1>
        <p class="hero-text">Обирай напрямок CrossFit або Біг, виконуй завдання у своєму залі чи на вулиці, фіксуй результат у додатку та забирай медаль #FINISHER Новою Поштою.</p>
        <button class="btn-primary" type="button" onclick="openExternal('https://amrap.com.ua/')">
          Взяти участь на сайті ↗
        </button>
        <p class="payment-note">Щоб взяти участь, обери категорію та здійсни оплату на сайті amrap.com.ua</p>
      </div>

      <div class="block-label">🏋️ CrossFit League • Комплекси</div>

      <div class="event-card">
        <div class="event-card-top">
          <h3 class="event-card-title">Комплекс №1 • 1RM Bench Press</h3>
          <span class="event-badge">Вага / Повтори</span>
        </div>
        <p class="event-card-desc">Встановлення максимального результату у жимі лежачи (1RM) відповідно до стандартів твоєї категорії (Beginner / Scaled / Intermediate / RX).</p>
      </div>

      <div class="event-card">
        <div class="event-card-top">
          <h3 class="event-card-title">Комплекс №2 • AMRAP Grace</h3>
          <span class="event-badge">На час</span>
        </div>
        <p class="event-card-desc">Класичний спринт на швидкість виконання завдання з фіксацією фінального часу (хв:сек) та відеопідтвердженням.</p>
      </div>

      <div class="event-card">
        <div class="event-card-top">
          <h3 class="event-card-title">Комплекс №3 • Engine & Gymnastics</h3>
          <span class="event-badge">На час</span>
        </div>
        <p class="event-card-desc">Тест на витривалість та гімнастичну базу. Здавати комплекси можна по черзі або всі три одразу у вкладці «Результат».</p>
      </div>

      <div class="block-label">🏃 Біговий челендж • Дистанції</div>

      <div class="event-card">
        <div class="event-card-top">
          <h3 class="event-card-title">Онлайн-забіги</h3>
          <span class="event-badge">Strava / Garmin</span>
        </div>
        <p class="event-card-desc">Пробіжи обрану дистанцію в зручний день і локацію, зафіксуй трек у додатку та додай посилання або скріншот у лідерборд.</p>
        <div class="distance-chips">
          <span class="distance-chip">1 км</span>
          <span class="distance-chip">5 км</span>
          <span class="distance-chip">10 км</span>
          <span class="distance-chip">21 км</span>
          <span class="distance-chip">42 км</span>
        </div>
      </div>

      <button class="btn-secondary" type="button" onclick="openExternal('https://amrap.com.ua/')">
        Детальніше про категорії та оплату ↗
      </button>
    </section>

    <!-- ================= TAB 2: ЛІДЕРБОРД ================= -->
    <section class="view-section" id="view-leaderboard">
      <h2 class="section-heading">Турнірний <span>лідерборд</span></h2>
      <p class="section-desc">Дані синхронізуються напряму з офіційними протоколами. Натисни на атлета, щоб побачити деталі й пруфи.</p>

      <div class="sport-switcher">
        <button class="sport-switch-btn active" type="button" id="lbSportCf" onclick="switchLbSport('cf')">CrossFit</button>
        <button class="sport-switch-btn" type="button" id="lbSportRun" onclick="switchLbSport('run')">Біг (Run)</button>
      </div>

      <div class="cat-scroll" id="lbCategoryTabs"></div>

      <div class="lb-toolbar">
        <input class="lb-search" id="lbSearchInput" type="search" placeholder="Пошук атлета, клубу чи міста...">
        <button class="lb-refresh-btn" type="button" id="lbRefreshBtn" title="Оновити">↻</button>
      </div>

      <div class="lb-list" id="lbListContainer">
        <div class="lb-empty">Завантаження таблиці...</div>
      </div>
    </section>

    <!-- ================= TAB 3: ВНЕСТИ РЕЗУЛЬТАТ ================= -->
    <section class="view-section" id="view-submit">
      <h2 class="section-heading">Внести <span>результат</span></h2>
      <p class="section-desc">Обери напрямок, категорію та своє ім'я зі списку зареєстрованих учасників.</p>

      <div class="form-card">
        <form autocomplete="off" id="amrapResultForm" novalidate>
          <div class="field-group">
            <label class="field-label" for="sportSelect">1. Напрямок турніру</label>
            <select class="form-select" id="sportSelect">
              <option value="">-- Обери напрямок --</option>
              <option value="cf">CrossFit</option>
              <option value="run">Run (Біг)</option>
            </select>
          </div>

          <div class="field-group">
            <label class="field-label" for="categorySelect">2. Категорія / Дистанція</label>
            <select class="form-select" id="categorySelect" disabled>
              <option value="">-- Спочатку обери напрямок --</option>
            </select>
          </div>

          <div class="field-group">
            <label class="field-label" for="participantSelect">3. Учасник (зі списку зареєстрованих)</label>
            <select class="form-select" id="participantSelect" disabled>
              <option value="">-- Обери категорію --</option>
            </select>
          </div>

          <div class="field-group">
            <div class="field-label-row">
              <label class="field-label" for="athletePhoneInput">4. Телефон із заявки</label>
              <span class="phone-pill" id="phoneStatusPill">*********</span>
            </div>
            <div class="phone-wrap" id="athletePhoneWrap">
              <span class="phone-prefix">+380</span>
              <input class="phone-input" id="athletePhoneInput" type="tel" inputmode="numeric" maxlength="12" placeholder="XX XXX XX XX">
            </div>
          </div>

          <!-- CROSSFIT FIELDS -->
          <div class="hidden" id="cfFieldsBlock">
            <div class="cf-helper">Можна внести <strong>один комплекс</strong>, кілька або <strong>всі три одразу</strong>. Вже здані результати підтягуються автоматично.</div>

            <!-- EV 1 -->
            <div class="event-box" id="boxEv1">
              <div class="event-box-header">
                <span class="event-box-title">Комплекс №1 • 1RM Bench Press</span>
                <span class="event-box-badge" id="badgeEv1">Очікує результат</span>
              </div>
              <div class="event-box-note" id="noteEv1"></div>

              <div class="field-group">
                <label class="field-label" for="ev1Val">Ev1 Weight / Reps</label>
                <input class="form-input" id="ev1Val" type="number" step="0.5" min="1" max="1000" placeholder="Напр. 105">
              </div>

              <div class="field-group" data-proof-group="ev1" style="margin-bottom:0;">
                <label class="field-label">Ev1 Proof</label>
                <div class="proof-tabs">
                  <button class="proof-tab active" data-mode="url" type="button">Посилання</button>
                  <button class="proof-tab" data-mode="file" type="button">Завантажити фото</button>
                </div>
                <input class="form-input proof-url-input" type="url" placeholder="https://youtube.com/...">
                <input class="file-input proof-file-input hidden" type="file" accept="image/*">
              </div>
            </div>

            <!-- EV 2 -->
            <div class="event-box" id="boxEv2">
              <div class="event-box-header">
                <span class="event-box-title">Комплекс №2 • AMRAP Grace</span>
                <span class="event-box-badge" id="badgeEv2">Очікує результат</span>
              </div>
              <div class="event-box-note" id="noteEv2"></div>

              <div class="field-group">
                <label class="field-label">Ev2 Time</label>
                <div class="time-row">
                  <div class="time-unit">
                    <input class="form-input" id="ev2Min" type="number" min="0" max="59" placeholder="00">
                    <span>хв</span>
                  </div>
                  <div class="time-sep">:</div>
                  <div class="time-unit">
                    <input class="form-input" id="ev2Sec" type="number" min="0" max="59" placeholder="00">
                    <span>сек</span>
                  </div>
                </div>
              </div>

              <div class="field-group" data-proof-group="ev2" style="margin-bottom:0;">
                <label class="field-label">Ev2 Proof</label>
                <div class="proof-tabs">
                  <button class="proof-tab active" data-mode="url" type="button">Посилання</button>
                  <button class="proof-tab" data-mode="file" type="button">Завантажити фото</button>
                </div>
                <input class="form-input proof-url-input" type="url" placeholder="https://youtube.com/...">
                <input class="file-input proof-file-input hidden" type="file" accept="image/*">
              </div>
            </div>

            <!-- EV 3 -->
            <div class="event-box" id="boxEv3">
              <div class="event-box-header">
                <span class="event-box-title">Комплекс №3 • Engine & Gymnastics</span>
                <span class="event-box-badge" id="badgeEv3">Очікує результат</span>
              </div>
              <div class="event-box-note" id="noteEv3"></div>

              <div class="field-group">
                <label class="field-label">Ev3 Time</label>
                <div class="time-row">
                  <div class="time-unit">
                    <input class="form-input" id="ev3Min" type="number" min="0" max="180" placeholder="00">
                    <span>хв</span>
                  </div>
                  <div class="time-sep">:</div>
                  <div class="time-unit">
                    <input class="form-input" id="ev3Sec" type="number" min="0" max="59" placeholder="00">
                    <span>сек</span>
                  </div>
                </div>
              </div>

              <div class="field-group" data-proof-group="ev3" style="margin-bottom:0;">
                <label class="field-label">Ev3 Proof</label>
                <div class="proof-tabs">
                  <button class="proof-tab active" data-mode="url" type="button">Посилання</button>
                  <button class="proof-tab" data-mode="file" type="button">Завантажити фото</button>
                </div>
                <input class="form-input proof-url-input" type="url" placeholder="https://youtube.com/...">
                <input class="file-input proof-file-input hidden" type="file" accept="image/*">
              </div>
            </div>
          </div>

          <!-- RUN FIELDS -->
          <div class="hidden" id="runFieldsBlock">
            <div class="event-box" id="boxRun">
              <div class="event-box-header">
                <span class="event-box-title">Результат забігу</span>
                <span class="event-box-badge" id="badgeRun">Очікує результат</span>
              </div>
              <div class="event-box-note" id="noteRun"></div>

              <div class="field-group">
                <label class="field-label">Час забігу</label>
                <div class="time-row">
                  <div class="time-unit">
                    <input class="form-input run-time-input" id="runHour" type="number" min="0" max="12" placeholder="00">
                    <span>год</span>
                  </div>
                  <div class="time-sep">:</div>
                  <div class="time-unit">
                    <input class="form-input run-time-input" id="runMin" type="number" min="0" max="59" placeholder="00">
                    <span>хв</span>
                  </div>
                  <div class="time-sep">:</div>
                  <div class="time-unit">
                    <input class="form-input run-time-input" id="runSec" type="number" min="0" max="59" placeholder="00">
                    <span>сек</span>
                  </div>
                </div>

                <div class="pace-badge">
                  <span class="pace-label">Темп (Pace)</span>
                  <strong class="pace-val" id="runPaceDisplay">--:-- /км</strong>
                </div>
              </div>

              <div class="field-group" data-proof-group="run" style="margin-bottom:0;">
                <label class="field-label">Підтвердження треку (Proof)</label>
                <div class="proof-tabs">
                  <button class="proof-tab active" data-mode="url" type="button">Посилання</button>
                  <button class="proof-tab" data-mode="file" type="button">Скріншот</button>
                </div>
                <input class="form-input proof-url-input" type="url" placeholder="https://www.strava.com/activities/...">
                <input class="file-input proof-file-input hidden" type="file" accept="image/*">
                <div class="privacy-note">
                  <strong>Важливо:</strong> якщо у Strava чи Garmin тренування приховане налаштуваннями приватності — відкрий доступ для всіх або прикріпи скріншот.
                </div>
              </div>
            </div>
          </div>

          <button class="btn-primary" id="submitBtn" type="submit" disabled>Підтвердити та відправити</button>
          <div class="status-msg" id="statusMsg"></div>
        </form>
      </div>
    </section>

    <!-- ================= TAB 4: ПРАВИЛА ================= -->
    <section class="view-section" id="view-rules">
      <h2 class="section-heading">Правила <span>ліги</span></h2>
      <p class="section-desc">Коротко про головне: як зареєструватися, зафіксувати результат та отримати нагороду.</p>

      <div class="rule-item open">
        <button class="rule-header" type="button" onclick="toggleRule(this)">
          <span>1. Як взяти участь</span>
          <span class="rule-chevron">▾</span>
        </button>
        <div class="rule-body">
          <ul>
            <li>Обери напрямок (CrossFit, Біг або обидва) та оплати участь на сайті <strong>amrap.com.ua</strong>.</li>
            <li>Після підтвердження заявки твоє ім'я з'явиться у стартовому протоколі та списку для здачі результатів.</li>
            <li>Для подачі результату використовуй той самий номер телефону, що вказував у заявці.</li>
          </ul>
        </div>
      </div>

      <div class="rule-item">
        <button class="rule-header" type="button" onclick="toggleRule(this)">
          <span>2. Вимоги до відео (CrossFit)</span>
          <span class="rule-chevron">▾</span>
        </button>
        <div class="rule-body">
          <ul>
            <li>Відео має бути зняте одним безперервним дублем, у кадрі повністю видно атлета, інвентар та таймер.</li>
            <li>Перед стартом покажи вагу на штанзі/гантелях.</li>
            <li>Завантаж відео на YouTube (доступ за посиланням) або Google Drive і встав посилання у форму.</li>
          </ul>
        </div>
      </div>

      <div class="rule-item">
        <button class="rule-header" type="button" onclick="toggleRule(this)">
          <span>3. Вимоги до треку (Біг)</span>
          <span class="rule-chevron">▾</span>
        </button>
        <div class="rule-body">
          <ul>
            <li>Дистанція має бути подолана безперервно за одне тренування на вулиці або біговій доріжці.</li>
            <li>Фіксуй пробіжку у Strava, Garmin, Apple Fitness, Nike Run Club тощо.</li>
            <li>Надай публічне посилання на активність або прикріпи скріншот, де видно дистанцію, загальний час, темп і дату.</li>
          </ul>
        </div>
      </div>

      <div class="rule-item">
        <button class="rule-header" type="button" onclick="toggleRule(this)">
          <span>4. Нагороди та доставка</span>
          <span class="rule-chevron">▾</span>
        </button>
        <div class="rule-body">
          <ul>
            <li>Кожен учасник, який вчасно здав результат, отримує фірмову медаль #FINISHER.</li>
            <li>Після закриття вікна прийому результатів формується фінальний лідерборд і відбувається відправка нагород Новою Поштою.</li>
          </ul>
        </div>
      </div>

      <div style="margin-top: 16px;">
        <button class="btn-secondary" type="button" onclick="openExternal('https://amrap.com.ua/')">
          Перейти на сайт amrap.com.ua ↗
        </button>
      </div>
    </section>

  </main>

  <!-- PROOF MODAL -->
  <div class="proof-modal" id="proofModal">
    <div class="proof-box">
      <div class="proof-header">
        <div class="proof-title" id="proofTitle">Підтвердження</div>
        <button class="proof-close" id="proofCloseBtn" type="button">×</button>
      </div>
      <div class="proof-body" id="proofBody"></div>
    </div>
  </div>

  <!-- BOTTOM NAVIGATION -->
  <nav class="bottom-nav">
    <button class="nav-btn active" type="button" data-view="events" onclick="switchView('events', this)">
      <svg viewBox="0 0 24 24"><path d="M6 4h12v4a6 6 0 0 1-12 0V4z"/><path d="M6 6H3v2a3 3 0 0 0 3 3"/><path d="M18 6h3v2a3 3 0 0 1-3 3"/><path d="M12 14v6"/><path d="M8 20h8"/></svg>
      <span>Турніри</span>
    </button>
    <button class="nav-btn" type="button" data-view="leaderboard" onclick="switchView('leaderboard', this)">
      <svg viewBox="0 0 24 24"><path d="M3 17h4v4H3z"/><path d="M10 10h4v11h-4z"/><path d="M17 4h4v17h-4z"/></svg>
      <span>Лідерборд</span>
    </button>
    <button class="nav-btn" type="button" data-view="submit" onclick="switchView('submit', this)">
      <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 8v8"/><path d="M8 12h8"/></svg>
      <span>Результат</span>
    </button>
    <button class="nav-btn" type="button" data-view="rules" onclick="switchView('rules', this)">
      <svg viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M8 13h8"/><path d="M8 17h5"/></svg>
      <span>Правила</span>
    </button>
  </nav>

  <script>
    // ================= TELEGRAM WEBAPP INIT =================
    const tg = window.Telegram && window.Telegram.WebApp ? window.Telegram.WebApp : null;
    if (tg) {
      tg.ready();
      tg.expand();
      try {
        tg.setHeaderColor('#071429');
        tg.setBackgroundColor('#071429');
      } catch (_) {}
    }

    function haptic(type) {
      if (!tg || !tg.HapticFeedback) return;
      try {
        if (type === 'select') tg.HapticFeedback.selectionChanged();
        else if (type === 'success') tg.HapticFeedback.notificationOccurred('success');
        else if (type === 'error') tg.HapticFeedback.notificationOccurred('error');
      } catch (_) {}
    }

    function openExternal(url) {
      if (!url) return;
      if (tg && typeof tg.openLink === 'function') {
        tg.openLink(url);
      } else {
        window.open(url, '_blank', 'noopener,noreferrer');
      }
    }

    // ================= NAVIGATION =================
    let lbInitialized = false;

    function switchView(viewName, btnEl) {
      haptic('select');
      document.querySelectorAll('.view-section').forEach(s => s.classList.remove('active'));
      document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));

      const target = document.getElementById('view-' + viewName);
      if (target) target.classList.add('active');
      if (btnEl) btnEl.classList.add('active');
      window.scrollTo({ top: 0, behavior: 'instant' });

      if (viewName === 'leaderboard' && !lbInitialized) {
        lbInitialized = true;
        renderLbCategoryTabs();
        loadLeaderboard();
      }
    }

    function toggleRule(btn) {
      haptic('select');
      btn.closest('.rule-item').classList.toggle('open');
    }

    // ================= PROOF MODAL =================
    const proofModal = document.getElementById('proofModal');
    const proofTitle = document.getElementById('proofTitle');
    const proofBody = document.getElementById('proofBody');

    function openProofModal(url, athleteName, label) {
      proofTitle.textContent = `${athleteName} • ${label}`;
      proofBody.innerHTML = '';

      const ytMatch = url.match(/(?:youtube\.com\/(?:watch\?v=|shorts\/|embed\/)|youtu\.be\/)([a-zA-Z0-9_-]{11})/);
      const driveMatch = url.match(/drive\.google\.com\/(?:file\/d\/|open\?id=)([a-zA-Z0-9_-]+)/);
      const isDirectImage = /\.(jpg|jpeg|png|webp|gif)(\?.*)?$/i.test(url);

      if (ytMatch && ytMatch[1]) {
        proofBody.innerHTML = `<iframe src="https://www.youtube.com/embed/${ytMatch[1]}?autoplay=1" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>`;
      } else if (driveMatch && driveMatch[1]) {
        proofBody.innerHTML = `<iframe src="https://drive.google.com/file/d/${driveMatch[1]}/preview" allow="autoplay"></iframe>`;
      } else if (isDirectImage) {
        proofBody.innerHTML = `<img src="${url}" alt="Proof">`;
      } else {
        proofBody.innerHTML = `
          <div class="proof-fallback">
            <p>Цей сервіс (Strava, Garmin або Instagram) відкривається у зовнішньому браузері чи додатку.</p>
            <button class="btn-primary" type="button" onclick="openExternal('${url.replace(/'/g, "\\'")}')">Відкрити оригінал ↗</button>
          </div>
        `;
      }
      proofModal.classList.add('open');
    }

    function closeProofModal() {
      proofModal.classList.remove('open');
      proofBody.innerHTML = '';
    }

    document.getElementById('proofCloseBtn').addEventListener('click', closeProofModal);
    proofModal.addEventListener('click', (e) => { if (e.target === proofModal) closeProofModal(); });

    // ================= LEADERBOARD LOGIC =================
    const CF_SPREADSHEET_ID = '1D4ep4jkM3mBdWjzct1KRrTY1zfXWdeWxKfqA4x1wU2s';
    const RUN_SPREADSHEET_ID = '14RfCR3cAgSJt4xoyPFlDOtQYGcuhnqdtGi9kcSs_N7U';

    const LB_CF_CATS = [
      { id: 'beginner-m', label: 'Beginner (M)' },
      { id: 'beginner-w', label: 'Beginner (W)' },
      { id: 'scaled-m', label: 'Scaled (M)' },
      { id: 'scaled-w', label: 'Scaled (W)' },
      { id: 'intermediate-m', label: 'Interm. (M)' },
      { id: 'intermediate-w', label: 'Interm. (W)' },
      { id: 'rx-m', label: 'RX (M)' },
      { id: 'rx-w', label: 'RX (W)' }
    ];

    const LB_RUN_CATS = [
      { id: 'run-1k-m', gid: '0', label: '1 км (Ч)' },
      { id: 'run-1k-w', gid: '995587298', label: '1 км (Ж)' },
      { id: 'run-5k-m', gid: '2128777956', label: '5 км (Ч)' },
      { id: 'run-5k-w', gid: '1338472816', label: '5 км (Ж)' },
      { id: 'run-10k-m', gid: '1735094604', label: '10 км (Ч)' },
      { id: 'run-10k-w', gid: '1237932010', label: '10 км (Ж)' },
      { id: 'run-21k-m', gid: '1524251873', label: '21 км (Ч)' },
      { id: 'run-21k-w', gid: '745814909', label: '21 км (Ж)' },
      { id: 'run-42k-m', gid: '870149202', label: '42 км (Ч)' },
      { id: 'run-42k-w', gid: '1266129953', label: '42 км (Ж)' }
    ];

    let currentLbSport = 'cf';
    let currentLbCat = LB_CF_CATS[0];
    let lbCache = {};
    let currentLbItems = [];

    function switchLbSport(sport) {
      if (currentLbSport === sport) return;
      haptic('select');
      currentLbSport = sport;
      document.getElementById('lbSportCf').classList.toggle('active', sport === 'cf');
      document.getElementById('lbSportRun').classList.toggle('active', sport === 'run');
      currentLbCat = sport === 'cf' ? LB_CF_CATS[0] : LB_RUN_CATS[0];
      document.getElementById('lbSearchInput').value = '';
      renderLbCategoryTabs();
      loadLeaderboard();
    }

    function renderLbCategoryTabs() {
      const wrap = document.getElementById('lbCategoryTabs');
      const cats = currentLbSport === 'cf' ? LB_CF_CATS : LB_RUN_CATS;
      wrap.innerHTML = '';
      cats.forEach(cat => {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'cat-pill' + (cat.id === currentLbCat.id ? ' active' : '');
        btn.textContent = cat.label;
        btn.addEventListener('click', () => {
          haptic('select');
          currentLbCat = cat;
          renderLbCategoryTabs();
          loadLeaderboard();
        });
        wrap.appendChild(btn);
      });
    }

    function formatCellValue(cell) {
      if (!cell) return '—';
      if (cell.f) return String(cell.f).trim();
      if (cell.v !== null && cell.v !== undefined) {
        let str = String(cell.v).trim();
        if (str.startsWith('Date(')) {
          const parts = str.match(/\d+/g);
          if (parts && parts.length >= 6) {
            return `${parts[3].padStart(2, '0')}:${parts[4].padStart(2, '0')}:${parts[5].padStart(2, '0')}`;
          }
        }
        return str;
      }
      return '—';
    }

    function parseInstaUrl(cell) {
      if (!cell) return null;
      let val = cell.v ? String(cell.v).trim() : '';
      if (!val && cell.f) {
        const m = cell.f.match(/HYPERLINK\s*\(\s*["']([^"']+)["']/i);
        if (m && m[1]) val = m[1].trim();
      }
      if (!val || val === '—' || val.toLowerCase() === 'instagram' || val.toLowerCase() === 'insta') return null;
      if (val.startsWith('@')) return 'https://instagram.com/' + val.substring(1);
      if (!val.startsWith('http://') && !val.startsWith('https://')) {
        return val.includes('instagram.com/') ? 'https://' + val : 'https://instagram.com/' + val;
      }
      return val;
    }

    function parseProofUrl(cell) {
      if (!cell) return null;
      let val = cell.v ? String(cell.v).trim() : '';
      if (!val && cell.f) {
        const m = cell.f.match(/HYPERLINK\s*\(\s*["']([^"']+)["']/i);
        if (m && m[1]) val = m[1].trim();
      }
      if (!val || val === '—' || val.toLowerCase() === 'link' || val.toLowerCase() === 'proof') return null;
      if (!val.startsWith('http://') && !val.startsWith('https://')) val = 'https://' + val;
      return val;
    }

    async function loadLeaderboard(forceRefresh = false) {
      const container = document.getElementById('lbListContainer');
      const cacheKey = `${currentLbSport}:${currentLbCat.id}`;

      if (!forceRefresh && lbCache[cacheKey]) {
        currentLbItems = lbCache[cacheKey];
        renderLbItems();
        return;
      }

      container.innerHTML = '<div class="lb-empty">Завантаження даних із протоколу...</div>';

      try {
        const url = currentLbSport === 'cf'
          ? `https://docs.google.com/spreadsheets/d/${CF_SPREADSHEET_ID}/gviz/tq?tqx=out:json&sheet=${currentLbCat.id}`
          : `https://docs.google.com/spreadsheets/d/${RUN_SPREADSHEET_ID}/gviz/tq?tqx=out:json&gid=${currentLbCat.gid}`;

        const res = await fetch(url);
        const text = await res.text();
        const jsonText = text.match(/google\.visualization\.Query\.setResponse\(([\s\S]*)\);/)[1];
        const json = JSON.parse(jsonText);
        const rowsData = json.table.rows || [];
        const items = [];

        if (currentLbSport === 'cf') {
          rowsData.forEach(r => {
            const c = r.c;
            if (!c) return;
            const name = c[1] && c[1].v !== null ? String(c[1].v).trim() : '';
            if (name && name !== '—' && name !== 'Participant Name') {
              items.push({
                rank: c[0] && c[0].v !== null ? String(c[0].v).trim() : '',
                name,
                insta: parseInstaUrl(c[2]),
                club: c[3] && c[3].v !== null ? String(c[3].v) : '—',
                city: c[4] && c[4].v !== null ? String(c[4].v) : '—',
                total: c[5] && c[5].v !== null ? String(c[5].v) : '—',
                e1: c[6] && c[6].v !== null ? String(c[6].v) : '—',
                p1: c[7] && c[7].v !== null ? String(c[7].v) : '—',
                v1: parseProofUrl(c[8]),
                e2: c[9] && c[9].v !== null ? String(c[9].v) : '—',
                p2: c[10] && c[10].v !== null ? String(c[10].v) : '—',
                v2: parseProofUrl(c[11]),
                e3: c[12] && c[12].v !== null ? String(c[12].v) : '—',
                p3: c[13] && c[13].v !== null ? String(c[13].v) : '—',
                v3: parseProofUrl(c[14])
              });
            }
          });
        } else {
          let headerTexts = [];
          let startRowIdx = 0;
          const hasColLabels = json.table.cols && json.table.cols.some(c => c.label && c.label.trim() !== '');
          if (hasColLabels) {
            headerTexts = json.table.cols.map(c => (c.label || '').toLowerCase().trim());
          } else if (rowsData.length > 0) {
            const firstCells = rowsData[0].c || [];
            const cand = firstCells.map(cell => cell && cell.v ? String(cell.v).toLowerCase().trim() : '');
            if (cand.some(t => t.includes('participant') || t.includes('name') || t.includes('club'))) {
              headerTexts = cand;
              startRowIdx = 1;
            }
          }
          const getColIdx = (kws, fb) => {
            if (!headerTexts.length) return fb;
            const found = headerTexts.findIndex(h => kws.some(k => h.includes(k)));
            return found !== -1 ? found : fb;
          };
          const idxRank = getColIdx(['#', 'place'], 0);
          const idxName = getColIdx(['participant', 'name'], 1);
          const idxInsta = getColIdx(['instagram', 'insta'], 2);
          const idxClub = getColIdx(['club'], 3);
          const idxCity = getColIdx(['city'], 4);
          const idxTime = getColIdx(['time'], 5);
          const idxPace = getColIdx(['pace'], 6);
          const idxProof = getColIdx(['proof', 'link'], 7);

          for (let i = startRowIdx; i < rowsData.length; i++) {
            const c = rowsData[i].c;
            if (!c) continue;
            const nameVal = formatCellValue(c[idxName]);
            if (nameVal && nameVal !== '—' && nameVal.toLowerCase() !== 'participant name') {
              items.push({
                rank: formatCellValue(c[idxRank]),
                name: nameVal,
                insta: parseInstaUrl(c[idxInsta]),
                club: formatCellValue(c[idxClub]),
                city: formatCellValue(c[idxCity]),
                time: formatCellValue(c[idxTime]),
                pace: formatCellValue(c[idxPace]),
                proof: parseProofUrl(c[idxProof])
              });
            }
          }
        }

        lbCache[cacheKey] = items;
        currentLbItems = items;
        renderLbItems();
      } catch (err) {
        container.innerHTML = '<div class="lb-empty">Не вдалося завантажити таблицю. Спробуй оновити.</div>';
      }
    }

    function escapeHtml(str) {
      return String(str || '').replace(/[&<>"']/g, m => ({ '&':'&','<':'<','>':'>','"':'"',"'":''' }[m]));
    }

    function renderLbItems() {
      const container = document.getElementById('lbListContainer');
      const q = document.getElementById('lbSearchInput').value.trim().toLowerCase();

      const filtered = currentLbItems.filter(it => {
        if (!q) return true;
        return (it.name || '').toLowerCase().includes(q)
          || (it.club || '').toLowerCase().includes(q)
          || (it.city || '').toLowerCase().includes(q);
      });

      if (!filtered.length) {
        container.innerHTML = '<div class="lb-empty">У цій категорії поки немає учасників.</div>';
        return;
      }

      const instaSvg = `<svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/></svg>`;

      container.innerHTML = '';
      filtered.forEach((it, idx) => {
        const displayRank = (it.rank && it.rank !== '—') ? it.rank : String(idx + 1);
        const topClass = displayRank === '1' ? ' top-1' : displayRank === '2' ? ' top-2' : displayRank === '3' ? ' top-3' : '';
        const metaParts = [it.club, it.city].filter(x => x && x !== '—').join(' • ') || '—';

        const card = document.createElement('div');
        card.className = 'lb-card' + topClass;

        const instaBtnHtml = it.insta
          ? `<span class="lb-insta-btn" onclick="event.stopPropagation(); openExternal('${it.insta.replace(/'/g, "\\'")}')">${instaSvg}</span>`
          : '';

        if (currentLbSport === 'cf') {
          const mkProof = (url, label) => url
            ? `<button class="proof-chip" type="button" onclick="openProofModal('${url.replace(/'/g, "\\'")}', '${escapeHtml(it.name).replace(/'/g, "\\'")}', '${label}')">Proof</button>`
            : `<span style="opacity:0.35;">—</span>`;

          card.innerHTML = `
            <div class="lb-card-main">
              <div class="lb-rank">${escapeHtml(displayRank)}</div>
              <div class="lb-info">
                <div class="lb-name-row">
                  <span class="lb-name">${escapeHtml(it.name)}</span>
                  ${instaBtnHtml}
                </div>
                <div class="lb-meta">${escapeHtml(metaParts)}</div>
              </div>
              <div class="lb-score-col">
                <div class="lb-score-val">${escapeHtml(it.total)}</div>
                <div class="lb-score-sub">очок ▾</div>
              </div>
            </div>
            <div class="lb-details">
              <div class="lb-ev-row">
                <span class="lb-ev-name">Ev1 • Weight</span>
                <div class="lb-ev-vals">
                  <span class="lb-ev-res">${escapeHtml(it.e1)}</span>
                  <span class="lb-ev-place">(${escapeHtml(it.p1)})</span>
                  ${mkProof(it.v1, 'Комплекс №1')}
                </div>
              </div>
              <div class="lb-ev-row">
                <span class="lb-ev-name">Ev2 • Time</span>
                <div class="lb-ev-vals">
                  <span class="lb-ev-res">${escapeHtml(it.e2)}</span>
                  <span class="lb-ev-place">(${escapeHtml(it.p2)})</span>
                  ${mkProof(it.v2, 'Комплекс №2')}
                </div>
              </div>
              <div class="lb-ev-row">
                <span class="lb-ev-name">Ev3 • Time</span>
                <div class="lb-ev-vals">
                  <span class="lb-ev-res">${escapeHtml(it.e3)}</span>
                  <span class="lb-ev-place">(${escapeHtml(it.p3)})</span>
                  ${mkProof(it.v3, 'Комплекс №3')}
                </div>
              </div>
            </div>
          `;
          card.querySelector('.lb-card-main').addEventListener('click', () => {
            haptic('select');
            card.classList.toggle('expanded');
          });
        } else {
          const proofHtml = it.proof
            ? `<button class="proof-chip" type="button" onclick="openProofModal('${it.proof.replace(/'/g, "\\'")}', '${escapeHtml(it.name).replace(/'/g, "\\'")}', 'Трек забігу')">Proof</button>`
            : `<span style="opacity:0.35;">Немає</span>`;

          card.innerHTML = `
            <div class="lb-card-main">
              <div class="lb-rank">${escapeHtml(displayRank)}</div>
              <div class="lb-info">
                <div class="lb-name-row">
                  <span class="lb-name">${escapeHtml(it.name)}</span>
                  ${instaBtnHtml}
                </div>
                <div class="lb-meta">${escapeHtml(metaParts)}</div>
              </div>
              <div class="lb-score-col">
                <div class="lb-score-val">${escapeHtml(it.time)}</div>
                <div class="lb-score-sub">${escapeHtml(it.pace)} /км</div>
              </div>
            </div>
            <div class="lb-details">
              <div class="lb-ev-row">
                <span class="lb-ev-name">Підтвердження треку</span>
                <div class="lb-ev-vals">${proofHtml}</div>
              </div>
            </div>
          `;
          card.querySelector('.lb-card-main').addEventListener('click', () => {
            haptic('select');
            card.classList.toggle('expanded');
          });
        }
        container.appendChild(card);
      });
    }

    document.getElementById('lbSearchInput').addEventListener('input', renderLbItems);
    document.getElementById('lbRefreshBtn').addEventListener('click', () => {
      haptic('select');
      loadLeaderboard(true);
    });

    // ================= SUBMIT RESULT FORM LOGIC =================
    (function () {
      const SCRIPT_URL = 'https://script.google.com/macros/s/AKfycbzd4TFR6kcI-wgDhONDuKnBL8UUOWfVRYSb2eSOZ6Ap9Hs3hv13NKDdFM2R3-bK8NeK6Q/exec';

      const CATEGORIES = {
        cf: [
          { label: 'Beginner (M)', gid: '0' },
          { label: 'Beginner (W)', gid: '995587298' },
          { label: 'Scaled (M)', gid: '1524251873' },
          { label: 'Scaled (W)', gid: '2128777956' },
          { label: 'Intermediate (M)', gid: '1338472816' },
          { label: 'Intermediate (W)', gid: '745814909' },
          { label: 'RX (M)', gid: '1735094604' },
          { label: 'RX (W)', gid: '1237932010' }
        ],
        run: [
          { label: '1 км (Ч)', gid: '0', km: 1 },
          { label: '1 км (Ж)', gid: '995587298', km: 1 },
          { label: '5 км (Ч)', gid: '2128777956', km: 5 },
          { label: '5 км (Ж)', gid: '1338472816', km: 5 },
          { label: '10 км (Ч)', gid: '1735094604', km: 10 },
          { label: '10 км (Ж)', gid: '1237932010', km: 10 },
          { label: '21 км (Ч)', gid: '1524251873', km: 21.0975 },
          { label: '21 км (Ж)', gid: '745814909', km: 21.0975 },
          { label: '42 км (Ч)', gid: '870149202', km: 42.195 },
          { label: '42 км (Ж)', gid: '1266129953', km: 42.195 }
        ]
      };

      let loadedParticipantsMap = {};

      const sportSelect = document.getElementById('sportSelect');
      const categorySelect = document.getElementById('categorySelect');
      const participantSelect = document.getElementById('participantSelect');
      const athletePhoneInput = document.getElementById('athletePhoneInput');
      const athletePhoneWrap = document.getElementById('athletePhoneWrap');
      const phoneStatusPill = document.getElementById('phoneStatusPill');
      const cfFieldsBlock = document.getElementById('cfFieldsBlock');
      const runFieldsBlock = document.getElementById('runFieldsBlock');
      const submitBtn = document.getElementById('submitBtn');
      const statusMsg = document.getElementById('statusMsg');

      function normalizeLocalUA9Digits(raw) {
        let d = String(raw || '').replace(/\D/g, '');
        if (d.startsWith('380')) d = d.slice(3);
        else if (d.startsWith('0') && d.length === 10) d = d.slice(1);
        return d.slice(0, 9);
      }

      function updatePhoneVisualState(isError) {
        const local9 = normalizeLocalUA9Digits(athletePhoneInput.value);
        phoneStatusPill.classList.remove('is-valid', 'is-error');
        athletePhoneWrap.classList.remove('is-valid');

        if (isError) {
          phoneStatusPill.classList.add('is-error');
          phoneStatusPill.textContent = '✕ Не збігається';
          return;
        }
        if (local9.length === 9) {
          phoneStatusPill.classList.add('is-valid');
          phoneStatusPill.textContent = '✓ 9/9 цифр';
          athletePhoneWrap.classList.add('is-valid');
          try { localStorage.setItem('amrap_saved_phone', local9); } catch (_) {}
        } else {
          phoneStatusPill.textContent = '*'.repeat(Math.max(0, 9 - local9.length)) || '✓';
        }
      }

      // Автопідстановка збереженого номера в Telegram Mini App
      try {
        const savedPhone = localStorage.getItem('amrap_saved_phone');
        if (savedPhone && savedPhone.length === 9) {
          athletePhoneInput.value = savedPhone;
          updatePhoneVisualState(false);
        }
      } catch (_) {}

      athletePhoneInput.addEventListener('input', () => {
        athletePhoneWrap.classList.remove('field-error');
        updatePhoneVisualState(false);
      });

      function setProofGroupValue(groupName, urlValue) {
        const group = document.querySelector(`[data-proof-group="${groupName}"]`);
        if (!group) return;
        const tabs = group.querySelectorAll('.proof-tab');
        const urlInput = group.querySelector('.proof-url-input');
        const fileInput = group.querySelector('.proof-file-input');

        tabs.forEach(t => t.classList.toggle('active', t.dataset.mode === 'url'));
        urlInput.classList.remove('hidden', 'field-error');
        fileInput.classList.add('hidden');
        fileInput.classList.remove('field-error');
        fileInput.value = '';
        urlInput.value = urlValue && urlValue !== '—' ? urlValue : '';
      }

      function setBoxSubmittedState(boxId, badgeId, isSubmitted, noteText) {
        const box = document.getElementById(boxId);
        const badge = document.getElementById(badgeId);
        if (!box || !badge) return;
        box.classList.toggle('is-submitted', Boolean(isSubmitted));
        badge.textContent = isSubmitted ? '✓ Внесено' : 'Очікує результат';
        const noteEl = box.querySelector('.event-box-note');
        if (noteEl && noteText) noteEl.textContent = noteText;
      }

      function resetAllEventBoxes() {
        document.getElementById('ev1Val').value = '';
        setProofGroupValue('ev1', '');
        setBoxSubmittedState('boxEv1', 'badgeEv1', false);

        document.getElementById('ev2Min').value = '';
        document.getElementById('ev2Sec').value = '';
        setProofGroupValue('ev2', '');
        setBoxSubmittedState('boxEv2', 'badgeEv2', false);

        document.getElementById('ev3Min').value = '';
        document.getElementById('ev3Sec').value = '';
        setProofGroupValue('ev3', '');
        setBoxSubmittedState('boxEv3', 'badgeEv3', false);

        document.getElementById('runHour').value = '';
        document.getElementById('runMin').value = '';
        document.getElementById('runSec').value = '';
        setProofGroupValue('run', '');
        setBoxSubmittedState('boxRun', 'badgeRun', false);
        calculatePace();
      }

      function parseMinSecToInputs(timeStr, minId, secId) {
        const minEl = document.getElementById(minId);
        const secEl = document.getElementById(secId);
        if (!timeStr || timeStr === '—') { minEl.value = ''; secEl.value = ''; return; }
        const p = String(timeStr).trim().split(':');
        if (p.length >= 2) {
          minEl.value = parseInt(p[0], 10) || 0;
          secEl.value = parseInt(p[1], 10) || 0;
        }
      }

      function parseRunTimeToInputs(timeStr) {
        const hEl = document.getElementById('runHour');
        const mEl = document.getElementById('runMin');
        const sEl = document.getElementById('runSec');
        if (!timeStr || timeStr === '—') { hEl.value = ''; mEl.value = ''; sEl.value = ''; return; }
        const p = String(timeStr).trim().split(':');
        if (p.length === 3) {
          hEl.value = parseInt(p[0], 10) || 0;
          mEl.value = parseInt(p[1], 10) || 0;
          sEl.value = parseInt(p[2], 10) || 0;
        } else if (p.length === 2) {
          hEl.value = 0;
          mEl.value = parseInt(p[0], 10) || 0;
          sEl.value = parseInt(p[1], 10) || 0;
        }
      }

      function populateExistingParticipantData(p) {
        resetAllEventBoxes();
        if (!p || !p.existing) return;
        const ex = p.existing;
        const sport = sportSelect.value;

        if (sport === 'cf') {
          if (ex.ev1Val && String(ex.ev1Val).trim() !== '' && ex.ev1Val !== '—') {
            document.getElementById('ev1Val').value = ex.ev1Val;
            setProofGroupValue('ev1', ex.ev1Proof);
            setBoxSubmittedState('boxEv1', 'badgeEv1', true, `У таблиці: ${ex.ev1Val}. Залиш або введи нове значення.`);
          }
          if (ex.ev2Time && String(ex.ev2Time).trim() !== '' && ex.ev2Time !== '—') {
            parseMinSecToInputs(ex.ev2Time, 'ev2Min', 'ev2Sec');
            setProofGroupValue('ev2', ex.ev2Proof);
            setBoxSubmittedState('boxEv2', 'badgeEv2', true, `У таблиці: ${ex.ev2Time}. Залиш або онови час.`);
          }
          if (ex.ev3Time && String(ex.ev3Time).trim() !== '' && ex.ev3Time !== '—') {
            parseMinSecToInputs(ex.ev3Time, 'ev3Min', 'ev3Sec');
            setProofGroupValue('ev3', ex.ev3Proof);
            setBoxSubmittedState('boxEv3', 'badgeEv3', true, `У таблиці: ${ex.ev3Time}. Залиш або онови час.`);
          }
        } else if (sport === 'run') {
          if (ex.runTime && String(ex.runTime).trim() !== '' && ex.runTime !== '—') {
            parseRunTimeToInputs(ex.runTime);
            setProofGroupValue('run', ex.runProof);
            calculatePace();
            setBoxSubmittedState('boxRun', 'badgeRun', true, `У таблиці: ${ex.runTime}. За потреби введи новий час.`);
          }
        }
      }

      function getSelectedRunDistanceKm() {
        if (sportSelect.value !== 'run') return 0;
        const idx = categorySelect.selectedIndex - 1;
        return (idx >= 0 && CATEGORIES.run[idx]) ? CATEGORIES.run[idx].km : 0;
      }

      function calculatePace() {
        const km = getSelectedRunDistanceKm();
        const h = parseInt(document.getElementById('runHour').value, 10) || 0;
        const m = parseInt(document.getElementById('runMin').value, 10) || 0;
        const s = parseInt(document.getElementById('runSec').value, 10) || 0;
        const totalSec = h * 3600 + m * 60 + s;
        const display = document.getElementById('runPaceDisplay');
        if (!km || totalSec <= 0) {
          display.textContent = '--:-- /км';
          display.dataset.rawPace = '';
          return;
        }
        const paceSecTotal = Math.round(totalSec / km);
        const formatted = `${String(Math.floor(paceSecTotal / 60)).padStart(2, '0')}:${String(paceSecTotal % 60).padStart(2, '0')}`;
        display.textContent = `${formatted} /км`;
        display.dataset.rawPace = formatted;
      }

      document.querySelectorAll('.run-time-input').forEach(inp => inp.addEventListener('input', calculatePace));

      document.querySelectorAll('[data-proof-group]').forEach(group => {
        const tabs = group.querySelectorAll('.proof-tab');
        const urlInput = group.querySelector('.proof-url-input');
        const fileInput = group.querySelector('.proof-file-input');
        tabs.forEach(tab => {
          tab.addEventListener('click', () => {
            haptic('select');
            tabs.forEach(t => t.classList.remove('active'));
            tab.classList.add('active');
            urlInput.classList.toggle('hidden', tab.dataset.mode !== 'url');
            fileInput.classList.toggle('hidden', tab.dataset.mode !== 'file');
          });
        });
      });

      sportSelect.addEventListener('change', () => {
        const sport = sportSelect.value;
        resetAllEventBoxes();
        loadedParticipantsMap = {};
        categorySelect.innerHTML = '<option value="">-- Обери категорію --</option>';
        participantSelect.innerHTML = '<option value="">-- Спочатку обери категорію --</option>';
        participantSelect.disabled = true;
        submitBtn.disabled = true;
        statusMsg.className = 'status-msg';

        if (!sport) {
          categorySelect.disabled = true;
          cfFieldsBlock.classList.add('hidden');
          runFieldsBlock.classList.add('hidden');
          return;
        }

        CATEGORIES[sport].forEach(cat => {
          const opt = document.createElement('option');
          opt.value = cat.gid;
          opt.textContent = cat.label;
          categorySelect.appendChild(opt);
        });
        categorySelect.disabled = false;
        cfFieldsBlock.classList.toggle('hidden', sport !== 'cf');
        runFieldsBlock.classList.toggle('hidden', sport !== 'run');
        calculatePace();
      });

      categorySelect.addEventListener('change', async () => {
        const sport = sportSelect.value;
        const gid = categorySelect.value;
        submitBtn.disabled = true;
        statusMsg.className = 'status-msg';
        resetAllEventBoxes();
        loadedParticipantsMap = {};
        calculatePace();

        if (!gid) {
          participantSelect.innerHTML = '<option value="">-- Спочатку обери категорію --</option>';
          participantSelect.disabled = true;
          return;
        }

        participantSelect.innerHTML = '<option value="">Завантаження списку...</option>';
        participantSelect.disabled = true;

        try {
          const res = await fetch(`${SCRIPT_URL}?sport=${encodeURIComponent(sport)}&gid=${encodeURIComponent(gid)}`);
          const data = await res.json();
          if (data.status === 'ok' && data.participants.length > 0) {
            data.participants.sort((a, b) => a.name.localeCompare(b.name, ['uk', 'en'], { sensitivity: 'base' }));
            participantSelect.innerHTML = '<option value="">-- Обери своє ім\'я --</option>';
            data.participants.forEach(p => {
              loadedParticipantsMap[String(p.row)] = p;
              const opt = document.createElement('option');
              opt.value = p.row;
              const done = p.submittedCount || 0;
              opt.textContent = done > 0
                ? `${p.name} (${sport === 'cf' ? `здано ${done}/3` : 'результат є'})`
                : p.name;
              participantSelect.appendChild(opt);
            });
            participantSelect.disabled = false;
          } else {
            participantSelect.innerHTML = '<option value="">Учасників поки не знайдено</option>';
          }
        } catch (_) {
          participantSelect.innerHTML = '<option value="">Помилка підключення</option>';
        }
      });

      participantSelect.addEventListener('change', () => {
        statusMsg.className = 'status-msg';
        const key = String(participantSelect.value || '');
        submitBtn.disabled = !key;
        if (key && loadedParticipantsMap[key]) populateExistingParticipantData(loadedParticipantsMap[key]);
        else resetAllEventBoxes();
      });

      function isProofFilled(groupName) {
        const g = document.querySelector(`[data-proof-group="${groupName}"]`);
        const mode = g.querySelector('.proof-tab.active').dataset.mode;
        return mode === 'url'
          ? g.querySelector('.proof-url-input').value.trim() !== ''
          : Boolean(g.querySelector('.proof-file-input').files[0]);
      }

      function validateProof(groupName) {
        const g = document.querySelector(`[data-proof-group="${groupName}"]`);
        const mode = g.querySelector('.proof-tab.active').dataset.mode;
        if (mode === 'url') {
          const inp = g.querySelector('.proof-url-input');
          if (!/^https?:\/\/.+\..+/.test(inp.value.trim())) { inp.classList.add('field-error'); return false; }
        } else {
          const inp = g.querySelector('.proof-file-input');
          if (!inp.files || !inp.files[0]) { inp.classList.add('field-error'); return false; }
        }
        return true;
      }

      function readFileAsBase64(file) {
        return new Promise((resolve, reject) => {
          const r = new FileReader();
          r.onload = () => resolve({ type: 'file', base64: r.result.split(',')[1], fileName: file.name, mimeType: file.type });
          r.onerror = reject;
          r.readAsDataURL(file);
        });
      }

      async function collectProofData(groupName) {
        const g = document.querySelector(`[data-proof-group="${groupName}"]`);
        const mode = g.querySelector('.proof-tab.active').dataset.mode;
        if (mode === 'url') return { type: 'url', url: g.querySelector('.proof-url-input').value.trim() };
        const f = g.querySelector('.proof-file-input').files[0];
        return f ? await readFileAsBase64(f) : { type: 'url', url: '' };
      }

      function formatMinSec(minId, secId) {
        const mVal = document.getElementById(minId).value;
        const sVal = document.getElementById(secId).value;
        if (mVal === '' && sVal === '') return '';
        return `${String(Math.max(0, parseInt(mVal, 10) || 0)).padStart(2, '0')}:${String(Math.min(59, Math.max(0, parseInt(sVal, 10) || 0))).padStart(2, '0')}`;
      }

      function formatRunTime() {
        const hVal = document.getElementById('runHour').value;
        const mVal = document.getElementById('runMin').value;
        const sVal = document.getElementById('runSec').value;
        if (hVal === '' && mVal === '' && sVal === '') return '';
        const h = Math.max(0, parseInt(hVal, 10) || 0);
        const m = Math.min(59, Math.max(0, parseInt(mVal, 10) || 0));
        const s = Math.min(59, Math.max(0, parseInt(sVal, 10) || 0));
        return h > 0
          ? `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`
          : `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
      }

      document.getElementById('amrapResultForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        document.querySelectorAll('.field-error').forEach(el => el.classList.remove('field-error'));
        statusMsg.className = 'status-msg';

        const local9 = normalizeLocalUA9Digits(athletePhoneInput.value);
        if (local9.length < 9) {
          athletePhoneWrap.classList.add('field-error');
          statusMsg.textContent = 'Введи 9 цифр номера телефону із заявки після +380.';
          statusMsg.className = 'status-msg error';
          haptic('error');
          return;
        }

        const sport = sportSelect.value;
        let ok = true;

        if (sport === 'cf') {
          const ev1Raw = document.getElementById('ev1Val').value.trim();
          const has1 = ev1Raw !== '' || isProofFilled('ev1');
          const has2 = document.getElementById('ev2Min').value.trim() !== '' || document.getElementById('ev2Sec').value.trim() !== '' || isProofFilled('ev2');
          const has3 = document.getElementById('ev3Min').value.trim() !== '' || document.getElementById('ev3Sec').value.trim() !== '' || isProofFilled('ev3');

          if (!has1 && !has2 && !has3) {
            statusMsg.textContent = 'Заповни хоча б один комплекс (результат + підтвердження).';
            statusMsg.className = 'status-msg error';
            haptic('error');
            return;
          }
          if (has1) {
            if (!ev1Raw || Number(ev1Raw) <= 0) { document.getElementById('ev1Val').classList.add('field-error'); ok = false; }
            if (!validateProof('ev1')) ok = false;
          }
          if (has2) {
            if (!formatMinSec('ev2Min', 'ev2Sec') || formatMinSec('ev2Min', 'ev2Sec') === '00:00') { document.getElementById('ev2Min').classList.add('field-error'); ok = false; }
            if (!validateProof('ev2')) ok = false;
          }
          if (has3) {
            if (!formatMinSec('ev3Min', 'ev3Sec') || formatMinSec('ev3Min', 'ev3Sec') === '00:00') { document.getElementById('ev3Min').classList.add('field-error'); ok = false; }
            if (!validateProof('ev3')) ok = false;
          }
        } else if (sport === 'run') {
          const rt = formatRunTime();
          if (!rt || rt === '00:00') { document.getElementById('runMin').classList.add('field-error'); ok = false; }
          if (!validateProof('run')) ok = false;
        }

        if (!ok) {
          statusMsg.textContent = 'Перевір підсвічені поля: вкажи коректний результат і підтвердження.';
          statusMsg.className = 'status-msg error';
          haptic('error');
          return;
        }

        const gid = categorySelect.value;
        const row = participantSelect.value;
        const pObj = loadedParticipantsMap[String(row)];
        const participantName = pObj ? pObj.name : participantSelect.options[participantSelect.selectedIndex].textContent;

        submitBtn.disabled = true;
        submitBtn.textContent = 'Відправляємо...';

        try {
          let payload = { sport, gid, row, participantName, phone: '380' + local9 };
          if (sport === 'cf') {
            const ev1Val = document.getElementById('ev1Val').value.trim();
            const ev2Time = formatMinSec('ev2Min', 'ev2Sec');
            const ev3Time = formatMinSec('ev3Min', 'ev3Sec');
            if (ev1Val) { payload.ev1Val = ev1Val; payload.ev1Proof = await collectProofData('ev1'); }
            if (ev2Time) { payload.ev2Time = ev2Time; payload.ev2Proof = await collectProofData('ev2'); }
            if (ev3Time) { payload.ev3Time = ev3Time; payload.ev3Proof = await collectProofData('ev3'); }
          } else {
            payload.distanceKm = getSelectedRunDistanceKm() || '';
            payload.runTime = formatRunTime();
            payload.runPace = document.getElementById('runPaceDisplay').dataset.rawPace || '';
            payload.runProof = await collectProofData('run');
          }

          const resp = await fetch(SCRIPT_URL, { method: 'POST', body: JSON.stringify(payload) });
          const result = await resp.json();

          if (result.status === 'ok') {
            haptic('success');
            updatePhoneVisualState(false);
            statusMsg.textContent = `✓ Готово! Результат для ${participantName} збережено в таблиці.`;
            statusMsg.className = 'status-msg success';
            lbCache = {}; // Очистити кеш лідерборду, щоб одразу підтягнути свіжі дані
          } else {
            throw new Error(result.message || 'Помилка сервера');
          }
        } catch (err) {
          haptic('error');
          const msg = err.message || 'Помилка при відправці';
          statusMsg.textContent = 'Помилка: ' + msg;
          statusMsg.className = 'status-msg error';
          if (/профілем цього атлета|акаунту|номер телефону/i.test(msg)) {
            athletePhoneWrap.classList.add('field-error');
            updatePhoneVisualState(true);
          }
        } finally {
          submitBtn.textContent = 'Підтвердити та відправити';
          submitBtn.disabled = !participantSelect.value;
        }
      });
    })();
  </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Saved index.html successfully ({len(html_content)} bytes)")