% Regenerate the mEPSC values of S1 Data (pbio.3001432.s007.xlsx) in MATLAB or GNU Octave.
% Same recipe as replay.py: the default Mersenne Twister stream (seed 5489), 1022 draws in order,
% each column = a + b*u over a consecutive slice. Last line: 'N of N ...'.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));   % MATLAB's default stream, as a state vector
else
  rng('default');
end
u = rand(1022, 1);

ok = 0; n = 0;

% Fig 9F, 'MOV10 RNAi #2': stream positions 878-889 (0-based)
pub = [6.59773528649611, 6.60448605716828, 6.57359394679247, 6.61116805667296, 6.63385453482762, 6.65807533514234, 6.76295238844133, 6.76204336001945, 6.6765144541083, 6.70547680307191, 7.26076895865771, 7.0966598180101]';
g = 6.4883 + 0.865102 * u(879:890);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 9F MOV10 RNAi #2: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 9F, 'Control RNAi': stream positions 890-901 (0-based)
pub = [11.2338957500258, 10.7119567221683, 10.7507498186792, 10.561425701686, 11.7372208908713, 11.4461231264504, 11.2367788557787, 10.8932842683248, 10.6863308302848, 11.327738711542, 11.8414308332256, 10.692274738102]';
g = 10.4527 + 1.4056908661 * u(891:902);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 9F Control RNAi: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 9F, 'MOV10 RNAi #1': stream positions 902-914 (0-based)
pub = [7.38970808591603, 7.56760154722485, 7.15449436239747, 7.93526783711823, 7.57475405443792, 8.3175774519727, 7.57449254198456, 7.85410120039698, 7.25735383234327, 7.54782423731659, 7.26601023367039, 8.02998983531668, 8.17459923160449]';
g = 7.0598 + 1.279744 * u(903:915);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 9F MOV10 RNAi #1: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 9G, 'Control RNAi': stream positions 915-926 (0-based)
pub = [5.81637926543012, 6.06439146946837, 5.77442531000232, 5.94962627108984, 6.17321584935033, 5.99916136347225, 5.80492143495693, 5.77818624458675, 5.89181133108738, 5.86962463981014, 5.82292081358345, 5.97014082896877]';
g = 5.5565 + 0.740868 * u(916:927);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 9G Control RNAi: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 9G, 'MOV10 RNAi #2': stream positions 927-938 (0-based)
pub = [6.89264388684619, 6.13830851866302, 6.15021108203248, 5.42841761767429, 5.19032215448428, 5.82029984099671, 5.88509968787409, 6.68200776183476, 7.40086828254946, 7.35060056340369, 6.2178442802638, 5.70246702552389]';
g = 5.1324 + 2.370554 * u(928:939);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 9G MOV10 RNAi #2: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 9G, 'MOV10 RNAi #1': stream positions 939-951 (0-based)
pub = [5.51413334867237, 5.51097102311457, 5.49804698967805, 5.50015052659167, 5.05888527713323, 5.45716484623811, 5.30612536172321, 5.13239360008384, 5.05376412941903, 5.55542294276593, 5.10668748719729, 5.09877238488114, 5.44638989516268]';
g = 4.9856 + 0.69189 * u(940:952);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 9G MOV10 RNAi #1: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 7E, 'Vehicle': stream positions 952-960 (0-based)
pub = [11.3212343300803, 10.8116655257407, 11.0627121149103, 10.3221424260545, 11.4008970395293, 10.8444730520798, 11.0317353570317, 10.1643113724254, 11.2063473397167]';
g = 10.115 + 1.348668 * u(953:961);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 7E Vehicle: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 7E, 'Bicuculline': stream positions 961-968 (0-based)
pub = [7.23403875054772, 6.68290401477467, 7.03796460949681, 6.86325609242537, 7.05673615879499, 6.92731841984007, 6.94153690005964, 6.73600701574345]';
g = 6.5775 + 0.877 * u(962:969);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 7E Bicuculline: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 7E, 'Rapamycin': stream positions 969-977 (0-based)
pub = [10.9185009590886, 10.5452386977392, 11.9806512243231, 11.5515631481944, 11.994856841644, 10.7724796910182, 11.9765532924303, 11.7755958674057, 11.4302860856893]';
g = 10.5126 + 1.589358 * u(970:978);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 7E Rapamycin: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 7E, 'Bicuculline+Rapamycin': stream positions 978-986 (0-based)
pub = [9.61562916933632, 9.3820945296019, 10.0149342539652, 9.34504038429664, 9.13447166740824, 10.0346275664011, 9.91156632567158, 9.96790790930369, 9.87425985195273]';
g = 9.0523 + 1.28019 * u(979:987);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 7E Bicuculline+Rapamycin: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 7F, 'Vehicle': stream positions 987-995 (0-based)
pub = [4.46634323760443, 4.45038981436316, 4.69030301802168, 4.4090293151019, 4.68940043191597, 4.67503746242557, 4.71067683415393, 4.51517905231047, 4.58851302331782]';
g = 4.23 + 0.564 * u(988:996);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 7F Vehicle: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 7F, 'Bicuculline': stream positions 996-1003 (0-based)
pub = [5.63956417379195, 5.30127237542532, 5.04505259907872, 5.58341167576414, 5.42621370279468, 5.24195272040292, 5.67033418125435, 5.15459726310241]';
g = 5.005 + 0.667334 * u(997:1004);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 7F Bicuculline: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 7F, 'Rapamycin': stream positions 1004-1012 (0-based)
pub = [5.99217899949874, 5.90196621213922, 5.48807611616314, 5.02226935237939, 4.79977658083795, 5.55245017195697, 5.10193783014381, 6.13155362840594, 5.45598539452809]';
g = 4.752 + 1.9008 * u(1005:1013);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 7F Rapamycin: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 7F, 'Bicuculline+Rapamycin': stream positions 1013-1021 (0-based)
pub = [5.19558686775355, 5.12511136829074, 5.01794815066569, 4.75912692164804, 5.27163941168485, 4.81721628604907, 5.25010015659402, 4.78993257067298, 4.88829021450193]';
g = 4.643 + 0.656622 * u(1014:1022);
k = abs(pub - g) <= 1e-12;
fprintf('Fig 7F Bicuculline+Rapamycin: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 10B, 'Control RNAi': stream positions 890-901 (0-based)
pub = [11.2339, 10.71196, 10.75075, 10.56143, 11.73722, 11.44612, 11.23678, 10.89328, 10.68633, 11.32774, 11.84143, 10.69228]';
g = 10.4527 + 1.405693 * u(891:902);
k = abs(pub - round(g * 1e5) / 1e5) <= 1e-9;
fprintf('Fig 10B Control RNAi: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 10C, 'Control RNAi': stream positions 915-926 (0-based)
pub = [5.816379, 6.064392, 5.774426, 5.949626, 6.173216, 5.999161, 5.804922, 5.778186, 5.891811, 5.869625, 5.822921, 5.970141]';
g = 5.5565003 + 0.7408677 * u(916:927);
k = abs(pub - round(g * 1e6) / 1e6) <= 1e-9;
fprintf('Fig 10C Control RNAi: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 11B, 'Control RNAi': stream positions 890-901 (0-based)
pub = [11.2339, 10.71196, 10.75075, 10.56143, 11.73722, 11.44612, 11.23678, 10.89328, 10.68633, 11.32774, 11.84143, 10.69228]';
g = 10.4527 + 1.405693 * u(891:902);
k = abs(pub - round(g * 1e5) / 1e5) <= 1e-9;
fprintf('Fig 11B Control RNAi: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

% Fig 11C, 'Control RNAi': stream positions 915-926 (0-based)
pub = [5.816379, 6.064392, 5.774426, 5.949626, 6.173216, 5.999161, 5.804922, 5.778186, 5.891811, 5.869625, 5.822921, 5.970141]';
g = 5.5565003 + 0.7408677 * u(916:927);
k = abs(pub - round(g * 1e6) / 1e6) <= 1e-9;
fprintf('Fig 11C Control RNAi: %d of %d\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

fprintf('%d of %d cells reproduced in MATLAB/Octave.\n', ok, n);
