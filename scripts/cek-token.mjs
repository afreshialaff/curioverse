// Cek masa berlaku token. Hanya mencetak status dan tanggal, tidak pernah tokennya.
const E = process.env, tgl = (s) => s ? new Date(s * 1000).toISOString().slice(0, 10) : "tidak kedaluwarsa";
const aman = (j) => { const e = j?.error || {}; return `kode ${e.code ?? "-"}/${e.error_subcode ?? "-"} ${e.type || ""}`; };
async function get(u) { try { const r = await fetch(u); return await r.json(); } catch { return { error: { type: "jaringan" } }; } }
async function debug(nama, tok) {
  const j = await get(`https://graph.facebook.com/debug_token?input_token=${tok}&access_token=${tok}`);
  const d = j.data; if (!d) return console.log(`${nama}: debug tidak tersedia (${aman(j)})`);
  console.log(`${nama}: valid=${d.is_valid} tipe=${d.type} habis=${tgl(d.expires_at)} akses_data_habis=${tgl(d.data_access_expires_at)}`);
}
if (E.FB_PAGE_TOKEN) await debug("Facebook", E.FB_PAGE_TOKEN);
if (E.IG_ACCESS_TOKEN) {
  const t = E.IG_ACCESS_TOKEN, j = await get(`https://graph.instagram.com/me?fields=username&access_token=${t}`);
  console.log(`Instagram: jenis=${t.startsWith("IG") ? "Instagram Login" : "Facebook Login"} login=${j.username ? "berhasil" : "gagal " + aman(j)}`);
  if (!t.startsWith("IG")) await debug("Instagram", t);
}
if (E.THREADS_ACCESS_TOKEN) {
  const t = E.THREADS_ACCESS_TOKEN, j = await get(`https://graph.threads.net/v1.0/me?fields=username&access_token=${t}`);
  console.log(`Threads: login=${j.username ? "berhasil" : "gagal " + aman(j)}`);
  const d = (await get(`https://graph.threads.net/v1.0/debug_token?input_token=${t}&access_token=${t}`)).data;
  if (d) console.log(`Threads: valid=${d.is_valid} habis=${tgl(d.expires_at)}`);
}
console.log("GH_SECRETS_PAT terisi:", E.ADA_PAT === "true");
