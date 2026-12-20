# 台股日誌

用 GitHub Pages 追蹤上市、上櫃股票與 ETF。只需輸入代號、買入日期、股數與每股成本。可分批買入，同一代號依股數加權計算平均成本。當日損益為原有股數乘以官方漲跌，加上當日新買股數按收盤價與買價的差額計算的損益。未計稅費、股息、拆股及賣出。

## 發布

1. 在 GitHub 建立空白公開儲存庫 tw-stock-diary。解壓縮後，從含有本檔案的目錄執行下列命令。需已登入 GitHub CLI，並具備工作流程寫入權限。

```sh
git init -b main
git add README.md .github/workflows/quotes.yml site update.py
git commit -m "Add Taiwan stock diary"
gh auth setup-git
git remote add origin "https://github.com/$(gh api user --jq .login)/tw-stock-diary.git"
git push -u origin main
```

2. 到 Settings → Pages → Build and deployment，將 Source 設為 GitHub Actions。
3. 到 Actions → Taiwan closing prices → Run workflow，執行 main。第一次推送若在設定 Pages 前失敗，重新執行即可。完成後從 Settings → Pages 開啟網站。

## 行情

台北時間週一至週五 15:23、18:23、22:23 排程，GitHub 可能延遲。每次依官方日期合併，休市不新增重複紀錄。網頁開啟時及每 15 分鐘同步，亦可按更新行情。個股自買入日期和資料庫起始日兩者較晚者開始顯示，至少兩筆才會畫線。官方 API 僅提供最新一期，漏掉的交易日需手動補登。手動價格優先。公開儲存庫連續 60 天沒有活動可能停用排程，請檢查 Actions。若 GitHub 阻擋寫入 main，請確認分支規則與 Actions 權限。

- [臺灣證券交易所](https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL)
- [證券櫃檯買賣中心](https://www.tpex.org.tw/openapi/v1/tpex_mainboard_daily_close_quotes)

儲存庫只包含公開行情。個人持股存在同一瀏覽器的 localStorage，同網域其他網站程式也可能讀取，請只在可信任的 GitHub Pages 網域使用。不同裝置不會同步，清除網站資料會移除持股。CSV 可供留存，請勿上傳至公開儲存庫。
