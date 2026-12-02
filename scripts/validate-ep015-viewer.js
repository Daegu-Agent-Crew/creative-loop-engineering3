const fs=require("fs");
const doc=fs.readFileSync("docs/episodes/EP015/index.html","utf8");
const imgs=(doc.match(/<img/g)||[]).length;
const secs=(doc.match(/class="page"/g)||[]).length;
const figs=(doc.match(/<figure/g)||[]).length;
const pngRefs=(doc.split("assets/p").length-1);
const dial=(doc.match(/class="t dial"/g)||[]).length;
console.log("img:",imgs,"sections:",secs,"figures:",figs,"pngRefs:",pngRefs,"dialDivs:",dial);
if(imgs!==45||secs!==15||figs!==45||pngRefs!==45){console.error("VALIDATION FAIL");process.exit(1);}
console.log("VIEWER OK");
