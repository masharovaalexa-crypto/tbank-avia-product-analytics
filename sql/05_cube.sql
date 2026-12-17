SELECT toStartOfMonth(dt) AS month,platform,src,channel,segment,depth6,success_depth=7 AS complete,
counts_by_stage[1]>0 AS searched,won,count() AS sessions
FROM (/*SESSION*/) GROUP BY ALL ORDER BY ALL
