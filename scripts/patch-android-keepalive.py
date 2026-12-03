#!/usr/bin/env python3
"""把后台挂机原生模块（前台服务 + 唤醒锁 + Capacitor 插件）打进 CI 生成的 android 工程。

npx cap add android 每次都会生成一份干净的工程，原生代码不在仓库的 android/ 里，
所以 workflow 在 cap sync 之后跑这个脚本：复制 Java 源码、补权限和 service 声明、
替换 MainActivity 注册插件。
"""
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent.parent
PKG = "com/yangyang/wang"
JAVA_DIR = ROOT / "android/app/src/main/java" / PKG
NATIVE_DIR = ROOT / "native/android"

MANIFEST = ROOT / "android/app/src/main/AndroidManifest.xml"

PERMISSIONS = """    <uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_SPECIAL_USE" />
    <uses-permission android:name="android.permission.WAKE_LOCK" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
"""

SERVICE = """
        <service
            android:name=".KeepAliveService"
            android:exported="false"
            android:foregroundServiceType="specialUse"
            android:stopWithTask="false">
            <property
                android:name="android.app.PROPERTY_SPECIAL_USE_FGS_SUBTYPE"
                android:value="保持推关时的网络连接与后台运算" />
        </service>
"""

ACTIVITY = """package com.yangyang.wang;

import android.os.Bundle;

import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    @Override
    public void onCreate(Bundle savedInstanceState) {
        registerPlugin(KeepAlivePlugin.class);
        super.onCreate(savedInstanceState);
    }
}
"""


def main() -> int:
    if not MANIFEST.exists():
        print("[patch] AndroidManifest.xml 不存在，先执行 npx cap add android", file=sys.stderr)
        return 1

    JAVA_DIR.mkdir(parents=True, exist_ok=True)
    for name in ("KeepAliveService.java", "KeepAlivePlugin.java"):
        shutil.copy2(NATIVE_DIR / name, JAVA_DIR / name)
        print(f"[patch] copied {name}")
    (JAVA_DIR / "MainActivity.java").write_text(ACTIVITY, encoding="utf-8")
    print("[patch] wrote MainActivity.java")

    manifest = MANIFEST.read_text(encoding="utf-8")
    if "FOREGROUND_SERVICE_SPECIAL_USE" not in manifest:
        manifest = manifest.replace(
            '    <uses-permission android:name="android.permission.INTERNET" />',
            '    <uses-permission android:name="android.permission.INTERNET" />\n' + PERMISSIONS,
            1,
        )
    if "KeepAliveService" not in manifest:
        manifest = manifest.replace("        <provider", SERVICE + "\n        <provider", 1)
    MANIFEST.write_text(manifest, encoding="utf-8")
    print("[patch] manifest patched")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
