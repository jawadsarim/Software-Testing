% qc_micro.m
% CSSE 604 - QC micro dataset: the 100 defects found in the Hyundai Nishat Motors QA report.
% Student: Syed Sarim Jawad Zaidi, B22110106080. Runs in MATLAB and GNU Octave.
% Tools: Pareto analysis, severity-weighted risk, p chart (Levin and Rubin, Chapter 10).
function qc_micro()
fid = fopen('micro_defects.csv'); hdr = fgetl(fid); n = 0;
while true
  ln = fgetl(fid); if ~ischar(ln), break; end
  n = n + 1; c = strsplit(ln, ','); id{n} = c{1}; area{n} = c{2}; sev{n} = c{3}; pri{n} = c{4};
end
fclose(fid);
fprintf('=== Micro dataset: %d defects ===\n\n', n);
weights = struct('Critical',4,'High',3,'Medium',2,'Low',1);
sw = zeros(1,n); for i = 1:n, sw(i) = weights.(sev{i}); end
areas = unique(area); k = numel(areas);
cnt = zeros(1,k); risk = zeros(1,k); hi = zeros(1,k);
for j = 1:k
  m = strcmp(area, areas{j}); cnt(j) = sum(m); risk(j) = sum(sw(m)); hi(j) = sum(m & (sw >= 3));
end
[~, o] = sort(cnt, 'descend');
fprintf('Pareto by count (area, defects, cumulative %%):\n'); cum = 0;
for j = o, cum = cum + cnt(j); fprintf('  %-34s %3d  %5.1f%%\n', areas{j}, cnt(j), 100*cum/n); end
[~, o2] = sort(risk, 'descend'); tot = sum(risk); cum = 0;
fprintf('\nPareto by weighted risk (Critical 4, High 3, Medium 2, Low 1; total %d):\n', tot);
for j = o2, cum = cum + risk(j); fprintf('  %-34s risk %3d  %5.1f%%  (count %d, High %d)\n', areas{j}, risk(j), 100*cum/tot, cnt(j), hi(j)); end
fprintf('\nSeverity: High %d, Medium %d, Low %d\n', sum(strcmp(sev,'High')), sum(strcmp(sev,'Medium')), sum(strcmp(sev,'Low')));
%% p chart: share of High+Medium defects in samples of 10 consecutive defects (BUG-001..BUG-100)
ns = 10; ks = n/ns; bad = zeros(1,ks);
for s = 1:ks, bad(s) = sum(sw((s-1)*ns+1:s*ns) >= 2); end
p = bad/ns; pbar = sum(bad)/n; sp = sqrt(pbar*(1-pbar)/ns);
UCL = pbar + 3*sp; LCL = max(0, pbar - 3*sp);
fprintf('\np chart (n=%d per sample, k=%d): pbar=%.3f UCL=%.4f LCL=%.4f\n', ns, ks, pbar, UCL, LCL);
fprintf('  sample p values: %s\n', mat2str(p, 2));
fprintf('  points outside limits: %d\n', sum(p > UCL | p < LCL));
side = sign(p - pbar); run = 1; best = 1;
for s = 2:ks, if side(s) ~= 0 && side(s) == side(s-1), run = run + 1; else, run = 1; end; best = max(best, run); end
fprintf('  longest run on one side of centre line: %d\n', best);
%% Monte Carlo: how unusual is the spread of the sample p values?
rng(604); sims = 20000; maxp = zeros(1,sims);
for r = 1:sims, maxp(r) = max(sum(rand(ks, ns) < pbar, 2))/ns; end
fprintf('  Monte Carlo: P(max sample p >= %.1f when the true rate is constant at %.2f) = %.4f\n', max(p), pbar, mean(maxp >= max(p)));
%% save
fid = fopen('micro_results.csv','w'); fprintf(fid,'sample,from,to,bad,p\n');
for s = 1:ks, fprintf(fid,'%d,BUG-%03d,BUG-%03d,%d,%.2f\n', s, (s-1)*ns+1, s*ns, bad(s), p(s)); end
fclose(fid);
fprintf('\nResults saved in micro_results.csv\n');
end
