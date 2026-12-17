SELECT screen_nm,session_purchase_status,count() rows_n,uniqExact(session_id) sessions,uniqExact(client_id) clients,
count(session_purchase_price) priced,count(screen_dttm) timed,min(session_start_dt),max(session_start_dt)
FROM tbank_avia.events GROUP BY ALL ORDER BY 1,2
