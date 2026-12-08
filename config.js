// Supabase (projeto bnylrpiergegduvtseab, tabela kiste_vitrine_votos: anon só insere e lê)
window.SB = {
  url: "https://bnylrpiergegduvtseab.supabase.co/rest/v1/kiste_vitrine_votos",
  key: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImJueWxycGllcmdlZ2R1dnRzZWFiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTM1NjgyNjMsImV4cCI6MjEwOTE0NDI2M30.2iEqQBJTvjKiPRL4N6UuH83VST9S5bhHzq8PiRTOJbQ",
  lote: "dez-2026",
};
window.sbHeaders = () => ({ apikey: SB.key, Authorization: "Bearer " + SB.key, "Content-Type": "application/json" });
window.lerVotos = async () => {
  const r = await fetch(`${SB.url}?lote=eq.${SB.lote}&select=*&order=criado_em.desc`, { headers: sbHeaders() });
  if (!r.ok) throw new Error("leitura " + r.status);
  return r.json();
};
window.ROTULO = { aprovado: "Aprovado", ajuste: "Pedir ajuste", recusado: "Recusado" };
