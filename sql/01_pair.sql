SELECT countIf(f AND NOT b) front_only,countIf(b AND NOT f) back_only,countIf(f AND b) both_steps,count() sessions
FROM (SELECT session_id,max(screen_nm='Покупка фронт') f,max(screen_nm='Покупка бэк') b FROM tbank_avia.events GROUP BY session_id)
