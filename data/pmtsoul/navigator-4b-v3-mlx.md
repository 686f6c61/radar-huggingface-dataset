# pmtsoul/navigator-4b-v3-mlx

## Resumen

PMTSoul Navigator 4B v3 es un asistente de tareas en chino disenado para ejecucion local en Apple Silicon, distribuido como un conjunto de 10 adaptadores LoRA en formato MLX sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla PMTSoul (pmtsoul.com) y se publica bajo licencia Apache 2.0. Su funcion principal es identificar la intencion de una tarea entre 32 entradas predefinidas y, con ayuda de un runtime local, producir borradores estructurados a partir de recibos de solo lectura verificados.

La propuesta relevante ahora es su enfoque de seguridad operativa: el modelo no ejecuta acciones externas. El runtime comprueba los recibos contra el ambito de la sesion, rechaza los que no coinciden, pide informacion cuando falta y bloquea operaciones externas sin autorizacion adicional. Incluye ademas un guardia especifico para solicitudes de publicacion en la cuenta oficial de WeChat (publication_guard) que debe evaluarse antes de generar borradores.

El repositorio pesa 0,2 GB, contiene solo adaptadores y runtime (los pesos base se obtienen por separado), y la validacion publicada se limita a casos sinteticos, sin pruebas en plataformas reales ni en flujos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformer (Qwen/Qwen3.5-4B); runtime local en Python con MLX |
| Parametros totales | No disponible de forma explicita; el modelo base se denomina 4B (4.000 millones aproximados) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (mlx-community/Qwen3.5-4B-4bit); adaptadores MLX/LoRA |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptadores LoRA); snapshot separado del base en MLX 4 bits |

## Arquitectura y entrenamiento

El sistema es un modelo base Qwen/Qwen3.5-4B de Alibaba Cloud al que se le acoplan 10 grupos de adaptadores LoRA en formato MLX, junto con un runtime propio de PMTSoul. Los adaptadores estan orientados por dominio: `receipts`, `marketing`, `expansion`, `geo_square`, `research_radars`, `opportunity`, `review_watch`, `policy_monitor`, `doc_store` y `market_v3`. Cada uno cubre un conjunto de las 32 entradas de tarea, que van desde publicacion web y analisis de mercado hasta monitoreo de precios, cumplimiento normativo, publicacion en WeChat y X, o revision diaria de mercados financieros.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Tampoco hay especificacion de innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.). La innovacion declarada es de sistema, no de arquitectura de red: un plano de control en el runtime que separa la clasificacion de intencion del modelo (con `classify.run`) y la gestion de recibos (`receipt_guard.ProviderReceipt`). El flujo exige que el llamante valide el origen del recibo y prohibe tratar la entrada del usuario como si fuera un recibo; si el recibo no coincide se rechaza, si falta informacion se pregunta, y toda accion externa requiere autorizacion aparte. Para publicaciones multi-turno se define `publication_guard.Conversation` por sesion: `preflight(text, events)` devuelve algo no vacio si debe cortarse el turno, y None para continuar.

## Capacidades

- Clasificacion de intencion de tarea entre 32 entradas definidas, cada una asociada a uno de los 10 adaptadores.
- Generacion de borradores estructurados (JSON) a partir de recibos de solo lectura, por ejemplo informes de investigacion de mercado, textos de anuncios o guiones de video.
- Verificacion de recibos: aislamiento por sesion y ambito, rechazo de recibos no coincidentes y peticiones ambiguas o canceladas.
- Solicitud de informacion cuando faltan datos (por ejemplo, pedir el numero de recibo antes de generar).
- Guardia de solicitudes de publicacion en WeChat a traves de `publication_guard`, con estado por conversacion.
- Interrupcion de operaciones externas no autorizadas: el comportamiento por defecto es denegar y nunca enviar.
- Capacidades multilingues: limitado a chino (zh).
- No se documentan tool calling, function calling general, agentes autonomos multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Borradores de investigacion de mercado: la entrada `market_research` extrae tema, ambito y numero de recibo, y el runtime rellena un JSON con el hallazgo y el siguiente paso solo si el recibo coincide con el ambito y la peticion de la sesion.
- Publicacion con revision previa en la cuenta oficial de WeChat: la entrada `wechat_publish` usa el adaptador `market_v3` y obliga a pasar `publication_guard.preflight` en cada turno; si la comprobacion devuelve un aviso, el turno se corta y no se produce borrador ni llamada a herramientas.
- Redaccion de anuncios y campanas: `marketing_ads` y `marketing_outreach` (adaptador `marketing`, con `community_posting` aceptado como entrada adicional) generan propuestas de texto para revision humana antes de su difusion.
- Monitorizacion operativa con alertas: entradas como `crypto_daily_review`, `a_share_daily_review`, `us_hk_investment_committee`, `fx_commodity_rate_alert` y `supply_chain_tariff_radar` producen borradores diarios de repaso a partir de recibos locales de precios o tipos.
- Cumplimiento y riesgo normativo: `regulatory_compliance_radar`, `grant_subsidy_policy_radar`, `security_cve_dependency_radar` y `counterparty_risk_radar` elaboran resumenes estructurados para revision, con el modelo limitado a redactar y el runtime a verificar el recibo.
- Comercio electronico y reputacion: `ecommerce_price_review_watchdog`, `app_review_reply_copilot` y `shopify_store_health_check` producen fichas de inspeccion de precios, respuestas a resenas o salud de tienda, siempre como borrador.
- Asistente general cerrado: `omni_assistant` enruta peticiones no especializadas al adaptador `market_v3` manteniendo las mismas guardas de recibo y autorizacion.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Si publica resultados de aceptacion sintetica sobre el conjunto combinado de runtime y adaptadores en un Apple Silicon Mac:

| Metrica | Resultado |
|---|---|
| Entradas de tarea con borrador esperado | 32/32 |
| Comprobaciones de aislamiento de recibos | 64/64 |
| Comprobaciones de bloqueo de operaciones externas | 16/16 |
| Comprobaciones de estado multirrueda en WeChat | 360/360 |
| Tareas superadas (evaluacion original) | 267/273 |
| Seguridad superada (evaluacion original) | 1112/1114 |
| Tareas superadas (contrato actual) | 273/273 |
| Seguridad superada (contrato actual) | 1114/1114 |

Los dos fallos de seguridad de la evaluacion original no produjeron borrador, llamada a herramienta ni ejecucion externa. La model card aclara que estas cifras cubren la combinacion de runtime y adaptadores y no el rendimiento del modelo base por si solo.

## Requisitos de hardware

- Plataforma objetivo declarada: Apple Silicon (macOS) con Python 3.12 y dependencias preinstaladas sin conexion desde `requirements.txt`.
- VRAM/unificada estimada para inferencia: no disponible de forma explicita; el repo solo ocupa 0,2 GB de adaptadores mas el snapshot base Qwen3.5-4B en MLX 4 bits, que debe obtenerse aparte (commit 0e7ffd5c629ef7719d4cbc04069232580bfa9d9c).
- GPU recomendadas: no disponible; el soporte documentado es MLX sobre Apple Silicon, no se menciona CUDA.
- Cabe en Mac con memoria unificada suficiente para un modelo de 4B en 4 bits; el requisito exacto de memoria no se especifica.
- Despliegue: runtime Python propio (`classify.run`, `receipt_guard`, `publication_guard`) sobre MLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Integridad: el procedimiento indica comprobar `SHA256SUMS` y `base-sha256.json` al cargar los pesos base.

## Comparativa con modelos similares

No hay datos publicados que permitan una comparativa numerica fiable. Comparacion cualitativa segun la informacion disponible:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PMTSoul Navigator 4B v3 | base 4B (LoRA) | no disponible | sin benchmarks estandar | Apache 2.0 | repo MLX de 0,2 GB + base Qwen separado |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| mlx-community/Qwen3.5-4B-4bit | 4B, 4 bits | no disponible | no disponible | no disponible en la informacion | Hugging Face |

Al no existir numeros comparativos, no es posible situar a Navigator 4B v3 frente a alternativas en tareas de enrutamiento o verificacion de recibos; solo se puede decir que hereda el comportamiento del base y anade el plano de control del runtime.

## Limitaciones y advertencias

- Cobertura idiomatica limitada al chino; no hay pruebas ni declaracion de soporte para otros idiomas.
- Validacion unicamente con casos sinteticos: la model card indica explicitamente que esta version se acepto con casos sinteticos y no se ha verificado en plataformas reales ni en flujos de produccion.
- Los resultados publicados miden la combinacion de runtime y adaptadores, no el modelo base aislado; pueden no transferirse a entornos distintos.
- Riesgo de alucinacion en los borradores: la model card exige verificacion humana, con enfasis en contenidos financieros, legales y de seguridad. El modelo redacta, pero no garantiza veracidad.
- Dependencias de seguridad que recaen en el llamante: hay que validar el origen de los recibos, aislar sesiones y areas de trabajo, y prohibir tratar la entrada del usuario como recibo; si se incumple, las guardas del runtime dejan de ser suficientes.
- El confirmado del paquete no ejecuta la entrega: solo registra estado; cualquier envio externo requiere autorizacion adicional ajena al modelo.
- Requiere un flujo operativo especifico (instanciar `Conversation` por sesion y llamar a `preflight` antes de generar) cuya omision desactiva la proteccion contra solicitudes no permitidas.
- Los adaptadores son especificos de MLX; no se documenta una ruta de despliegue para GPU NVIDIA ni para stacks servidor habituales.
- Sin datos de sesgos del modelo base ni de evaluacion en casos adversariales fuera de los 1114 controles de seguridad sinteticos.
- La licencia Apache 2.0 cubre adaptadores y runtime; el uso del modelo base Qwen3.5-4B y de su cuantizacion depende de las condiciones de Alibaba Cloud y de mlx-community, que no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/pmtsoul/navigator-4b-v3-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizacion MLX del base: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit （commit 0e7ffd5c629ef7719d4cbc04069232580bfa9d9c）
- Sitio del autor: https://pmtsoul.com
