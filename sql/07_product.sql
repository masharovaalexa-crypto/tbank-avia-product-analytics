SELECT d.1 AS dimension,d.2 AS category,count() AS records,uniqExact(session_id) AS sessions
FROM tbank_avia.events ARRAY JOIN [('airline',session_purchase_tickets_airline),
('route',concat(session_purchase_tickets_departure,' → ',session_purchase_tickets_arrival)),
('bags',session_purchase_tickets_luggage_flg),('class',session_purchase_tickets_class_of_service),
('tickets',toString(session_purchase_tickets_num))] AS d
WHERE session_purchase_status='Успешные' GROUP BY ALL ORDER BY dimension,records DESC,category LIMIT 10 BY dimension
