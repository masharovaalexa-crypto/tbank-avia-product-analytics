SELECT sum(events_n),count(),uniqExact(customer),sum(won),uniqExactIf(customer,won=1),countIf(variants>1),sum(tied),
countIf(counts_by_stage[7]>1) repeat_success,countIf(prices>1) diff_prices,countIf(success_times>1) diff_times,
countIf(won AND counts_by_stage[5]=0) no_front,countIf(won AND counts_by_stage[1]=0) no_search,
countIf(won AND counts_by_stage[1]>0) search_wins
FROM (/*SESSION*/)
