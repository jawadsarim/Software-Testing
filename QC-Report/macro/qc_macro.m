% qc_macro.m
% CSSE 604 - QC macro dataset: SECOM semiconductor manufacturing data (UCI Machine Learning Repository).
% 1,567 production runs x 590 sensor readings; label -1 = pass, +1 = fail, with a timestamp per run.
% Student: Syed Sarim Jawad Zaidi, B22110106080. Runs in MATLAB and GNU Octave.
% Put secom.data and secom_labels.data in this folder, then type: qc_macro
% Tools: p chart, x-bar and R charts for two sensors, acceptance sampling on lots of 100 runs.
function qc_macro()
X = load('secom.data');                      % 1567 x 590, NaN = missing
[y, t] = read_labels('secom_labels.data');
[t, o] = sort(t); X = X(o,:); y = y(o);      % chronological order
N = numel(y); fail = (y == 1);
fprintf('=== Macro dataset: SECOM, %d runs, %d sensors ===\n', N, size(X,2));
fprintf('Failing runs: %d (%.2f%%); period %s to %s\n\n', sum(fail), 100*mean(fail), datestr(t(1),'dd-mmm-yyyy'), datestr(t(end),'dd-mmm-yyyy'));
%% 1. p chart: failing runs in consecutive samples of 50 runs
ns = 50; k = floor(N/ns); bad = zeros(1,k);
for s = 1:k, bad(s) = sum(fail((s-1)*ns+1:s*ns)); end
p = bad/ns; pbar = sum(bad)/(k*ns); sp = sqrt(pbar*(1-pbar)/ns);
UCL = pbar + 3*sp; LCL = max(0, pbar - 3*sp);
fprintf('p chart (n=%d, k=%d): pbar=%.4f UCL=%.4f LCL=%.4f\n', ns, k, pbar, UCL, LCL);
out = find(p > UCL | p < LCL);
fprintf('  samples outside limits: %d %s\n', numel(out), mat2str(out));
side = sign(p - pbar); run = 1; best = 1;
for s = 2:k, if side(s) ~= 0 && side(s) == side(s-1), run = run + 1; else, run = 1; end; best = max(best, run); end
fprintf('  longest run on one side of the centre line: %d\n\n', best);
%% 2. x-bar and R charts for the two sensors most related to failure (subgroups of 5 runs)
good = find(mean(isnan(X),1) < 0.05 & nanstd_(X) > 0);
r = zeros(1, numel(good));
for j = 1:numel(good), v = X(:,good(j)); m = ~isnan(v); r(j) = abs(corr_(v(m), double(fail(m)))); end
[~, ro] = sort(r, 'descend'); pick = good(ro(1:2));
A2 = 0.577; D3 = 0; D4 = 2.114; m5 = 5; kk = floor(N/m5);
for q = 1:2
  v = X(:,pick(q)); v = fillmissing_(v);
  G = reshape(v(1:kk*m5), m5, kk)'; xb = mean(G,2); R = max(G,[],2) - min(G,[],2);
  base = 1:60;                                % Phase I: first 60 subgroups set the limits
  CL = mean(xb(base)); Rb = mean(R(base));
  xU = CL + A2*Rb; xL = CL - A2*Rb; rU = D4*Rb;
  fprintf('Sensor %d (|corr with failure| = %.3f): x-bar CL=%.3f UCL=%.3f LCL=%.3f | Rbar=%.3f UCL_R=%.3f\n', pick(q), r(ro(q)), CL, xU, xL, Rb, rU);
  fprintf('  Phase II (subgroups 61-%d): x-bar outside limits %d, R above UCL %d\n', kk, sum(xb(61:end) > xU | xb(61:end) < xL), sum(R(61:end) > rU));
  chart.(sprintf('s%d',q)) = struct('id',pick(q),'xb',xb,'R',R,'CL',CL,'xU',xU,'xL',xL,'Rb',Rb,'rU',rU);
end
fprintf('\n');
%% 3. Acceptance sampling on real lots of 100 runs
lot = 100; nl = floor(N/lot); n = 20; c = 1;
pl = zeros(1,nl); for s = 1:nl, pl(s) = mean(fail((s-1)*lot+1:s*lot)); end
Pa = @(pp) sum(arrayfun(@(rr) nchoosek(n,rr)*pp^rr*(1-pp)^(n-rr), 0:c));
fprintf('Acceptance sampling: lots of %d runs, plan n=%d, c=%d\n', lot, n, c);
fprintf('  lot fraction defective ranges %.2f to %.2f (mean %.3f)\n', min(pl), max(pl), mean(pl));
fprintf('  exact P(accept) at the mean defect rate %.3f = %.4f; at 2%% = %.4f; at 10%% = %.4f\n', mean(pl), Pa(mean(pl)), Pa(0.02), Pa(0.10));
rng(604); sims = 20000; acc = 0;
for s = 1:sims
  li = randi(nl); idx = randperm(lot, n) + (li-1)*lot; acc = acc + (sum(fail(idx)) <= c);
end
fprintf('  Monte Carlo on the real lots (%d draws): P(accept) = %.4f\n', sims, acc/sims);
fprintf('  Expected from the lot-by-lot exact value: %.4f\n', mean(arrayfun(Pa, pl)));
%% save for the report
fid = fopen('macro_results.csv','w'); fprintf(fid,'item,value\n');
fprintf(fid,'runs,%d\nfails,%d\npbar,%.5f\nUCL,%.5f\nLCL,%.5f\nout_of_limits,%d\nlongest_run,%d\n', N, sum(fail), pbar, UCL, LCL, numel(out), best);
fclose(fid);
dlmwrite('macro_p.csv', [1:k; bad; p]', ',');
for q = 1:2, c_ = chart.(sprintf('s%d',q)); dlmwrite(sprintf('macro_sensor%d.csv', q), [c_.xb c_.R], ','); fid = fopen(sprintf('macro_sensor%d_limits.csv', q),'w'); fprintf(fid,'id,CL,xU,xL,Rb,rU\n%d,%.5f,%.5f,%.5f,%.5f,%.5f\n', c_.id, c_.CL, c_.xU, c_.xL, c_.Rb, c_.rU); fclose(fid); end
dlmwrite('macro_lots.csv', pl', ',');
fprintf('\nResults saved (macro_*.csv)\n');
end
function [y, t] = read_labels(fn)
fid = fopen(fn); y = []; t = [];
while true
  ln = fgetl(fid); if ~ischar(ln), break; end
  tok = regexp(ln, '^\s*(-?\d+)\s+"?(\d+/\d+/\d+ \d+:\d+:\d+)"?', 'tokens');
  y(end+1,1) = str2double(tok{1}{1}); t(end+1,1) = datenum(tok{1}{2}, 'dd/mm/yyyy HH:MM:SS');
end
fclose(fid);
end
function s = nanstd_(X), s = zeros(1,size(X,2)); for j = 1:size(X,2), v = X(~isnan(X(:,j)),j); if numel(v) > 1, s(j) = std(v); end, end, end
function c = corr_(a, b), a = a - mean(a); b = b - mean(b); d = sqrt(sum(a.^2)*sum(b.^2)); if d == 0, c = 0; else, c = sum(a.*b)/d; end, end
function v = fillmissing_(v), m = isnan(v); if any(m), v(m) = mean(v(~m)); end, end
