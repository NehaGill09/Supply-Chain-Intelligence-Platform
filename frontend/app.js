const money = n => new Intl.NumberFormat("en-US",{style:"currency",currency:"USD",maximumFractionDigits:0}).format(n);
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const riskClass = r => String(r).toLowerCase();
async function get(url){const res=await fetch(url);if(!res.ok)throw new Error("API request failed: "+url);return res.json()}
async function renderInventory(q=""){
 const data=await get("/api/inventory?q="+encodeURIComponent(q));
 document.querySelector("#inventory-body").innerHTML=data.items.map(r=>{
  const cover=r.avg_daily_demand>0?(r.on_hand/r.avg_daily_demand).toFixed(1):"—";
  return `<tr><td>${esc(r.sku)}<span class="product-name">${esc(r.product)}</span></td><td>${esc(r.warehouse)}</td><td>${r.on_hand.toLocaleString()}</td><td>${r.reorder_point}</td><td>${cover} days</td><td><span class="status ${riskClass(r.risk)}">${esc(r.risk)}</span></td></tr>`;
 }).join("");
}
async function render(){
 try{
  const [k,rec,sup,fc]=await Promise.all([get("/api/kpis"),get("/api/reorder"),get("/api/suppliers"),get("/api/forecast/"+encodeURIComponent(document.querySelector("#forecast-sku").value)+"?days=14")]);
  document.querySelector("#value").textContent=money(k.inventory_value);
  document.querySelector("#skus").textContent=k.sku_count;
  document.querySelector("#low").textContent=k.low_stock;
  document.querySelector("#critical").textContent=k.critical_skus;
  await renderInventory(document.querySelector("#search").value);
  document.querySelector("#reorder-list").innerHTML=rec.items.slice(0,5).map(r=>`<div class="reorder-item"><div><b>${esc(r.sku)} · ${esc(r.product)}</b><small>${esc(r.warehouse)} · ${esc(r.risk)} priority</small></div><div class="qty">+${r.recommended_qty} units<small>${money(r.estimated_cost)} est.</small></div></div>`).join("")||"<p>No replenishment actions needed.</p>";
  document.querySelector("#supplier-list").innerHTML=sup.items.map(s=>`<div class="supplier-item"><div><b>${esc(s.supplier)}</b><small>${s.on_time_pct}% on-time · ${s.defect_pct}% defect</small></div><div class="score ${riskClass(s.risk_level)}">${s.risk_score}<small> /100</small></div></div>`).join("");
  const vals=fc.forecast.map(x=>x.predicted_units),max=Math.max(...vals,1);
  document.querySelector("#forecast-chart").innerHTML=vals.map((v,i)=>`<div class="bar" style="height:${Math.max(20,Math.round(v/max*100))}%"><span>${i+1}</span></div>`).join("");
 }catch(e){console.error(e);document.querySelector("#inventory-body").innerHTML='<tr><td colspan="6">Unable to load data. Check that the API server is running.</td></tr>'}
}
document.querySelector("#search").addEventListener("input",e=>renderInventory(e.target.value).catch(console.error));
document.querySelector("#refresh").addEventListener("click",render);
document.querySelector("#forecast-sku").addEventListener("change",render);
render();
