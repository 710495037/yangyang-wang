// 游戏内物品图标（资源来自咸鱼之王官方 CDN，已本地化到 public/icons/items）
export const ITEM_ICONS: Record<number, string> = {
  900001: "/icons/items/900001.png", // 金币
  900002: "/icons/items/900002.png", // 金砖
  1001: "/icons/items/1001.png", // 招募令
  1003: "/icons/items/1003.png", // 进阶石
  1006: "/icons/items/1006.png", // 精铁
  1007: "/icons/items/1007.png", // 竞技场门票
  1008: "/icons/items/1008.png", // 木柴火把
  1009: "/icons/items/1009.png", // 青铜火把
  1010: "/icons/items/1010.png", // 咸神火把
  1011: "/icons/items/1011.png", // 普通鱼竿
  1012: "/icons/items/1012.png", // 金鱼竿
  1013: "/icons/items/1013.png", // 珍珠
  1014: "/icons/items/1014.png", // 军团币
  1016: "/icons/items/1016.png", // 晶石
  1017: "/icons/items/1017.png", // 复活丹
  1019: "/icons/items/1019.png", // 盐靛
  1020: "/icons/items/1020.png", // 皮肤币
  1021: "/icons/items/1021.png", // 扫荡魔毯
  1022: "/icons/items/1022.png", // 白玉
  1023: "/icons/items/1023.png", // 彩玉
  1026: "/icons/items/1026.png", // 扳手
  1033: "/icons/items/1033.png", // 贝壳
  1035: "/icons/items/1035.png", // 金盐靛
  10002: "/icons/items/10002.png", // 蓝玉
  10003: "/icons/items/10003.png", // 红玉
  10101: "/icons/items/10101.png", // 四圣宝珠碎片
  2001: "/icons/items/2001.png", // 木制宝箱
  2002: "/icons/items/2002.png", // 青铜宝箱
  2003: "/icons/items/2003.png", // 黄金宝箱
  2004: "/icons/items/2004.png", // 铂金宝箱
  2005: "/icons/items/2005.png", // 钻石宝箱
  2101: "/icons/items/2101.png", // 助威币
  3001: "/icons/items/3001.png", // 金币袋子
  3002: "/icons/items/3002.png", // 金砖袋子
  3005: "/icons/items/3005.png", // 紫色随机碎片
  3006: "/icons/items/3006.png", // 橙色随机碎片
  3007: "/icons/items/3007.png", // 红色随机碎片
  3008: "/icons/items/3008.png", // 精铁袋子
  3009: "/icons/items/3009.png", // 进阶袋子
  3010: "/icons/items/3010.png", // 梦魇袋子
  3011: "/icons/items/3011.png", // 白玉袋子
  3012: "/icons/items/3012.png", // 扳手袋子
  3020: "/icons/items/3020.png", // 聚宝盆
  3021: "/icons/items/3021.png", // 豪华聚宝盆
  3201: "/icons/items/3201.png", // 红色万能碎片
  3302: "/icons/items/3302.png", // 橙色万能碎片
  35002: "/icons/items/35002.png", // 刷新券
};

export function itemIcon(id?: number | null): string | null {
  if (!id) return null;
  return ITEM_ICONS[Number(id)] || null;
}
