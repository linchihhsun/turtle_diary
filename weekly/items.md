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

## 2026-12-28　主題：新年快樂（跨年）
- beta 基於 index.html commit：`0ed63f9`
- 狀態：已上線（2026-12-29，Andrew 同意）。上線前把月曆往左移（iPad 上原本被右側狀態圓圈蓋住），海馬改成和烏龜保持距離（原本會重疊）。之後右牆的房間裝飾 x 不要超過約 8.2，生物要實測和烏龜的距離。
- 修改腳本：weekly/2026-12-28.py（沿用上週的 wkB()、WALLPAPERS 機制）。新增 WK_ITEMG（每週生物的縮圖模型，itemModel() 會查）；buildBuddies/tickBuddies 新增 k:"wksh"（海馬直立慢慢游、背鰭會搧）；roomTex 新花樣 pat:"confetti"；月曆的日期每 30 秒檢查一次，換日就重畫。

| id | 名稱 | 種類 | 價格 | 好日子 | 位置／備註 |
|---|---|---|---|---|---|
| wk1228_seahorse | 小海馬 | 生物 buddy（2 隻：粉紅、黃色） | 16 | 4 | 在水裡直立慢慢游，會避開烏龜 |
| wk1228_jar | 許願星星瓶 | 水缸裝飾 deco（FLOORD 前排，高 .62） | 7 | 2 | 水缸底部，自動排位 |
| wk1228_calendar | 新年小月曆 | 房間裝飾 deco + roomDeco | 8 | 2 | room:[8.05, 3.3, WALLZ+.05]（床上方證書／花圈的右邊，高 1.6），顯示台灣時間今天的年、月、日、星期 |
| wk1228_confetti | 彩色紙花壁紙 | 壁紙 wallpaper | 16 | 3 | 奶油色底＋彩色紙花、小星星，可換回原本的牆 |

公告：news-weekly-2026-12-28

## 節慶布置：2027 羊年農曆新年（2027-02-01 零點自動開始）
- 聖誕（XMAS）已於 2026-12-29 中午結束；聖誕商品下架、已買的聖誕裝飾暫時不顯示（S.owned／S.deco 都保留）。明年要開就改 xmasWindow() 的日期。
- Andrew 要求 2/1 才開始；2026-12-29 到 1/31 是平常的房間與音樂。
- 新年（CNY）從 2027-02-01 00:00 到 2027-02-20 元宵節結束，之後自動恢復平常的房間與音樂（cnyWindow()）。測試參數 ?cny=0 / ?cny=1 / ?xmas=1。
- 腳本：`python3 weekly/cny2027/patch.py <舊 index> <新 index>`（在 repo 根目錄執行）。
- 房間新增、之後做房間裝飾時要避開：窗戶左右上角燈籠（x ±3.3）、左右牆燈籠（x -7.9 與 8.9，約 y 5.5～6.5）、窗框上方「三羊開泰」橫批、右前方金桔樹、書櫃仙人掌旁的小羊。
- 音樂 scheduleCny()：公版民謠（新年好的旋律、茉莉花）＋四首原創。不要用還有版權的新年歌（例如恭喜恭喜）。
- Andrew 不要：窗簾上的春聯、窗戶貼紙（窗花）、新年期間上方的彩色燈泡。

## 2027 元旦煙火祝賀（2026-12-31 上線）
- weekly/ny2027.py／.js／.css。2027-01-01 00:00～01-31（台灣時間）第一次打開時全螢幕顯示，每台裝置一次（localStorage turtle-ny2027）。測試參數 ?ny=1 每次都會出現。
