# KKBOX一鍵註冊 — 重建指令

請重建一模一樣的應用「KKBOX一鍵註冊」：按一顆大按鈕自動跑完KKBOX註冊，帳號密碼分開顯示各自一鍵複製。框架UI：全繁體中文，窄欄置中約480px，極緊湊，無留白無裝飾佔位。分頁：註冊、帳號、複製。註冊分頁一顆大按鈕「一鍵註冊KKBOX」，後台自動：生成臨時信箱→KKBOX收驗證碼→讀碼填入→設定強密碼→確認成功→寫回帳密；狀態即時顯示自動刷新，失敗顯示真實原因可再按；全程不需使用者中途確認授權。帳號分頁列出所有帳號（最新在上，含到期日、註冊時間，可刪單筆刪除前確認），有加入已有帳號表單。actions：getstate、startregistration、saveaccount、updaterunstatus、listaccounts、addaccount、deleteaccount、exportdata、importdata。複製分頁：重建指令、JSON匯出/匯入（不含密碼）、外部版重建指令（需後台+登入保護）、註明不自動同步。做完驗證複製/匯出/匯入可用再回報。
