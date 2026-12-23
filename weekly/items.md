# 每週新商品紀錄

每週一新增 3～5 個商店新商品，先放 beta.html，Andrew 同意後才上線到 index.html。
修改腳本：`python3 weekly/YYYY-MM-DD.py index.html beta.html`（每個取代都 assert 只出現一次）。

## 2026-12-21　主題：冬天暖呼呼（冬至）
- beta 基於 index.html commit：`e83eba3`
- 狀態：已上線（2026-12-23，Andrew 同意）。上線前重做冰屋小企鵝、時鐘、南瓜的模型（wkB() 可把多個零件合併成一個頂點上色的 mesh，之後的新品可沿用；Andrew 希望模型精緻一點），時鐘往左移，離窗簾遠一點。
- 2026-12-23：index.html 和 beta.html 都加上「漂浮裝飾可以在布置水缸裡搬位置」（weekly/fix-2026-12-23-float-move.py）。已確認 weekly/2026-12-21.py 套用到新的 index.html 結果和 beta.html 相同，上線時可直接把 beta.html 複製成 index.html。
- 這週也建立了「壁紙商品」機制：kind:"wallpaper"、WALLPAPERS 表（放在 ROOM_THEMES 前面）、S.wallpaper、roomTex 新花樣 pat:"snow"、applyRoomTheme 套用壁紙（聖誕期間也一樣；有壁紙時不載入 img/wall_*.jpg）、商店新增「房間」分頁（壁紙＋房間裝飾），buy()/frEquip/isUsing/shopCatOf 都支援，wpThumb() 用 canvas 畫縮圖。
- 每週食物機制：WK_FOODG（食物 3D 外觀）、WK_FEED（加進餵食清單），itemModel() 會先查 WK_FOODG。

| id | 名稱 | 種類 | 價格 | 好日子 | 位置／備註 |
|---|---|---|---|---|---|
| wk1221_igloo | 冰屋小企鵝 | 水缸裝飾 deco（FLOORD 中排，高 .68） | 10 | 3 | 水缸底部，自動排位 |
| wk1221_clock | 小烏龜時鐘 | 房間裝飾 deco + roomDeco | 10 | 3 | room:[-7.3, 4.75, WALLZ+.08]（左牆小孩畫的上方，指針跟台灣時間走） |
| wk1221_snow | 雪花壁紙 | 壁紙 wallpaper | 18 | 4 | 淡藍底白雪花，可換回原本的牆 |
| wk1221_pumpkin | 南瓜 | 食物 food（點心 treat，full 8 / mood 7） | 3 | 2 | 餵食時掉下橘色南瓜塊 |

公告：news-weekly-2026-12-21
