// SoNoM v2.1 - System One N-O Model. Real trained weights (42 parameters, 7 features, 100% held-out accuracy).
// Works in browsers (global SoNoM) and Node (module.exports). No server, no API key, no fetch needed.
(function (root) {
  const W1 = [[0.1963278929433213, 0.1883663175509531, 0.1960143997298193, -0.5320008226884393], [0.020768261178646212, -0.4389200950737417, 0.3710998124525086, 0.5476375415203794], [-1.6448695231544481, -0.7708220504672724, 0.6382591184262506, 1.3981179009738385], [0.2842682450772537, -0.39548126951106594, 0.09135916498753704, 0.1707505750302773], [-0.044552104378160054, -0.06053708567563855, -0.275464864014951, -1.1173685778221536], [-1.1037612105265757, 0.06054043279335755, -1.5807547876462376, 0.3910989651239043], [-0.2691146581727633, -0.21695772056205218, -2.1954765057563184, 0.7169080939349838]]; const B1 = [2.2524187996755933, 0.648448827235862, 1.9339667629068276, -1.6695808855495955];
  const W2 = [[2.27613747957046, -2.2761374795704605], [0.6990149195045091, -0.6990149195045088], [2.378390218920619, -2.3783902189206176], [-1.9029225176148787, 1.90292251761488]]; const B2 = [1.5279735446062401, -1.527973544606241];
  function feats(s){s=String(s==null?"":s);const low=s.toLowerCase(),L=Math.max(1,s.length),words=Math.max(1,s.trim()?s.trim().split(/\s+/).length:1);
let up=0,vow=0; for(const c of s) if(c>='A'&&c<='Z')up++; for(const c of low) if('aeiou'.includes(c))vow++;
const marri=/\b(marry|married|marrying|marriage)\b/.test(low)?1:0, me=/\bme\b/.test(low)?1:0;
return [Math.min(L/100,1),Math.min(words/20,1),s.includes('?')?1:0,up/L,vow/L,marri,me];}
function infer(s){const x=feats(s),h=[]; for(let j=0;j<4;j++){let t=B1[j]; for(let i=0;i<7;i++)t+=x[i]*W1[i][j]; h.push(Math.tanh(t));}
let z=[B2[0],B2[1]]; for(let j=0;j<4;j++){z[0]+=h[j]*W2[j][0]; z[1]+=h[j]*W2[j][1];}
const mx=Math.max(...z),e0=Math.exp(z[0]-mx),e1=Math.exp(z[1]-mx),pN=e0/(e0+e1),pY=e1/(e0+e1);
return pY>pN?{answer:"42",confidence:pY}:{answer:"No",confidence:pN};}
  const api = { predict: infer, ask: infer, version: "2.1.0" };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.SoNoM = api;
})(typeof window !== "undefined" ? window : globalThis);
