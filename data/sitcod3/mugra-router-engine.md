# sitcod3/mugra-router-engine

## Resumen

MUGRA Router Engine (MRE) v2.1 no es un modelo de lenguaje, sino un router de failover compatible con la API de OpenAI que expone un modelo virtual denominado `mugra-0.1-al` sobre varios pools de LLM gratuitos (Kilo, NVIDIA NIM, Agnes y rutas adicionales opcionales). Lo desarrolla el usuario de Hugging Face `sitcod3` y esta pensado para los agentes de navegador Dracull / Blessock.

El componente resuelve la disponibilidad y la tolerancia a fallos: encadena proveedores, aplica circuit breakers, ventanas de rate limit y telemetria Prometheus, y permite fijar la cadena en una ruta concreta (`kilo/super-vl`, `nvidia/super-vl`, `agnes/flash`, etc.). La version 2.1 anade proveedores personalizados seleccionables por el usuario (passthrough BYOK) y alias de carril de carga de trabajo.

Su relevancia radica en que desacopla la aplicacion cliente del proveedor concreto: el cliente pide `mugra-0.1-al` y el router decide que backend atiende la peticion, con persistencia de estado opcional mediante un dataset de Hugging Face. El repositorio publicado no contiene pesos ni codigo visible (tamano 0.0 GB), por lo que se trata de una ficha de servicio, no de un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: router/servicio de inferencia (contenedor Docker, SDK docker, puerto 7860) |
| Parametros totales | No disponible (no es un modelo con pesos propios) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del proveedor subyacente de cada ruta) |
| Tipos de cuantizacion | No disponible (depende del proveedor subyacente) |
| Idiomas soportados | No disponible (heredados del proveedor que atiende cada peticion) |
| Licencia | No disponible |
| Formato de pesos | No disponible (no se distribuyen pesos; el repo ocupa 0.0 GB) |

## Arquitectura y entrenamiento

MRE es un proxy HTTP escrito para desplegarse como Hugging Face Space con SDK Docker y `app_port: 7860`. Expone una superficie compatible con OpenAI: `POST /v1/chat/completions` (con streaming), `GET /v1/models`, `GET /health`, `GET /ready`, `GET /metrics` (formato Prometheus), `GET /admin/stats`, `POST /admin/reset`, `POST /admin/probe` y un panel de telemetria en `GET /`. La autenticacion se realiza con `Bearer ROUTER_MASTER_KEY` (o clave de admin para los endpoints administrativos).

El enrutado funciona como una cadena de failover sobre pools de claves (`KILO_API_KEYS`, `NVIDIA_API_KEYS`, `AGNES_API_KEYS` y `EXTRA_ROUTES` opcionales). Cada clave tiene su propio estado: las claves caidas se desactivan, se abren circuitos y se pueden rearmar con `/admin/reset`; `/admin/probe` lanza una peticion de 1 token por cada clave para comprobar salud. La persistencia de estado se configura con `HF_TOKEN` y `STATE_DATASET`.

La novedad de la v2.1 es el espacio de nombres `custom/<label>` para passthrough BYOK: el cliente envia `X-Custom-Base-Url`, `X-Custom-Model` y opcionalmente `X-Custom-Key`, y el router reenvia la peticion a cualquier endpoint compatible con OpenAI. La clave del usuario se reenvia literalmente y no se almacena. Incluye filtro SSRF (bloqueo de loopback, rangos privados, reservados y direcciones de metadata, con resolucion DNS comprobada; se relaja con `CUSTOM_ALLOW_PRIVATE=true` solo en LAN propias), ventana por endpoint (`CUSTOM_RPM`, 30/min por defecto), circuit breaker por endpoint y tope LRU (`CUSTOM_MAX_ENDPOINTS`, 64 por defecto). El espacio completo se desactiva con `CUSTOM_PROVIDERS=false`. No hay datos de entrenamiento porque no existe un modelo entrenado en este repositorio.

## Capacidades

- Enrutado con failover automatico entre multiples pools de proveedores de LLM, con desactivacion de claves y apertura/cierre de circuitos.
- API compatible con OpenAI para chat completions, incluido streaming.
- Modelo virtual `mugra-0.1-al` con cadenas predefinidas: `mugra-0.1-al`, `mugra-0.1-al-vision` (arranca en la primera ruta con vision, `super-vl`) y `mugra-0.1-al-fast` (arranca en la primera ruta lightning).
- Fijado de ruta por peticion (`kilo/super-vl`, `nvidia/super-vl`, `agnes/flash`, etc.).
- Passthrough BYOK a proveedores propios mediante el prefijo `custom/<label>`, con atribucion por usuario via cabecera `X-App-User`.
- Telemetria: metricas Prometheus en `/metrics`, JSON completo en `/admin/stats` y panel web en `/`.
- Sondas de salud y disponibilidad (`/health`, `/ready`) y prueba de 1 token por clave (`/admin/probe`).
- Alias de carril de trabajo configurables mediante la variable `MODEL_ALIASES`.
- Capacidades de vision, razonamiento o tool calling: no disponibles como capacidades propias del router; dependen del modelo subyacente que atienda la peticion.

## Casos de uso

- Alta disponibilidad para agentes de navegador: los agentes Dracull / Blessock consumen `mugra-0.1-al` y el router conmuta entre Kilo, NVIDIA NIM y Agnes cuando una clave agota cuota o falla, evitando que el agente se detenga por un error 429 o 5xx del proveedor.
- Pasarela unificada en aplicaciones con multiples proveedores: una aplicacion cliente integra un unico SDK compatible con OpenAI y el router decide el backend, reduciendo el codigo de integracion a una URL base y una clave.
- Bring-your-own-key en productos multi-tenant: el usuario final aporta su clave de OpenRouter u otro endpoint compatible via `X-Custom-Key`; el router la reenvia sin almacenarla y atribuye el consumo con `X-App-User`, lo que simplifica la facturacion por usuario.
- Monitorizacion operativa: el endpoint `/metrics` se raspa con Prometheus para construir paneles de latencia, tasa de error y consumo por ruta; `/admin/stats` ofrece el detalle por proveedor y por endpoint personalizado.
- Enrutado por capacidad: las peticiones que requieren vision se dirigen a `mugra-0.1-al-vision` (ruta `super-vl`) y las de baja latencia a `mugra-0.1-al-fast`, sin que el cliente tenga que conocer el catalogo de proveedores.
- Recuperacion automatica de claves: `/admin/probe` permite verificar de forma periodica cada clave con una peticion de 1 token y `/admin/reset` rearma las claves desactivadas y cierra los circuitos tras una incidencia.
- Despliegue en red privada con proveedores internos: con `CUSTOM_ALLOW_PRIVATE=true`, el router puede reenviar a endpoints en LAN propia, util en entornos de desarrollo o en instalaciones on-premise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El router no tiene metricas de calidad propias; su rendimiento depende del modelo y del proveedor que atiende cada peticion. Si se publican datos operativos, el autor los expone en tiempo real en `/metrics` y `/admin/stats`, no en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica. El router no ejecuta modelos; solo reenvia peticiones HTTP a proveedores externos.
- GPU recomendadas: no aplica. El despliegue es un contenedor Docker (Hugging Face Space con `sdk: docker`, `app_port: 7860`); basta CPU y memoria para el proceso del proxy.
- Cabe en consumer GPU: no aplica, no requiere GPU.
- Opciones de despliegue: Hugging Face Spaces (Docker), contenedor Docker en cualquier host, o ejecucion local; el README menciona el directorio `blessock-integration/` para el cableado con Blessock.
- Latencia y throughput estimados: no disponibles. La latencia efectiva es la del proveedor subyacente mas la sobrecarga del proxy, y el throughput esta limitado por las cuotas de los pools (`CUSTOM_RPM` por defecto 30/min por endpoint personalizado) y por el rate limit de cada proveedor.
- Variables de configuracion relevantes: `ROUTER_MASTER_KEY`, `KILO_API_KEYS`, `NVIDIA_API_KEYS`, `AGNES_API_KEYS`, `EXTRA_ROUTES`, `HF_TOKEN`, `STATE_DATASET`, `CUSTOM_PROVIDERS`, `CUSTOM_RPM`, `CUSTOM_MAX_ENDPOINTS`, `CUSTOM_ALLOW_PRIVATE`, `MODEL_ALIASES`.

## Comparativa con modelos similares

La categoria es la de gateways/enrutadores de LLM, no la de modelos de lenguaje. La informacion disponible no incluye comparativas publicadas por el autor.

| Solucion | Tipo | Failover multi-proveedor | BYOK passthrough | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MUGRA Router Engine v2.1 | Router OpenAI-compatible | Si (Kilo, NVIDIA NIM, Agnes, extras) | Si (`custom/<label>`) | No disponible | Space Docker, repo de 0.0 GB |
| LiteLLM Proxy | Router OpenAI-compatible | Si | Si | No disponible en esta ficha | No disponible en esta ficha |
| OpenRouter | Servicio gestionado | Si | Parcial (claves propias en algunos casos) | No disponible en esta ficha | No disponible en esta ficha |

Los datos de las alternativas no provienen de la informacion proporcionada; se listan solo como referencia de categoria y deben verificarse en sus respectivas fuentes.

## Limitaciones y advertencias

- El repositorio de Hugging Face ocupa 0.0 GB y no expone pipeline, licencia ni idiomas: no hay codigo ni pesos auditables publicados en la pagina del modelo.
- La licencia no esta declarada, por lo que el uso comercial queda sin marco explicito hasta que el autor la especifique.
- La calidad, el contexto y las capacidades reales (vision, razonamiento, tool calling) dependen por completo del proveedor que atienda cada peticion; el router no garantiza comportamiento homogeneo entre rutas.
- Los pools subyacentes son planes gratuitos de terceros: sujetos a cuotas, cambios de terminos y retirada de modelos sin aviso, lo que afecta a la disponibilidad de la cadena.
- El passthrough BYOK reenvia credenciales del usuario: aunque el README indica que no se almacenan, requiere confianza en el operador del router y en la configuracion de TLS del despliegue.
- El filtro SSRF bloquea por defecto loopback, rangos privados, reservados y direcciones de metadata; relajarlo con `CUSTOM_ALLOW_PRIVATE=true` expone el router a peticiones hacia la red interna.
- Los limites por defecto (`CUSTOM_RPM` 30/min, `CUSTOM_MAX_ENDPOINTS` 64) pueden resultar restrictivos en cargas de produccion.
- El endpoint `/metrics` no requiere autenticacion segun la tabla del README, lo que puede filtrar telemetria operativa si el despliegue es publico.
- No hay informacion sobre sesgos, alucinacion o cobertura idiomatica propia; esos riesgos son los del modelo subyacente seleccionado.
- El proyecto se presenta como pieza de los agentes Dracull / Blessock y su documentacion de referencia ("Master Implementation doc") no esta enlazada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sitcod3/mugra-router-engine
- Documentacion de referencia citada en la model card ("Master Implementation doc"): no disponible como URL
- Integracion Blessock (`blessock-integration/`): mencionada en la model card, sin URL publica en la informacion disponible
