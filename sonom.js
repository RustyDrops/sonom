// SoNoM v3.0 - System One N-O Model. Real trained weights (42 parameters, 9 features).
// Works in browsers (global SoNoM) and Node (module.exports). No server, no API key, no fetch needed.
(function (root) {
  const W1 = [[-0.2010656703665808, 0.6111118145378199, -0.30437391172205364], [-0.8983300118672018, -0.608533766895313, 0.08210231993746946], [-0.19223054779269172, 0.4586104704285855, 2.0287699936242176], [-0.5222486374883375, -1.1533384323107736, 0.3116336175480647], [-1.3072994146231793, 0.6814023364523177, -0.47456085508380247], [-0.2445969432371136, 1.5273190837051995, 1.6595078704589612], [0.1728159994601837, 1.3010896407948835, 1.7853414220001431], [3.055057254270094, -0.9991098858126245, -0.6533639851357637], [-0.10744527023657015, -0.19254589347942513, -1.285236788203779]]; const B1 = [-0.7955661960398888, -0.9208867714092115, -2.470869738793245];
  const W2 = [[-2.8714209849716807, -1.1412617564217926, 4.0126827413934745], [-0.743842145478627, 2.288524042952992, -1.5446818974743577], [-2.62166921918336, 3.948878386664755, -1.3272091674813864]]; const B2 = [0.11555415676829733, -0.1624498145291392, 0.0468956577608424];
  function feats(s){s=String(s==null?"":s);const low=s.toLowerCase(),L=Math.max(1,s.length),wc=s.trim()?s.trim().split(/\s+/).length:0;
let up=0,vow=0; for(const c of s) if(c>='A'&&c<='Z')up++; for(const c of low) if('aeiou'.includes(c))vow++;
const hw=w=>new RegExp('\\b'+w+'\\b').test(low);
const sixnine=(hw('six')||hw('6'))&&(hw('nine')||hw('9'))?1:0, ultimate=hw('ultimate')&&hw('everything')?1:0;
const toks=s.split(/\s+/).map(t=>t.replace(/^[^A-Za-z0-9]+|[^A-Za-z0-9]+$/g,'')).filter(t=>t.length);
const is42=/\b42\b/.test(s)&&toks.length<=4?1:0;
return [Math.min(L/100,1),Math.min(wc/20,1),s.includes('?')?1:0,up/L,vow/L,sixnine,ultimate,is42,s.includes('!')?1:0];}
const LABELS=["No","42","The Answer to the Ultimate Question of Life, the Universe, and Everything"];
function infer(s){const x=feats(s),h=[]; for(let j=0;j<3;j++){let t=B1[j]; for(let i=0;i<9;i++)t+=x[i]*W1[i][j]; h.push(Math.tanh(t));}
let z=B2.slice(); for(let j=0;j<3;j++) for(let k=0;k<3;k++) z[k]+=h[j]*W2[j][k];
const mx=Math.max(...z), ex=z.map(v=>Math.exp(v-mx)), tot=ex.reduce((a,b)=>a+b,0);
let bi=0; for(let k=1;k<3;k++) if(ex[k]>ex[bi]) bi=k;
return {answer:LABELS[bi],confidence:ex[bi]/tot};}
  const api = { predict: infer, ask: infer, version: "3.0.0" };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.SoNoM = api;
})(typeof window !== "undefined" ? window : globalThis);
