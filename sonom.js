// SoNoM v6.7 - System One N-O Model. Real trained weights (42 parameters, 9 features).
// Works in browsers (global SoNoM) and Node (module.exports). No server, no API key, no fetch needed.
(function (root) {
  const W1 = [[0.06505515014057041, 0.4340198184394102, -0.050124705519125734], [-0.6267038048348408, -0.9080777336210205, 0.32425370383984964], [-0.12928026332730866, -0.1876989076071496, 0.005452945464326846], [-0.6208952535316732, -0.815677503004785, 0.04082723741916714], [-1.1670872701485984, 1.0568875361220844, 0.17244109034755484], [-0.3347499415997734, 0.7368152819563699, -0.143468114426066], [1.4533777050813286, -0.8644924728409873, 2.796438923577945], [2.648906948043614, -1.5420947184730478, -0.7837226043397879], [-0.08834846338156226, 0.002154188635779863, -1.1673970487977712]]; const B1 = [-0.696215147900991, 0.5079130079212392, -1.167850975010071];
  const W2 = [[-3.1882333917977888, 0.08776321989772444, 3.1004701719000805], [1.555025826172046, -0.4633461591614164, -1.0916796670106326], [-2.010695264196435, 3.8697375213875658, -1.8590422571911285]]; const B2 = [0.15253181826408788, 0.5775752107466486, -0.7301070290107387];
  function feats(s){s=String(s==null?"":s);const low=s.toLowerCase(),L=Math.max(1,s.length),wc=s.trim()?s.trim().split(/\s+/).length:0;
let up=0,vow=0; for(const c of s) if(c>='A'&&c<='Z')up++; for(const c of low) if('aeiou'.includes(c))vow++;
const hw=w=>new RegExp('\\b'+w+'\\b').test(low);
const sixnine=(hw('six')||hw('6'))&&(hw('nine')||hw('9'))?1:0, ultimate=/^(what is|calculate) the meaning of life,? the universe,? and everything in it/.test(low)?1:0;
const toks=s.split(/\s+/).map(t=>t.replace(/^[^A-Za-z0-9]+|[^A-Za-z0-9]+$/g,'')).filter(t=>t.length);
const is42=/\b42\b/.test(s)&&toks.length<=4?1:0;
return [Math.min(L/100,1),Math.min(wc/20,1),s.includes('?')?1:0,up/L,vow/L,sixnine,ultimate,is42,s.includes('!')?1:0];}
const LABELS=["No","42","The Answer to the Ultimate Question of Life, the Universe, and Everything"];
function infer(s){const x=feats(s),h=[]; for(let j=0;j<3;j++){let t=B1[j]; for(let i=0;i<9;i++)t+=x[i]*W1[i][j]; h.push(Math.tanh(t));}
let z=B2.slice(); for(let j=0;j<3;j++) for(let k=0;k<3;k++) z[k]+=h[j]*W2[j][k];
const mx=Math.max(...z), ex=z.map(v=>Math.exp(v-mx)), tot=ex.reduce((a,b)=>a+b,0);
let bi=0; for(let k=1;k<3;k++) if(ex[k]>ex[bi]) bi=k;
return {answer:LABELS[bi],confidence:ex[bi]/tot};}
  const api = { predict: infer, ask: infer, version: "6.7.0" };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.SoNoM = api;
})(typeof window !== "undefined" ? window : globalThis);
