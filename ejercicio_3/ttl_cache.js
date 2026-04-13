const { TTLCache } = require("./src/cache/ttl_cache");

async function main() {
  const cache = new TTLCache({ maxSize: 2 });
  cache.set("user:42", { nombre: "Ana" }, 60_000);
  console.log("valor directo:", cache.get("user:42"));

  let totalInvocaciones = 0;
  const respuesta = await Promise.all([
    cache.getOrFetch(
      "api:weather",
      async () => {
        totalInvocaciones += 1;
        return { clima: "soleado" };
      },
      30_000
    ),
    cache.getOrFetch(
      "api:weather",
      async () => {
        totalInvocaciones += 1;
        return { clima: "soleado" };
      },
      30_000
    ),
  ]);

  console.log("respuesta concurrente:", respuesta);
  console.log("fetchFn ejecutado:", totalInvocaciones, "vez/veces");
}

if (require.main === module) {
  main();
}

module.exports = { TTLCache };
