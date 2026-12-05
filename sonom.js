// SoNoM v3.1 - System One N-O Model. Real trained weights (42 parameters, 9 features).
// Works in browsers (global SoNoM) and Node (module.exports). No server, no API key, no fetch needed.
(function (root) {
  const W1 = [[-0.193823950386877, 0.64763789616167, -0.6236982873178033], [-0.8833584853909725, -0.5894619796169891, -0.03300288835324153], [-0.2859155703360696, 0.03448105325707561, 2.5198153022686003], [-0.5396466525772634, -1.1101216416826687, 0.2508584080942438], [-1.3044265392924626, 0.836533032379788, -0.6063795717245679], [-0.2566564384299051, 1.420447063204037, 1.4357955147421757], [0.22073355993999583, 1.290482943076992, 1.7586718072621481], [2.984445588012544, -1.1653152755161984, -0.58887578596328], [-0.11190130552423981, -0.12077490107913041, -1.2804067992120636]]; const B1 = [-0.7532680193114656, -0.44384593814926754, -2.7611891695049464];
  const W2 = [[-2.776665736253197, -1.1256804526665214, 3.902346188919729], [-0.38226149160947276, 1.9852063030376241, -1.6029448114281482], [-2.9712325496071506, 4.27936743129675, -1.308134881689606]]; const B2 = [0.003349486520777576, -0.09582260920530873, 0.09247312268453123];
  function feats(s){s=String(s==null?"":s);const low=s.toLowerCase(),L=Math.max(1,s.length),wc=s.trim()?s.trim().split(/\s+/).length:0;
let up=0,vow=0; for(const c of s) if(c>='A'&&c<='Z')up++; for(const c of low) if('aeiou'.includes(c))vow++;
const hw=w=>new RegExp('\\b'+w+'\\b').test(low);
const sixnine=(hw('six')||hw('6'))&&(hw('nine')||hw('9'))?1:0, ultimate=hw('everything')&&(hw('ultimate')||hw('meaning')||(hw('life')&&hw('universe')))?1:0;
const toks=s.split(/\s+/).map(t=>t.replace(/^[^A-Za-z0-9]+|[^A-Za-z0-9]+$/g,'')).filter(t=>t.length);
const is42=/\b42\b/.test(s)&&toks.length<=4?1:0;
return [Math.min(L/100,1),Math.min(wc/20,1),s.includes('?')?1:0,up/L,vow/L,sixnine,ultimate,is42,s.includes('!')?1:0];}
const LABELS=["No","42","The Answer to the Ultimate Question of Life, the Universe, and Everything"];
function infer(s){const x=feats(s),h=[]; for(let j=0;j<3;j++){let t=B1[j]; for(let i=0;i<9;i++)t+=x[i]*W1[i][j]; h.push(Math.tanh(t));}
let z=B2.slice(); for(let j=0;j<3;j++) for(let k=0;k<3;k++) z[k]+=h[j]*W2[j][k];
const mx=Math.max(...z), ex=z.map(v=>Math.exp(v-mx)), tot=ex.reduce((a,b)=>a+b,0);
let bi=0; for(let k=1;k<3;k++) if(ex[k]>ex[bi]) bi=k;
return {answer:LABELS[bi],confidence:ex[bi]/tot};}
  const api = { predict: infer, ask: infer, version: "3.1.0" };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.SoNoM = api;
})(typeof window !== "undefined" ? window : globalThis);
