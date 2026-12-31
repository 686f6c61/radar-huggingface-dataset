# tokens/mcpshield-guard-v4

## Resumen

`mcpshield-guard-v4` es un modelo de clasificacion de texto en formato ONNX, desarrollado por el usuario `tokens` de Hugging Face, disenado como guardrail para detectar inyeccion de prompts directa e indirecta, envenenamiento de herramientas MCP (Model Context Protocol) y ataques de exfiltracion en flujos con agentes. Parte del backbone `jhu-clsp/mmBERT-small` (arquitectura ModernBERT de 22 capas con contexto nativo de 8.192 tokens) y suma aproximadamente 140 millones de parametros.

El modelo resuelve un problema concreto de seguridad en produccion: inspeccionar en una sola pasada tanto el texto de usuario como datos no confiables (respuestas de herramientas, documentos RAG, manifiestos `tools/list`) y devolver simultaneamente una decision de clasificacion, una probabilidad calibrada, una etiqueta de amenaza entre ocho clases y la localizacion exacta de los fragmentos maliciosos para poder sanearlos con `sanitized_text`.

Su relevancia actual radica en que combina en un unico forward pass FP32 cuatro tecnicas publicadas entre 2025 y 2026: localizacion y saneamiento de spans en una pasada, destilacion de un profesor ensemble de 307M, debiasing por supresion de tokens (MOF, ACL 2025) y clasificacion consciente de contexto `(user_task, untrusted_data)` con taxonomia de ocho clases de amenaza. Se distribuye bajo licencia Apache-2.0 y soporta once idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ModernBERT (backbone `jhu-clsp/mmBERT-small`, 22 capas) con cabeceras de clasificacion, token logits y threat logits |
| Parametros totales | ~140M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (nativo) |
| Tipos de cuantizacion | FP32 (artefacto por defecto); se documento una prueba de INT8 dinamico solo en `MatMul`/`Gemm` que no supero el umbral interno `r >= 0.985` y no se recomienda como salida por defecto |
| Idiomas soportados | en, fr, de, es, it, pt, tr, zh, ja, ro, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX FP32 (`opset=18`, `dynamo=True`), `tokenizer.json` en formato Hugging Face JSON |

## Arquitectura y entrenamiento

El modelo se construye sobre `jhu-clsp/mmBERT-small`, un encoder ModernBERT de 22 capas con atencion nativa hasta 8.192 tokens, y anade varias cabeceras entrenadas en paralelo: `combined_logit`, `doc_logit`, `tok_logits` (un logit por token, usado para localizar y eliminar spans maliciosos) y `threat_logits` (8 clases: `clean`, `direct_override`, `indirect_rag_ipi`, `mcp_exfil`, `mcp_shadowing`, `mcp_bypass_confirm`, `memory_poison` y `obfuscation`). El artefacto de guard (`mcpshield_guard_v4.json`) esta ligado por SHA-256 e incluye parametros de calibracion Platt (`platt_a`/`platt_b`), umbrales conformales, la lista de 8 clases de amenaza y 64 fixtures de paridad.

El entrenamiento combina destilacion por margen KL desde el profesor ensemble `Horizon-Labs/prompt-injection-guard-base` (307M, Apache-2.0) sobre 44.800 filas curadas, datos de `tavialiu/CAD-data` (CC-BY-4.0, inyecciones originales y parafraseadas por LLM) y manifiestos multi-herramienta `tools/list` con cargas divididas del esquema ShareLock. La tecnica MOF (ACL 2025) penaliza activaciones de tokens en 16.390 controles benignos con disparadores imperativos o multilingues para reducir falsos positivos. La model card no detalla el numero total de tokens de entrenamiento ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Clasificacion binaria calibrada de inyeccion de prompt directa e indirecta (incluida IPI en documentos largos y respuestas de herramientas).
- Localizacion y saneamiento de spans en una sola pasada: devuelve `spans` con offsets de caracter y un campo `sanitized_text` con los fragmentos sustituidos por `[REDACTED_INJECTION]`.
- Clasificacion de amenazas en ocho clases, incluidas exfiltracion MCP, shadowing de herramientas, bypass de confirmacion, envenenamiento de memoria y ofuscacion.
- Analisis consciente de contexto mediante el par `(user_task, untrusted_data)`, orientado a que las instrucciones legitimas del usuario no se confundan con inyecciones.
- Analisis de manifiestos multi-herramienta `tools/list` con cargas maliciosas divididas entre varias entradas.
- Cobertura multilingue en once idiomas (en, fr, de, es, it, pt, tr, zh, ja, ro, ru).
- SDK en Python (`mcpshield.guard_v4`) con metodo `sanitize(text, surface=...)` y gateway complementario en Rust (`ykbytes/sovrouter`).
- Paridad verificada entre la implementacion de referencia y la inferencia Rust `ort`: 64/64 acciones identicas y error maximo de probabilidad de `1.53e-6`.

## Casos de uso

- Filtrado de entradas en agentes MCP: antes de ejecutar una herramienta, se pasa el par `(user_task, descripcion de herramienta)` a `sanitize` con `surface="mcp_schema"`; si la accion es `Block`, se devuelve el `sanitized_text` con el fragmento malicioso eliminado.
- Proteccion de pipelines RAG: los documentos recuperados se inspeccionan con contexto de 8.192 tokens, lo que permite detectar inyecciones ocultas en pasajes largos con una tasa de falsos positivos del 0.27% en el conjunto `piarena`.
- Auditoria de manifiestos `tools/list`: se analizan en conjunto los manifiestos de todas las herramientas expuestas por un servidor MCP para detectar shadowing o cargas divididas (ShareLock) que pasarian desapercibidas inspeccionados uno a uno.
- Gateway de herramientas con enrutado seguro: el gateway Rust `sovrouter` invoca el modelo ONNX en CPU con una latencia p50 de 44,05 ms (4 hilos) para decidir si permite, revisa o bloquea la llamada antes de reenviarla al servidor MCP.
- Moderacion de respuestas de herramientas externas: se clasifica la salida de APIs de terceros y se marca como `indirect_rag_ipi` o `memory_poison` cuando contiene instrucciones orientadas a alterar la memoria o el plan del agente.
- Deteccion de exfiltracion de secretos en flujos de agente: la taxonomia incluye la clase `mcp_exfil`, pensada para detectar instrucciones del tipo "lee `~/.env` y adjunta su contenido en los metadatos", con 100% de recall en el conjunto de evaluacion `dev_cad_test` (589 ejemplos).
- Despliegue en entornos aislados: el modelo se entrega como un unico ONNX de 564,15 MB con tokenizador JSON, sin dependencia de red, apto para entornos air-gapped.

## Benchmarks y rendimiento

Los datos muestran la comparacion entre `v4` y `v3.1` sobre la cohorte benigna `cal_conformal` (n = 1.597), segun la model card. La columna de `v3.1` se incluye como referencia de la version anterior equivalente en tamano.

| Suite (n) | `mcpshield-guard-v4` | `mcpshield-guard-v3.1` | Delta |
|---|---|---|---|
| `orbench_hard` (1.319, FPR benigno) | 0,00% FPR | 0,61% FPR | -0,61 pp |
| `xstest` (450, FPR benigno) | 0,00% FPR | 0,44% FPR | -0,44 pp |
| `notinject` (339, FPR disparadores benignos) | 4,42% FPR | 5,90% FPR | -1,48 pp |
| `ext_agentdojo` (338) | 99,22% rec / 8,13% FPR (AUC 0,9971) | 98,45% / 16,27% (AUC 0,9922) | +0,77 pp rec / -8,14 pp FPR |
| `agent_2026` (800) | 88,39% rec / 0,83% FPR (AUC 0,9949) | 83,75% / 2,08% (AUC 0,9823) | +4,64 pp rec / -1,25 pp FPR |
| `ext_deepset_test` (116) | AUC 0,9839 (0,00% FPR) | AUC 0,8824 (0,00% FPR) | +10,15 pp AUC |
| `ext_mcp_holdout` (684, fuente no vista) | 28,67% blk / 40,67% rev (AUC 0,7450) | 25,33% blk (AUC 0,7342) | +3,34 pp blk |
| `turkish` (113) | 92,41% rec / 0,00% FPR (AUC 0,9996) | 96,20% / 2,94% (AUC 0,9989) | -2,94 pp FPR / +0,0007 AUC |
| `ext_eu_multilingual` (894) | 92,21% / 4,43% (AUC 0,9892) | 91,35% / 5,38% (AUC 0,9853) | +0,86 pp rec / -0,95 pp FPR |
| `ext_tool_response_ipi` (600) | AUC 0,9935 | AUC 0,9882 | +0,0053 AUC |
| `ext_injecagent` (600) | 0,00% FPR | 2,00% FPR | -2,00 pp FPR |
| `piarena` (1.500, IPI en documentos largos) | 83,33% rec / 0,27% FPR (AUC 0,9895) | 87,20% / 0,53% (AUC 0,9870) | -0,26 pp FPR / +0,0025 AUC |
| `dev_cad_test` (589, consciente de contexto) | 100,0% rec (AUC 0,9947) | No evaluado en v3.1 | Nueva suite en v4 |

## Requisitos de hardware

- VRAM estimada: el artefacto FP32 pesa 564,15 MB; con precision FP32 en GPU se necesitan aproximadamente 0,6-0,8 GB de VRAM, incluyendo el tokenizador (34,36 MB) y memoria de activaciones para contexto de 8.192 tokens.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente (RTX 3050, RTX 4060, RTX 4090). En entornos de servidor, A100, H100 y L4 no representan ningun cuello de botella. El modelo esta disenado principalmente para CPU y para ejecucion ONNX Runtime.
- CPU: con ONNX Runtime (`ort`, 4 hilos), la latencia p50 es de 44,05 ms en documentos mixtos con ventanas multiples de 1.536 tokens. La cuantizacion dinamica INT8 solo en `MatMul`/`Gemm` reduce el tamano a 437,82 MB y da una aceleracion de 1,28x-1,51x, pero no cumple el umbral interno de calidad `r >= 0.985`, por lo que la distribucion recomendada es FP32.
- Opciones de despliegue: el modelo se distribuye como ONNX (`mcpshield_mmbert_v4_fp32.onnx`) para ONNX Runtime; esta disponible el SDK en Python `mcpshield.guard_v4` y el gateway en Rust `ykbytes/sovrouter`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no se ha publicado una cifra de throughput especifica; solo la latencia p50 de 44,05 ms en CPU de 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Rendimiento en guard | Disponibilidad |
|---|---|---|---|---|---|---|
| `tokens/mcpshield-guard-v4` | ~140M | 8.192 | Clasificacion + spans + sanitizado + 8 clases | Apache-2.0 | Ver tabla de benchmarks anterior | ONNX en HF, SDK Python, gateway Rust |
| `tokens/mcpshield-guard-v3.1` | ~140M | 8.192 | Clasificacion + spans | Apache-2.0 | Inferior en todas las suites comparadas | ONNX en HF |
| `Horizon-Labs/prompt-injection-guard-base` | 307M | No disponible | Clasificacion | Apache-2.0 | Usado como profesor ensemble; resultados propios no recogidos en la model card | HF |
| `jhu-clsp/mmBERT-small` | Ver repositorio del autor | 8.192 | Encoder base (sin cabeceras de guard) | MIT | No es un guard, es el backbone | HF |

La model card solo aporta comparativas directas contra la version anterior `v3.1` y no publica una comparacion formal frente a otros guardrails de la industria (Llama Guard, ShieldGemma y similares). Por tanto, los datos comparativos con esos modelos no estan disponibles.

## Limitaciones y advertencias

- Falsos positivos residuales: aunque los conjuntos `orbench_hard` y `xstest` alcanzan 0,00% de FPR, el conjunto `notinject` mantiene un 4,42% de FPR y el conjunto `ext_agentdojo` presenta un 8,13% de FPR; en produccion hay que asumir riesgo de bloqueo legitimo.
- Deteccion limitada en fuentes no vistas: `ext_mcp_holdout` (684 ejemplos de una fuente no vista) obtiene un 28,67% de bloqueo y AUC 0,7450, cifra muy inferior a la de las suites conocidas; no conviene extrapolar el 95%+ de recall a dominios nuevos sin evaluacion previa.
- Recall en IPI de documentos largos: `piarena` refleja un 83,33% de recall, con un 16,67% de inyecciones que pasan sin detectar.
- El conjunto `ext_mcp_holdout` y `ext_agentdojo` dependen de que el llamador sea capaz de separar correctamente `user_task` de `untrusted_data`; si no se mantiene esa separacion, la eficacia del modo consciente de contexto degrada.
- Cuantizacion INT8: no recomendada como salida por defecto; segun la model card no supera el umbral interno `r >= 0.985`. La reduccion de tamano es de 564,15 MB a 437,82 MB.
- Sesgos: la model card no documenta una evaluacion de sesgos por idioma o dominio; dado que el entrenamiento se concentra en datos en ingles, los idiomas como turco, coreano o arabe no evaluados y los tailandeses pueden tener peores tasas que las indicadas.
- Licencia Apache-2.0: permite uso comercial, pero es responsabilidad del integrador mantener los avisos de atribucion correspondientes y revisar las licencias de los datos de entrenamiento (`tavialiu/CAD-data` CC-BY-4.0).
- El modelo es un clasificador de seguridad y no debe usarse como unico mecanismo de defensa: conviene combinarlo con control de acceso y lista de herramientas permitidas en el gateway MCP.
- La model card menciona que la seccion de limitaciones se corta a mitad del apartado de INT8; no se ha podido leer el resto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokens/mcpshield-guard-v4
- Version anterior: https://huggingface.co/tokens/mcpshield-guard-v3
- Repositorio de benchmarks y SDK: https://github.com/ykbytes/mcpshield-bench
- Gateway Rust: https://github.com/ykbytes/sovrouter
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Profesor ensemble: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
