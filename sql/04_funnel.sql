SELECT i,countIf(counts_by_stage[i]>0) present,countIf(counts_by_stage[i]>1) repeated,
countIf(if(i=7,success_depth=7,depth6>=i)) ordered_n,
countIf(i BETWEEN 2 AND 6 AND positions[i]>0 AND positions[i-1]=0) missing_prev,
countIf(i BETWEEN 2 AND 6 AND positions[i-1]>positions[i] AND positions[i]>0) reversed_first,
countIf(i BETWEEN 2 AND 6 AND positions[i]*positions[i-1]>0 AND timeline[positions[i]].1=timeline[positions[i-1]].1) equal_first
FROM (/*SESSION*/) ARRAY JOIN range(1,8) AS i GROUP BY i ORDER BY i
