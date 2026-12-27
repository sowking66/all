# 信箱中心 — 重建指令

請重建一模一樣的應用「信箱中心」：管理這支Claude的信箱（@muse.ai），能看所有信也能寄。框架UI：全繁體中文，窄欄置中約480px，極緊湊一行一列，無留白無裝飾佔位。分頁：收件匣、已寄出、寫信/回覆、複製。可搜尋、看全文與附件清單；寫信/回覆先進待寄出佇列，由主Claude經Claude Mail寄出，可能跳批准卡，不假裝已寄出；驗證碼數字遮蔽顯示提示文字。每天約08:14自動同步一次。actions：getstate、listmessages、getmessage、requestsync、savesync、queuesend、listoutbox、markoutbox、deleteoutbox、exportdata、importdata。複製分頁：重建指令複製、JSON匯出/匯入（不含密碼Token金鑰、註明不自動同步）、外部版重建指令含後台與登入保護、重新登入清單（新帳號要重新串接自己的信箱）。做完驗證複製/匯出/匯入可用再回報。
