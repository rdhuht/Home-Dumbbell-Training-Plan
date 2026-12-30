/**
 * 跟练播放器
 * Follow-along workout player
 *
 * 功能：
 *  - 逐个动作推进，每个动作配示意图 + 要点 + 常见错误
 *  - 组间休息倒计时，大屏显示当前动作
 *  - 语音播报动作名与要点（Web Speech API，中文）
 *  - 进度条、总时长统计、跳过/暂停
 */
(function () {
  "use strict";

  const DATA = window.WORKOUT_DATA || [];

  const el = (tag, cls, txt) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (txt != null) n.textContent = txt;
    return n;
  };

  // ---------- 语音播报 ----------
  let voice = null;
  function pickVoice() {
    if (!("speechSynthesis" in window)) return;
    const vs = speechSynthesis.getVoices();
    if (!vs.length) return;
    voice = vs.find((v) => /zh/i.test(v.lang)) ||
           vs.find((v) => /zh|Chinese/i.test(v.name)) || null;
  }
  if ("speechSynthesis" in window) {
    pickVoice();
    speechSynthesis.onvoiceschanged = pickVoice;
  }
  function speak(text) {
    if (!("speechSynthesis" in window) || !text) return;
    try {
      speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = "zh-CN";
      if (voice) u.voice = voice;
      u.rate = 0.95;
      speechSynthesis.speak(u);
    } catch (e) { /* 静默失败即可 */ }
  }

  // ---------- 播放器 ----------
  function createPlayer(root, planName) {
    const items = [];           // 展平后的动作 + 休息
    DATA.forEach((ex) => {
      items.push({ type: "ex", ex });
      items.push({ type: "rest", sec: parseInt(ex.rest, 10) || 60, after: ex.name_cn });
    });

    let idx = 0, running = false, timer = null, remain = 0;

    const stage = el("div", "wl-stage");
    const artBox = el("div", "wl-art");
    const info = el("div", "wl-info");
    const title = el("h2", "wl-title", "");
    const cn = el("p", "wl-cn", "");
    const meta = el("div", "wl-meta");
    const cuesHead = el("h4", "wl-subhead", "动作要点");
    const cues = el("ul", "wl-cues");
    const mistakesHead = el("h4", "wl-subhead wl-subhead-bad", "常见错误");
    const mistakes = el("ul", "wl-mistakes");
    const counter = el("div", "wl-counter", "");
    info.append(title, cn, meta, counter, cuesHead, cues, mistakesHead, mistakes);
    const bar = el("div", "wl-bar");
    const barFill = el("div", "wl-bar-fill");
    bar.appendChild(barFill);
    const controls = el("div", "wl-controls");
    const btnPrev = el("button", "wl-btn", "◀ 上一动作");
    const btnMain = el("button", "wl-btn wl-btn-main", "开始跟练");
    const btnNext = el("button", "wl-btn", "跳过 ▶");
    const btnVoice = el("button", "wl-btn wl-btn-ghost", "🔊 语音");
    controls.append(btnPrev, btnMain, btnNext, btnVoice);

    const phase = el("div", "wl-phase", planName || "训练");

    stage.append(artBox, info);
    root.append(phase, stage, bar, controls);

    const total = items.length;

    function renderEx(ex) {
      artBox.innerHTML = ex.art || "";
      title.textContent = ex.name_cn || "";
      cn.textContent = ex.name || "";
      cuesHead.style.display = "";
      mistakesHead.style.display = "";
      meta.innerHTML = "";
      ["组数次数", "休息", "肌群"].forEach((k, i) => {
        const vals = [ex.params, ex.rest, ex.mg];
        const chip = el("span", "wl-chip");
        chip.innerHTML = `<b>${k}</b> ${vals[i] || "-"}`;
        meta.appendChild(chip);
      });
      cues.innerHTML = "";
      (ex.cues || []).forEach((c) => cues.appendChild(el("li", "", c)));
      mistakes.innerHTML = "";
      (ex.mistakes || []).forEach((m) => mistakes.appendChild(el("li", "", m)));
      counter.textContent = "";
    }

    function renderRest(sec, after) {
      artBox.innerHTML = "";
      title.textContent = "休息";
      cn.textContent = after ? "下一动作：" + after : "";
      meta.innerHTML = "";
      cues.innerHTML = "";
      mistakes.innerHTML = "";
      cuesHead.style.display = "none";
      mistakesHead.style.display = "none";
      counter.textContent = "";
    }

    function paint() {
      const it = items[idx];
      if (!it) {
        title.textContent = "训练完成";
        cn.textContent = "干得漂亮！";
        artBox.innerHTML = "";
        stop();
        btnMain.textContent = "重新开始";
        barFill.style.width = "100%";
        return;
      }
      if (it.type === "ex") {
        renderEx(it.ex);
        speak(`${it.ex.name_cn}。${(it.ex.cues || [])[0] || ""}`);
        startWorkTimer(it.ex);
      } else {
        renderRest(it.sec, it.after);
        speak(`休息 ${it.sec} 秒`);
        remain = it.sec;
        tick();
      }
      barFill.style.width = ((idx / total) * 100).toFixed(1) + "%";
    }

    /** 动作进行中：按组数估算时间，显示用时 */
    function startWorkTimer(ex) {
      clearTimeout(timer);
      const m = ex.params.match(/(\d+)\s*sets?\D+(\d+)\s*reps?/);
      if (!m) { counter.textContent = ""; return; }
      const sets = parseInt(m[1], 10), reps = parseInt(m[2], 10);
      const est = sets * reps * 4;             // 每次约4秒
      let spent = 0;
      counter.textContent = "0s / 约" + est + "s";
      const step = () => {
        if (!running) return;
        spent++;
        counter.textContent = spent + "s / 约" + est + "s";
        timer = setTimeout(step, 1000);
      };
      timer = setTimeout(step, 1000);
    }

    function tick() {
      const it = items[idx];
      if (!it || it.type !== "rest") return;
      counter.textContent = remain + "s";
      if (!running) return;
      if (remain <= 0) {
        idx++;
        paint();
      } else {
        remain--;
        timer = setTimeout(tick, 1000);
      }
    }

    function stop() {
      running = false;
      clearTimeout(timer);
      if ("speechSynthesis" in window) speechSynthesis.cancel();
    }

    function start() {
      if (idx >= items.length) idx = 0;
      running = true;
      btnMain.textContent = "暂停";
      paint();
    }

    function pause() {
      stop();
      btnMain.textContent = "继续";
    }

    /** 跳到某个动作，同时保持播放状态 */
    function goto(newIdx) {
      const wasRunning = running;
      clearTimeout(timer);
      idx = Math.max(0, Math.min(items.length - 1, newIdx));
      if (wasRunning) {
        running = true;
        btnMain.textContent = "暂停";
      }
      paint();
    }

    btnMain.addEventListener("click", () => {
      if (running) pause(); else start();
    });
    btnPrev.addEventListener("click", () => goto(idx - 1));
    btnNext.addEventListener("click", () => goto(idx + 1));
    btnVoice.addEventListener("click", () => {
      const it = items[idx];
      if (it && it.type === "ex") speak(`${it.ex.name_cn}。${(it.ex.cues || []).join("。")}`);
      else speak("休息");
    });

    paint();
    return { start: start, stop: stop };
  }

  window.createWorkoutPlayer = createPlayer;
})();
