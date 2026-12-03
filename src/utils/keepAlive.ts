/**
 * 后台挂机保活。
 *
 * - 原生（APK）：调用自定义 Capacitor 插件 YangKeepAlive，启动 Android 前台服务 +
 *   PARTIAL_WAKE_LOCK，退到后台 / 熄屏时进程、WebView 和 WebSocket 都不会被系统回收，
 *   通知栏常驻「正在后台推关」。
 * - 浏览器 / H5：尽量用 Screen Wake Lock 让屏幕不休眠；不支持就静默降级。
 */
import { Capacitor, registerPlugin } from "@capacitor/core";

interface KeepAliveOptions {
  title?: string;
  text?: string;
}

interface YangKeepAlivePlugin {
  start(options: KeepAliveOptions): Promise<{ running: boolean }>;
  update(options: KeepAliveOptions): Promise<{ running: boolean }>;
  stop(): Promise<{ running: boolean }>;
  isRunning(): Promise<{ running: boolean }>;
}

const NativeKeepAlive = registerPlugin<YangKeepAlivePlugin>("YangKeepAlive");
const isNative = Capacitor.isNativePlatform();

let webWakeLock: any = null;

async function acquireWebWakeLock() {
  try {
    if (typeof navigator !== "undefined" && (navigator as any).wakeLock) {
      webWakeLock = await (navigator as any).wakeLock.request("screen");
    }
  } catch {
    webWakeLock = null;
  }
}

export async function startKeepAlive(options: KeepAliveOptions = {}) {
  if (isNative) {
    try {
      await NativeKeepAlive.start({
        title: options.title || "洋洋之王 · 后台推关中",
        text: options.text || "正在帮你自动推关，点此回到 App",
      });
    } catch (e) {
      console.warn("[keepAlive] start failed", e);
    }
    return;
  }
  await acquireWebWakeLock();
}

export async function updateKeepAlive(options: KeepAliveOptions = {}) {
  if (isNative) {
    try {
      await NativeKeepAlive.update({
        title: options.title || "洋洋之王 · 后台推关中",
        text: options.text || "正在帮你自动推关，点此回到 App",
      });
    } catch {}
    return;
  }
  if (!webWakeLock) await acquireWebWakeLock();
}

export async function stopKeepAlive() {
  if (isNative) {
    try {
      await NativeKeepAlive.stop();
    } catch {}
    return;
  }
  try {
    webWakeLock?.release?.();
  } catch {}
  webWakeLock = null;
}
