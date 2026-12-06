<template>
  <div class="game-player">
    <div class="game-toolbar">
      <button class="back-btn" @click="goBack">← 返回</button>
      <button class="mode-btn" @click="toggleMode">
        {{ isOnline ? "在线版（自动最新）" : "本地版（离线）" }}
      </button>
    </div>

    <div class="iframe-wrapper">
      <iframe
        :key="gameSrc"
        :src="gameSrc"
        class="game-iframe"
        allow="fullscreen; autoplay"
      />
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from "vue";
import { useRouter } from "vue-router";

const router = useRouter();

// 官方在线 H5 入口：每次打开都是官方当前版本（现在是 1.90.3-h5），
// 版本号由官方自己维护，不用我们跟着改包。
const ONLINE_GAME_URL = "https://xxz-xyzw-res.hortorgames.com/h5/";
const LOCAL_GAME_URL = `${import.meta.env.BASE_URL}game/index.html`;

const MODE_KEY = "gamePlayerMode";
const isOnline = ref(localStorage.getItem(MODE_KEY) !== "local");

const gameSrc = computed(() => (isOnline.value ? ONLINE_GAME_URL : LOCAL_GAME_URL));

function toggleMode() {
  isOnline.value = !isOnline.value;
  localStorage.setItem(MODE_KEY, isOnline.value ? "online" : "local");
}

function goBack() {
  router.push("/admin/dashboard");
}
</script>

<style scoped>
.game-player {
  position: fixed;
  inset: 0;
  z-index: 1;
  background: #000;
}

.game-toolbar {
  position: absolute;
  top: 8px;
  left: 8px;
  right: 8px;
  z-index: 200;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  pointer-events: none;
}

.back-btn,
.mode-btn {
  pointer-events: auto;
  background: rgba(0, 0, 0, 0.55);
  color: #fff;
  border: none;
  padding: 6px 12px;
  border-radius: 999px;
  font-size: 13px;
  cursor: pointer;
  backdrop-filter: blur(6px);
  transition: background 0.2s;
}

.mode-btn {
  background: rgba(240, 67, 59, 0.85);
}

.back-btn:active,
.mode-btn:active {
  transform: scale(0.96);
}

.iframe-wrapper {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
}

.game-iframe {
  width: 100%;
  height: 100%;
  border: none;
  display: block;
}
</style>
