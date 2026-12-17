SELECT d.1 AS dimension,d.2 AS category,count() AS sessions,sum(won) AS wins,round(avg(won)*100,3) AS cr_pct
FROM (/*SESSION*/) ARRAY JOIN [('platform',platform),('source',src),('channel',channel),('segment',segment)] AS d
GROUP BY ALL ORDER BY dimension,sessions DESC
