WITH ['Поиск','Выдача','Оффер','Чекаут','Покупка фронт','Покупка бэк','Успешные'] AS names,
arrayMap(k -> arrayCount(e -> has(e.2,k), timeline),names) AS hits,
arrayMap(k -> arrayFirstIndex(e -> has(e.2,k),timeline),names) AS firsts
SELECT session_id,any(client_id) AS customer,min(session_start_dt) AS dt,
coalesce(min(device_platform),'Unknown') AS platform,coalesce(min(session_source),'Unknown') AS src,
coalesce(min(session_channel),'Unknown') AS channel,coalesce(toString(min(client_segment)),'Unknown') AS segment,
uniqExact(tuple(client_id,device_platform,session_source,session_channel,client_segment,session_start_dt)) AS variants,
count() AS events_n,
arraySort(groupArray(tuple(screen_dttm,[screen_nm,ifNull(session_purchase_status,'')]))) AS timeline,
length(arrayDistinct(arrayMap(e -> e.1,timeline))) < count() AS tied,
arrayMap(i -> hits[i],range(1,8)) AS counts_by_stage,
arrayMap(i -> firsts[i],range(1,8)) AS positions,
arrayFold((n,e) -> n + toUInt64(n<6 AND has(e.2,names[n+1])), timeline, toUInt64(0)) AS depth6,
arrayFold((n,e) -> if(n=5 AND e.2[1]='Покупка бэк' AND e.2[2]='Успешные',7,
n+toUInt64(n<5 AND has(e.2,names[n+1]))), timeline,toUInt64(0)) AS success_depth,
toUInt8(hits[7]>0) AS won,
uniqExactIf(session_purchase_price,session_purchase_status='Успешные') AS prices,
uniqExactIf(screen_dttm,session_purchase_status='Успешные') AS success_times
FROM tbank_avia.events GROUP BY session_id
