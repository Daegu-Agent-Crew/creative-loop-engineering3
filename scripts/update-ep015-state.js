#!/usr/bin/env node
// EP015 state.json finalize update - phase2~5 completed, phase6 pending human release approval.
const fs = require('fs');
const p = 'state.json';
const s = JSON.parse(fs.readFileSync(p, 'utf8'));
const ep = s.episodes.EP015;
ep.status = 'in_progress';
ep.current_phase = 'phase6_release';
ep.phases.phase2 = {
  status: 'completed',
  score: null,
  note: 'EP006 성경 계승 — 왕머여·스치친 규칙 유지(CHARLOCK v6 canonical 선행 독해), 닥터슬럼프풍 STYLE_BLOCK'
};
ep.phases.phase3 = {
  status: 'completed',
  score: null,
  note: 'panel-script 정본 → gen-storyboard 결정론적 파생(사전 예방 v4). 15p/45컷.'
};
ep.phases.phase4 = {
  status: 'completed',
  score: null,
  note: '45/45 — 3-way 병렬(codex x1/x2/x3) + CHARLOCK v6. PNG 최적화 1.2MB 정책 준수(최대 1,197,619B).'
};
ep.phases.phase5 = {
  status: 'completed',
  score: 39,
  note: 'SVG 파이널 45/45 렌더링, 오버레이 박스 41, QA 39/50(자동 정적 검증), 미리보기 뷰어 생성'
};
ep.phases.phase6 = {
  status: 'pending',
  note: '발행 승인 대기 — 미리보기 뷰어 제출 완료'
};
ep.note = '2026-11-27~30 생산 — 승인된 시즌3 아크 S3E04 완성(agent:daeguru cron:cle3-daily-production). 발행 승인만 사람 대기.';
s.current_episode = 'EP015';
s.current_phase = 'phase6_release';
fs.writeFileSync(p, JSON.stringify(s, null, 2) + '\n');
console.log('state updated: EP015 phase6_release, phases 2-5 completed');
