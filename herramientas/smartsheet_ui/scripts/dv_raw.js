// /run: configuración cruda (como la guarda Smartsheet) de una Dynamic View; sólo lectura.
// arg = { id: "<id de vista>" }. Sirve para copiar ajustes (filtro, filas nuevas, comentarios)
// a otra vista con dv_apply.js (`config`). Los accesos se omiten: pueden traer correos.
if (!page.url().startsWith("https://app.smartsheet.com/")) {
  await page.goto("https://app.smartsheet.com/dynamicview/", { waitUntil: "load" });
  await page.waitForTimeout(5000);
}
return JSON.stringify(
  await page.evaluate(async (id) => {
    const r = await fetch(`/dynamicview/api/views/${id}?include=config,form,filters`, { credentials: "include" });
    if (!r.ok) return { error: r.status };
    const view = await r.json();
    const config = { ...view.config };
    delete config.displayedFields;
    return { name: view.name, config, filters: view.filters };
  }, arg.id),
);
