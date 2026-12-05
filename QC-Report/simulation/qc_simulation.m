% qc_simulation.m
% CSSE 604 - Quality Control simulation (Levin & Rubin, Chapter 10)
% Student: Syed Sarim Jawad Zaidi, B22110106080
% Runs in MATLAB and GNU Octave. Verifies every numerical in Assignment 01, section 5.
% Output: printed results in the command window + PNG charts in ./figures
function qc_simulation()
close all;
if ~exist('figures','dir'), mkdir('figures'); end
fprintf('=== CSSE 604 QC simulation: Chapter 10 numericals ===\n\n');

%% ---------- Control chart factors (Appendix Table 9) ----------
% n:    d2     A2     d3     D3     D4
F = struct();
F.n5  = [2.326 0.577 0.864 0     2.114];
F.n6  = [2.534 0.483 0.848 0     2.004];
F.n10 = [3.078 0.308 0.797 0.223 1.777];

%% ---------- Problem 5.1a: TransCarolina x-bar and R charts ----------
T = [63 55 56 53 61 64; 60 63 60 65 61 66; 57 60 61 65 66 62; 58 64 60 61 57 65;
     79 68 65 61 74 71; 55 66 62 63 56 52; 57 61 58 64 55 63; 58 51 61 57 66 59;
     65 66 62 68 61 67; 73 66 61 70 72 78; 57 63 56 64 62 59; 66 63 65 59 70 61;
     63 53 69 60 61 58; 68 67 59 58 65 59; 70 62 66 80 71 76; 65 59 60 61 62 65;
     63 69 58 56 66 61; 61 56 62 59 57 55; 65 57 69 62 58 72; 70 60 67 79 75 68];
isFri = false(20,1); isFri([5 10 15 20]) = true;
[xb, R, CLx, UCLx, LCLx, CLr, UCLr, LCLr] = xbarR(T, F.n6);
fprintf('5.1a TransCarolina (n=6,k=20): CL=%.1f UCL=%.1f LCL=%.1f | Rbar=%.2f UCL_R=%.1f\n', CLx, UCLx, LCLx, CLr, UCLr);
fprintf('     Friday means: %s -> above UCL: %d of 4\n', mat2str(round(xb(isFri)'*10)/10), sum(xb(isFri) > UCLx));
T2 = T(~isFri,:);
[xb2, R2, CLx2, UCLx2, LCLx2, CLr2, UCLr2, LCLr2] = xbarR(T2, F.n6);
fprintf('     Fridays removed (k=16): CL=%.1f UCL=%.1f LCL=%.1f | Rbar=%.1f UCL_R=%.1f | all in control: %d\n\n', ...
        CLx2, UCLx2, LCLx2, CLr2, UCLr2, all(xb2 <= UCLx2 & xb2 >= LCLx2) && all(R2 <= UCLr2));
plotXR(xb, R, CLx, UCLx, LCLx, CLr, UCLr, LCLr, 'TransCarolina express teller (all 20 days)', 'figures/5_1a_transcarolina.png', find(isFri));
plotXR(xb2, R2, CLx2, UCLx2, LCLx2, CLr2, UCLr2, LCLr2, 'TransCarolina (Fridays removed)', 'figures/5_1a_transcarolina_revised.png', []);

%% ---------- Problem 5.1b: Global Bank check encoding ----------
xbG = [49.4 49.9 48.8 50.1 49.7 48.1 48.6 48.7 50.7 51.3 51.1 51.6 50.0 50.5 51.4 50.1];
RG  = [4 7 7 4 7 10 7 10 6 4 9 9 6 7 4 7];
CLg = mean(xbG); Rbar = mean(RG);
A2 = F.n10(2); D3 = F.n10(4); D4 = F.n10(5);
fprintf('5.1b Global Bank (n=10,k=16): CL=%.2f UCL=%.2f LCL=%.2f | Rbar=%.2f UCL_R=%.2f LCL_R=%.2f\n', ...
        CLg, CLg + A2*Rbar, CLg - A2*Rbar, Rbar, D4*Rbar, D3*Rbar);
fprintf('     Shift 1 mean=%.2f, shift 2 mean=%.2f (jump between shifts)\n\n', mean(xbG(1:8)), mean(xbG(9:16)));
plotXR(xbG', RG', CLg, CLg+A2*Rbar, CLg-A2*Rbar, Rbar, D4*Rbar, D3*Rbar, 'Global Bank check encoding', 'figures/5_1b_globalbank.png', []);

%% ---------- Problem 5.2a: R&H Bloch p chart ----------
aud = [2 1 2 3 5 4 5 6 3 1 1 3 2 2 3 2]; n = 125; p0 = 0.02;
pbar = sum(aud)/(n*numel(aud)); z = (pbar - p0)/sqrt(p0*(1-p0)/(n*numel(aud)));
sp = sqrt(p0*(1-p0)/n); UCLp = p0 + 3*sp; LCLp = max(0, p0 - 3*sp);
fprintf('5.2a R&H Bloch: pbar=%.4f z=%.2f (crit 1.645) -> do not reject H0: %d | UCL=%.4f LCL=%.0f | all below UCL: %d\n\n', ...
        pbar, z, z < 1.645, UCLp, LCLp, all(aud/n < UCLp));
plotP(aud/n, p0, UCLp, LCLp, 'R&H Bloch audit rate (p chart)', 'figures/5_2a_bloch_p.png');

%% ---------- Problem 5.2b and 5.3: Photomatic p chart and c chart ----------
def = [3 1 2 4 4 2 2 3 1 0 2 2 1 3 2 2 0 4 2 0]; n = 2000; p0 = 0.001;
sp = sqrt(p0*(1-p0)/n); UCLp = p0 + 3*sp;
fprintf('5.2b Photomatic p chart: pbar=%.4f UCL=%.5f max run=%.4f -> in control: %d\n', sum(def)/(n*numel(def)), UCLp, max(def)/n, max(def)/n < UCLp);
cbar = mean(def); UCLc = cbar + 3*sqrt(cbar); LCLc = max(0, cbar - 3*sqrt(cbar));
fprintf('5.3  Photomatic c chart: cbar=%.1f UCL=%.2f LCL=%.0f -> in control: %d\n\n', cbar, UCLc, LCLc, all(def <= UCLc));
plotP(def/n, p0, UCLp, 0, 'Photomatic print defects (p chart)', 'figures/5_2b_photomatic_p.png');
figure('visible','off'); plot(def,'-o','LineWidth',1.5); hold on;
plot([1 20],[cbar cbar],'g-','LineWidth',1.5); plot([1 20],[UCLc UCLc],'r--','LineWidth',1.5);
title('Photomatic defects per run (c chart)'); xlabel('Run'); ylabel('Defects c'); legend('c','CL','UCL'); grid on;
print('-dpng','-r110','figures/5_3_photomatic_c.png'); close;

%% ---------- Problem 5.4a: Pareto chart of condo punch lists ----------
cat = {'Wallboard','Electrical','Tile','Heating/AC','Roofing','Flooring','Plumbing','Painting','Windows','Other'};
cnt = [303 257 51 35 31 23 22 19 16 68]; pct = 100*cnt/sum(cnt); cum = cumsum(pct);
fprintf('5.4a Pareto (N=%d): Wallboard %.1f%%, Electrical %.1f%%, cumulative top two = %.1f%%\n\n', sum(cnt), pct(1), pct(2), cum(2));
figure('visible','off'); bar(cnt); hold on; ylabel('Problems'); set(gca,'XTick',1:10,'XTickLabel',cat,'XTickLabelRotation',45);
yyaxis_ok = exist('yyaxis','file') || exist('yyaxis','builtin');
if yyaxis_ok, yyaxis right; plot(1:10, cum, '-o','LineWidth',1.5); ylabel('Cumulative %'); ylim([0 100]); end
title('Pareto chart: condo punch-list problems by subcontractor');
print('-dpng','-r110','figures/5_4a_pareto.png'); close;

%% ---------- Problem 5.5: Acceptance sampling and OC curve ----------
pacc = @(n,c,p) sum(arrayfun(@(r) nchoosek(n,r) * p^r * (1-p)^(n-r), 0:c));
fprintf('5.5a n=100,c=1: producer risk=%.4f (AQL 1%%), consumer risk=%.4f (LTPD 2%%)\n', 1-pacc(100,1,0.01), pacc(100,1,0.02));
fprintf('     c=0: consumer risk=%.4f, producer risk=%.4f\n', pacc(100,0,0.02), 1-pacc(100,0,0.01));
plans = [200 1; 200 2; 250 1; 250 2];
fprintf('5.5b N=2500, AQL 1%%, LTPD 1.5%%:\n');
for i = 1:4
  fprintf('     n=%d c=%d: producer risk=%.4f  consumer risk=%.4f\n', plans(i,1), plans(i,2), 1-pacc(plans(i,1),plans(i,2),0.01), pacc(plans(i,1),plans(i,2),0.015));
end
pv = [0 0.005 0.01 0.015 0.02 0.03 0.04 0.05 0.06 0.08 0.10];
fprintf('5.5c OC points n=100,c=1:'); fprintf(' %.4f', arrayfun(@(p) pacc(100,1,p), pv)); fprintf('\n');
pp = 0:0.0005:0.10; Pa = arrayfun(@(p) pacc(100,1,p), pp);
AOQ = pp .* Pa * (1000-100)/1000; [AOQL, ix] = max(AOQ);
fprintf('     AOQL=%.4f (%.2f%%) at p=%.3f\n\n', AOQL, 100*AOQL, pp(ix));
figure('visible','off'); plot(100*pp, Pa, 'LineWidth',1.8); hold on;
plot([1 1],[0 1],'g--'); plot([2 2],[0 1],'r--'); xlabel('Incoming defect rate p (%)'); ylabel('P(accept)');
title('OC curve, n = 100, c = 1 (AQL 1%, LTPD 2%)'); legend('OC curve','AQL','LTPD'); grid on;
print('-dpng','-r110','figures/5_5c_oc_curve.png'); close;
figure('visible','off'); plot(100*pp, 100*AOQ, 'LineWidth',1.8); hold on; plot(100*pp(ix), 100*AOQL,'ro');
xlabel('Incoming defect rate p (%)'); ylabel('AOQ (%)'); title('Average outgoing quality, AOQL \approx 0.75%'); grid on;
print('-dpng','-r110','figures/5_5c_aoq.png'); close;

%% ---------- Monte Carlo check of the x-bar chart (simulation) ----------
rng(604);
mu = CLx; sd = CLr/F.n6(1); nsim = 100000; n = 6;   % sigma estimated as Rbar/d2
m = mean(mu + sd*randn(nsim, n), 2);
fa = mean(m > UCLx | m < LCLx);
fprintf('Monte Carlo: in-control process, false-alarm rate per sample = %.4f (theory 0.0027)\n', fa);

%% ---------- Macro simulation 1: average run length (ARL) after a mean shift ----------
Phi = @(x) 0.5*erfc(-x/sqrt(2));
shifts = [0 0.5 1 1.5 2]; arlSim = zeros(size(shifts)); arlThy = zeros(size(shifts));
sigma = CLr/F.n6(1); runs = 4000;
for i = 1:numel(shifts)
  len = zeros(runs,1);
  for r = 1:runs
    t = 0;
    while true
      t = t + 1;
      xbar = mean(CLx + shifts(i)*sigma + sigma*randn(1,n));
      if xbar > UCLx || xbar < LCLx, break; end
    end
    len(r) = t;
  end
  arlSim(i) = mean(len);
  d = shifts(i)*sqrt(n); arlThy(i) = 1/(1 - Phi(3 - d) + Phi(-3 - d));
  fprintf('ARL, shift = %.1f sigma: simulated %.1f, theory %.1f samples\n', shifts(i), arlSim(i), arlThy(i));
end
figure('visible','off'); semilogy(shifts, arlSim, 'o-', shifts, arlThy, 's--', 'LineWidth',1.5);
xlabel('Mean shift (process sigmas)'); ylabel('Average run length (samples)'); legend('Simulated','Theory'); grid on;
title('x-bar chart: how fast does it detect a shift? (n = 6)');
print('-dpng','-r110','figures/macro_arl.png'); close;

%% ---------- Macro simulation 2: acceptance sampling by random sampling ----------
nsim = 200000; fprintf('\nMonte Carlo acceptance, n=100, c=1 (%d lots each):\n', nsim);
accSim = zeros(1,3); accThy = zeros(1,3); pq = [0.01 0.02 0.05];
for i = 1:3
  d = sum(rand(nsim,100) < pq(i), 2);          % defectives found in each sample
  accSim(i) = mean(d <= 1); accThy(i) = pacc(100,1,pq(i));
  fprintf('  p = %.2f: simulated P(accept) = %.4f, exact = %.4f\n', pq(i), accSim(i), accThy(i));
end

%% ---------- save machine-readable results for the report ----------
fid = fopen('simulation_results.csv','w');
fprintf(fid,'test,shift_or_p,simulated,reference\n');
fprintf(fid,'false_alarm,0,%.5f,0.0027\n', fa);
for i = 1:numel(shifts), fprintf(fid,'ARL,%.1f,%.2f,%.2f\n', shifts(i), arlSim(i), arlThy(i)); end
for i = 1:3, fprintf(fid,'acceptance,%.2f,%.4f,%.4f\n', pq(i), accSim(i), accThy(i)); end
fclose(fid);
fprintf('\nAll figures saved in ./figures; results in simulation_results.csv\n');

end

%% ---------- local functions ----------
function [xb, R, CLx, UCLx, LCLx, CLr, UCLr, LCLr] = xbarR(X, f)
  xb = mean(X,2); R = max(X,[],2) - min(X,[],2);
  CLx = mean(xb); CLr = mean(R);
  UCLx = CLx + f(2)*CLr; LCLx = CLx - f(2)*CLr;
  UCLr = f(5)*CLr; LCLr = f(4)*CLr;
end
function plotXR(xb, R, CLx, UCLx, LCLx, CLr, UCLr, LCLr, ttl, fn, hi)
  figure('visible','off'); k = numel(xb);
  subplot(2,1,1); plot(1:k, xb, '-o','LineWidth',1.3); hold on;
  if ~isempty(hi), plot(hi, xb(hi), 'rs','MarkerSize',9,'LineWidth',1.5); end
  plot([1 k],[CLx CLx],'g-'); plot([1 k],[UCLx UCLx],'r--'); plot([1 k],[LCLx LCLx],'r--');
  title([ttl ' - x-bar chart']); ylabel('x-bar'); grid on;
  subplot(2,1,2); plot(1:k, R, '-o','LineWidth',1.3); hold on;
  plot([1 k],[CLr CLr],'g-'); plot([1 k],[UCLr UCLr],'r--'); plot([1 k],[LCLr LCLr],'r--');
  title('R chart'); xlabel('Sample'); ylabel('Range'); grid on;
  print('-dpng','-r110',fn); close;
end
function plotP(p, CL, UCL, LCL, ttl, fn)
  figure('visible','off'); k = numel(p);
  plot(1:k, p, '-o','LineWidth',1.3); hold on;
  plot([1 k],[CL CL],'g-'); plot([1 k],[UCL UCL],'r--'); plot([1 k],[LCL LCL],'r--');
  title(ttl); xlabel('Sample'); ylabel('Fraction defective'); grid on;
  print('-dpng','-r110',fn); close;
end
