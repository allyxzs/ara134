"""UI: roxo escuro, vidro fosco, neon roxo claro.

Herói = cartão-pergunta grande, um por vez, com a escada de Bloom
como pílulas e navegação anterior/próxima.
"""

PAGINA = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 134 — Perguntas Poderosas</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;
background:radial-gradient(900px 520px at 50% -12%,#4c2a85 0,transparent 58%),
radial-gradient(640px 420px at 108% 112%,#2c1850 0,transparent 55%),#150f20;color:#f1ebff;min-height:100vh}
header{max-width:1020px;margin:0 auto;padding:30px 22px 4px;text-align:center}
h1{margin:0;font-size:34px;letter-spacing:-.5px}h1 .n{color:#c4b5fd}
.sub{color:#b3a8cc;margin:8px auto 0;max-width:620px;line-height:1.5}
main{max-width:1020px;margin:0 auto;padding:18px 22px 40px}
.vidro{background:linear-gradient(160deg,#ffffff14,#ffffff05);border:1px solid #ffffff22;
border-radius:22px;padding:20px;backdrop-filter:blur(12px);box-shadow:0 18px 40px #0009}
.entrada{display:grid;grid-template-columns:1.4fr 1fr auto;gap:12px;align-items:end}
@media(max-width:760px){.entrada{grid-template-columns:1fr}}
label{font-size:12px;text-transform:uppercase;letter-spacing:1.5px;color:#b3a8cc;display:block;margin-bottom:6px}
input{width:100%;background:#100a1c99;border:1px solid #ffffff24;border-radius:13px;
color:#f1ebff;padding:12px 14px;font:16px inherit}
input:focus{outline:2px solid #a78bfa99}
button{background:linear-gradient(135deg,#a78bfa,#7c5cf0);border:0;border-radius:999px;
color:#1c0f3d;font:700 15px inherit;padding:12px 24px;cursor:pointer;box-shadow:0 6px 22px #8b7cf655}
button:hover{filter:brightness(1.1)}
button.sec{background:#ffffff12;color:#f1ebff;box-shadow:none;border:1px solid #ffffff2a;padding:10px 18px}
.escada{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin:20px 0 6px}
.degrau{border:1px solid #ffffff26;background:#ffffff0d;border-radius:999px;
padding:8px 16px;font-size:14px;color:#cfc4ee;cursor:pointer}
.degrau.ativo{background:linear-gradient(135deg,#c4b5fd,#8b7cf6);color:#1c0f3d;font-weight:700;
border-color:transparent;box-shadow:0 0 22px #a78bfa66}
.cartao{margin-top:14px;text-align:center;padding:44px 34px 30px;position:relative;overflow:hidden}
.cartao:before{content:"?";position:absolute;right:6px;top:-46px;font-size:210px;font-weight:800;
color:#a78bfa14;pointer-events:none}
.nivel-tag{display:inline-block;border:1px solid #a78bfa77;background:#a78bfa1f;color:#d6c9ff;
border-radius:999px;padding:6px 16px;font-size:13px;letter-spacing:2px;text-transform:uppercase}
#pergunta{font-size:clamp(24px,4.2vw,38px);line-height:1.3;font-weight:700;margin:22px auto 14px;max-width:760px}
#seguimento{color:#b3a8cc;font-size:16px}
.nav{display:flex;gap:12px;justify-content:center;align-items:center;margin-top:26px;flex-wrap:wrap}
#contador{font-size:15px;color:#b3a8cc;min-width:92px}
.grade{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin-top:16px}
.num{font-size:40px;font-weight:800;line-height:1;color:#d6c9ff}
.rotulo{color:#b3a8cc;font-size:12px;text-transform:uppercase;letter-spacing:1.5px;margin-top:6px}
.lista{margin-top:16px}
.lista h2{margin:0 0 12px;font-size:15px;text-transform:uppercase;letter-spacing:2px;color:#b3a8cc}
.item{display:flex;gap:12px;padding:10px 6px;border-bottom:1px solid #ffffff14;line-height:1.45;cursor:pointer}
.item:hover{background:#ffffff08}.item .tag{color:#c4b5fd;font-weight:700;white-space:nowrap}
footer{max-width:1020px;margin:0 auto;padding:0 22px 34px;color:#8f83ad;font-size:13px;text-align:center}
</style></head><body>
<header>
<h1><span class="n">134</span> Perguntas Poderosas</h1>
<p class="sub">Perguntas que destravam o aprendizado, degrau a degrau na escada de
Bloom — de lembrar a criar. Tudo gerado aqui, sem sair da máquina.</p>
</header>
<main>
<section class="vidro entrada">
<div><label for="tema">Tema</label><input id="tema" value="fotossíntese"></div>
<div><label for="contexto">Contexto</label><input id="contexto" value="horta da escola"></div>
<button id="gerar">Gerar perguntas</button>
</section>
<nav class="escada" id="escada" aria-label="Níveis de Bloom"></nav>
<section class="vidro cartao">
<span class="nivel-tag" id="tag">Lembrar</span>
<p id="pergunta">…</p>
<p id="seguimento"></p>
<div class="nav">
<button class="sec" id="anterior">← Anterior</button>
<span id="contador">– / –</span>
<button class="sec" id="proxima">Próxima →</button>
<button class="sec" id="copiar">Copiar pergunta</button>
</div>
</section>
<section class="grade" id="numeros"></section>
<section class="vidro lista"><h2>Todas as perguntas</h2><div id="lista"></div></section>
</main>
<footer>ARA 134 · taxonomia de Bloom revisada · geração local e determinística · 127.0.0.1:1340</footer>
<script>
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){
return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})};
var dados=null,atual=0,nivelFiltro="todos";
var NIVEIS=[["todos","Todos"],["lembrar","Lembrar"],["entender","Entender"],
["aplicar","Aplicar"],["analisar","Analisar"],["avaliar","Avaliar"],["criar","Criar"]];
function visiveis(){return dados.perguntas.filter(function(p){
  return nivelFiltro==="todos"||p.nivel===nivelFiltro})}
function desenharEscada(){
  document.getElementById("escada").innerHTML=NIVEIS.map(function(n){
    return '<button class="degrau'+(n[0]===nivelFiltro?" ativo":"")+'" data-n="'+n[0]+'">'+n[1]+"</button>"}).join("");
  document.querySelectorAll(".degrau").forEach(function(b){
    b.onclick=function(){nivelFiltro=b.dataset.n;atual=0;desenharEscada();desenhar()}});
}
function desenhar(){
  var lista=visiveis();if(!lista.length)return;
  atual=Math.max(0,Math.min(atual,lista.length-1));
  var p=lista[atual];
  document.getElementById("tag").textContent=p.rotulo+" · pergunta "+p.numero;
  document.getElementById("pergunta").textContent=p.pergunta;
  document.getElementById("seguimento").textContent="Seguimento socrático: "+p.seguimento;
  document.getElementById("contador").textContent=(atual+1)+" / "+lista.length;
  document.getElementById("lista").innerHTML=lista.map(function(q,i){
    return '<div class="item" data-i="'+i+'"><span class="tag">'+esc(q.rotulo)+"</span><span>"+esc(q.pergunta)+"</span></div>"}).join("");
  document.querySelectorAll(".item").forEach(function(el){
    el.onclick=function(){atual=Number(el.dataset.i);desenhar()}});
  document.getElementById("numeros").innerHTML=
    '<div class="vidro"><div class="num">'+dados.total+'</div><div class="rotulo">perguntas geradas</div></div>'+
    Object.keys(dados.por_nivel).map(function(n){
      var rot=NIVEIS.filter(function(x){return x[0]===n})[0][1];
      return '<div class="vidro"><div class="num">'+dados.por_nivel[n]+'</div><div class="rotulo">'+rot+"</div></div>"}).join("");
}
function gerar(){
  fetch("/api/perguntas",{method:"POST",headers:{"content-type":"application/json"},
    body:JSON.stringify({tema:document.getElementById("tema").value,
      contexto:document.getElementById("contexto").value,nivel:"todos",quantidade:18})})
  .then(function(r){return r.json()}).then(function(d){
    if(d.erro){document.getElementById("pergunta").textContent=d.erro;return}
    dados=d;atual=0;desenharEscada();desenhar()});
}
document.getElementById("gerar").onclick=gerar;
document.getElementById("anterior").onclick=function(){atual--;desenhar()};
document.getElementById("proxima").onclick=function(){atual++;desenhar()};
document.getElementById("copiar").onclick=function(){
  var lista=visiveis();if(lista.length&&navigator.clipboard)
    navigator.clipboard.writeText(lista[atual].pergunta)};
fetch("/api/demo").then(function(r){return r.json()}).then(function(d){
  dados=d;desenharEscada();desenhar()});
</script></body></html>
"""
