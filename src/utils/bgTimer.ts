/**
 * 后台可用的定时器。
 *
 * Android WebView 在 App 退到后台 / 熄屏后会节流主线程的 setTimeout，
 * 隐藏超过 5 分钟甚至会降到 1 分钟一次，导致推关的「打一场等 2 秒」变成
 * 「打一场等 1 分钟」。这里把等待放到 Web Worker 里执行：Worker 的计时器
 * 不受页面可见性节流影响，主线程仍然能第一时间收到 WebSocket 消息。
 */

let worker: Worker | null = null;
let seq = 0;
const pending = new Map<number, () => void>();

function ensureWorker(): Worker | null {
  if (worker) return worker;
  if (typeof Worker === "undefined" || typeof Blob === "undefined") return null;
  try {
    const code = `
      self.onmessage = (e) => {
        const { id, ms } = e.data || {};
        setTimeout(() => self.postMessage(id), Math.max(0, ms || 0));
      };
    `;
    const url = URL.createObjectURL(new Blob([code], { type: "text/javascript" }));
    const w = new Worker(url);
    w.onmessage = (e) => {
      const id = Number(e.data);
      const cb = pending.get(id);
      if (cb) {
        pending.delete(id);
        cb();
      }
    };
    w.onerror = () => {
      // Worker 挂了就退回主线程计时器，至少还能跑
      try {
        w.terminate();
      } catch {}
      worker = null;
    };
    worker = w;
    return w;
  } catch {
    return null;
  }
}

/** 后台不被节流的 sleep（毫秒） */
export function bgSleep(ms: number): Promise<void> {
  const w = ensureWorker();
  if (!w) {
    return new Promise((resolve) => setTimeout(resolve, ms));
  }
  return new Promise((resolve) => {
    const id = ++seq;
    pending.set(id, resolve);
    w.postMessage({ id, ms });
  });
}

export function disposeBgTimer() {
  pending.clear();
  if (worker) {
    try {
      worker.terminate();
    } catch {}
    worker = null;
  }
}
