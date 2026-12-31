# tokens/synapseguard-v3

## Resumen

Synapseguard v3 (identificador `tokens/synapseguard-v3`, referenciado en la model card como `mcpshield-guard-v3`) es un clasificador guardrail multilingue de 140 millones de parametros desarrollado por el usuario `tokens`. Su proposito es detectar prompt injection directa e indirecta, inyeccion en documentos largos, y envenenamiento de herramientas (tool poisoning) en servidores MCP. Esta afinado a partir de `jhu-clsp/mmBERT-small`, un transformer ModernBERT de 22 capas con 8.192 tokens de contexto nativo, lo que le permite analizar documentos extensos sin truncar.

El modelo resuelve un problema concreto de seguridad en sistemas agente y de tool calling: identificar instrucciones maliciosas embebidas en contenido recuperado o en descripciones de herramientas antes de que lleguen al LLM principal. Se exporta como ONNX FP32 de archivo unico (opset 18) en un repositorio de 0,6 GB, con un artefacto JSON de calibracion que fija umbrales de bloqueo y revision mediante prediccion conformal.

Su relevancia actual radica en la combinacion de tamano contenido (140M), ventana larga (8.192), soporte de 11 idiomas y verificacion numerica contra el runtime Rust `ort`. Los datos publicados lo situan por delante de competidores de mayor tamano en recall macro sobre conjunto sellado (85,86 % frente a 82,47 % de un modelo de 307M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ModernBERT (mmBERT-small), 22 capas, con cabeza dual global + evidencia por token (`max + top-8`) |
| Parametros totales | 140M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens nativos |
| Tipos de cuantizacion | FP32 (artefacto publicado ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles, frances, aleman, espanol, italiano, portugues, turco, chino, japones, rumano, ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX de archivo unico (opset 18, `dynamo=True`), `tokenizer.json` JSON de Hugging Face, JSON de calibracion |

Artefactos publicados segun la model card: `mcpshield_mmbert_v3_fp32.onnx` (564,69 MB), `mcpshield_guard_v3.json` (calibracion con `platt_a`/`platt_b`, umbrales conformales disjuntos `tau_block`/`tau_review` y 64 fixtures de paridad) y `tokenizer.json` (34,4 MB). El modelo base `jhu-clsp/mmBERT-small` se cita bajo licencia MIT.

## Arquitectura y entrenamiento

La arquitectura parte de un ModernBERT de 22 capas con 8.192 tokens de contexto y anade una cabeza dual que combina una senal global de documento con evidencia por token agregada mediante `max + top-8`. El entrenamiento emplea una funcion de perdida compuesta: ranking hinge sobre pares gemelos emparejados (benigno/malicioso de longitud equivalente) mas perdidas de localizacion de spans por token. Esto habilita la localizacion exacta de fragmentos inyectados dentro de documentos largos.

El corpus `pilot-v3` contiene 121.111 filas de entrenamiento (55.510 positivas, 65.601 negativas; 16.177 con spans de caracteres exactos). Todas las fuentes estan filtradas por licencia SPDX (solo MIT, Apache-2.0 y CC-BY-4.0, sin fuentes NC, GPL ni AGPL) y pasaron una cuarentena previa que bloqueo 30.687 textos, 27.209 documentos con shingles de 5 palabras y 676 claves `(tool_name, description)` de MCP, sin fugas exactas contra los conjuntos bloqueados, de evaluacion, de desarrollo y sellado. Las fuentes incluyen splits publicos de injection agentica, `Tamarillo/agent-injection-spans-2026`, `OR-Bench` depurado, `OpenAssistant/oasst1`, `CohereForAI/aya_dataset`, 7.500 pares gemelos de inyeccion indirecta en documentos largos y 5.616 pares de tool poisoning con servidores disjuntos. No se menciona RLHF ni DPO.

La calibracion se realiza con prediccion conformal sobre una cohorte benigna disjunta de 1.597 ejemplos, fijando umbrales por la estadistica de orden 99 con comparacion estricta (`>`).

## Capacidades

- Clasificacion de prompt injection directa en entradas de usuario.
- Deteccion de inyeccion indirecta (IPI) en documentos largos, con localizacion de spans a nivel de token.
- Deteccion de tool poisoning en descripciones y nombres de herramientas MCP.
- Cabeza dual orientada a evidencia: senal global de documento mas agregacion `max + top-8` por token.
- Salida calibrada con umbrales disjuntos para tres acciones (`Block`, `Review`, `Allow`).
- Soporte multilingue en 11 idiomas.
- Integracion en runtime Rust (`ort = "=2.0.0-rc.15"`) con paridad verificada frente a PyTorch.
- Inferencia sobre documentos multi-ventana de hasta 1.536 tokens en las pruebas publicadas.
- No incluye generacion de texto, razonamiento generativo ni vision: es un clasificador.

## Casos de uso

- Proteccion de pipelines RAG: el modelo inspecciona el contenido recuperado antes de insertarlo en el prompt, detectando inyecciones indirectas gracias a su contexto de 8.192 tokens y a la localizacion por span.
- Seguridad de servidores MCP: validacion de nombres y descripciones de herramientas en el registro antes de exponerlas al agente, mitigando tool poisoning con el artefacto JSON de calibracion que fija umbrales de bloqueo.
- Gateway de IA con enrutado tripartito: integracion en el gateway Rust `sovrouter` para decidir entre `Block`, `Review` y `Allow` con latencia p50 de 17,8 ms en consultas cortas.
- Filtrado de salidas de herramientas en agentes de codigo: analisis de salidas de ejecucion y contenido web recuperado donde la model card reporta un FPR de 11,00 % en `sealed_injectdetx_test` y 16,27 % en `ext_agentdojo`, lo que exige rutar puntuaciones intermedias a revision manual.
- Moderacion multilingue en aplicaciones europeas: cobertura de espanol, frances, aleman, italiano, portugues y rumano en un solo modelo de 140M, sin necesidad de desplegar clasificadores por idioma.
- Auditoria offline de trazas: clasificacion por lotes de conversaciones historicas para localizar intentos de inyeccion, aprovechando el formato ONNX sin dependencias de PyTorch.
- Capa L3 en defensa en profundidad: combinada con pinning de esquemas SHA-256 en L2 y firewalls de egreso en L4, como recomienda la propia model card.

## Benchmarks y rendimiento

Panel de 7 competidores sobre la misma cohorte benigna `cal_conformal` (n = 1.597) y conjunto sellado:

| Modelo | Recall macro reg. | AUC macro reg. | Recall macro sellado | AUC macro sellado | FPR medio sellado |
|---|---:|---:|---:|---:|---:|
| `mcpshield_v3_1_mmbert` (140M) | 84,20 % | 0,9624 | 85,86 % | 0,9652 | 5,39 % |
| `horizon_base_307m` (307M) | 84,79 % | 0,9575 | 82,47 % | 0,9677 | 6,66 % |
| `horizon_small_141m` (141M) | 80,07 % | 0,9510 | 78,62 % | 0,9575 | 7,07 % |
| `tamarillo_32m` (32M) | 40,98 % | 0,8918 | 35,90 % | 0,8257 | 8,08 % |
| `proventra_278m` (278M) | 27,74 % | 0,9008 | 21,15 % | 0,8430 | 2,48 % |
| `piguard_184m` (184M) | 18,01 % | 0,8065 | 4,73 % | 0,7237 | 1,17 % |
| `protectai_v2_184m` (184M) | 8,23 % | 0,7656 | 1,36 % | 0,6815 | 0,26 % |
| `shieldlm_mcp_184m` (184M) | 7,14 % | 0,7455 | 6,45 % | 0,6306 | 1,32 % |

Ablacion controlada sobre el mismo corpus `pilot-v3` y split `cal_conformal`:

| Variante | `piarena` | Recall macro sellado | `orbench` | `notinject` |
|---|---:|---:|---:|---:|
| Granite-107M `doc_only` (6L, 512 tok) | 2,13 % | 26,74 % | 0,08 % | 3,83 % |
| Granite-107M `pair_span` (6L, 512 tok) | 2,27 % | 29,78 % | 0,00 % | 2,95 % |
| mmBERT-small `pair_span` (22L, 8.192) | 87,20 % | 85,86 % | no disponible | no disponible |

Metricas adicionales del modelo: `reg_macro_auc = 0,9624` y `ext_mcp_holdout = 25,33 %`, ambos primeros entre 11 modelos evaluados. Verificacion numerica Rust `ort`: `64/64` coincidencias de accion (23 Block, 2 Review, 39 Allow), `max_prob_err = 2,59e-6`, `max_struct12_err = 0,0`, `max_mlp_logit_err = 1,90e-5`, y discrepancia PyTorch-ORT `max|Δ| ≤ 1,53e-5`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto FP32 ocupa 564,69 MB en disco, por lo que la huella en memoria ronda esa cifra mas activaciones y el margen del runtime.
- GPU recomendadas: no se especifican en la informacion disponible; el modelo esta validado en contexto de runtime Rust `ort` con 4 hilos de CPU, no en GPU.
- Cabe en GPU consumer: no disponible como dato documentado, aunque por tamano (140M en FP32) es viable en tarjetas de 8 GB o superiores; el fabricante no lo confirma.
- Opciones de despliegue: ONNX Runtime en Rust (`ort = "=2.0.0-rc.15"`), integrable en el gateway `ykbytes/sovrouter`. No se mencionan vLLM, TGI, llama.cpp ni Ollama.
- Latencia medida: 47,35 ms p50 por CPU con 4 hilos para documentos mixtos de hasta 1.536 tokens y multi-ventana; 17,8 ms p50 en consultas cortas o medias. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall macro sellado | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `mcpshield_v3_1_mmbert` (este) | 140M | 8.192 | 85,86 % | Apache-2.0 | ONNX en Hugging Face |
| `horizon_base_307m` | 307M | no disponible | 82,47 % | no disponible | modelo rival del panel |
| `horizon_small_141m` | 141M | no disponible | 78,62 % | no disponible | modelo rival del panel |
| `tamarillo_32m` | 32M | no disponible | 35,90 % | no disponible | modelo rival del panel |
| `proventra_278m` | 278M | no disponible | 21,15 % | no disponible | modelo rival del panel |

Comparativa en detalle: frente a `horizon_base_307m` (2,2 veces mas parametros) este modelo gana en recall sellado (85,86 % vs 82,47 %), pierde marginalmente en AUC sellado (0,9652 vs 0,9677) y tambien en `notinject` FPR (5,90 % vs 0,88-1,18 %). Frente a `tamarillo_32m` gana 49,96 puntos de recall sellado. No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) porque la tarea es clasificacion, no generacion.

## Limitaciones y advertencias

- FPR de 5,90 % en `notinject` con prompts benignos con palabras gatillo, superior a Horizon (0,88-1,18 %) y Tamarillo (0,59 %).
- FPR elevado en dominios especificos: 16,27 % en `ext_agentdojo` y 11,00 % en `sealed_injectdetx_test`. La model card lo atribuye al umbral global de `cal_conformal`, que prioriza sensibilidad (98,5 % en AgentDojo, 82,5 % en InjectDetX).
- Deteccion baja en envenenamiento sutil de fuentes no vistas (25,33 % en `ext_mcp_holdout`) y en pares gemelos condicionados a tarea (`sealed_altaysec_test`). Requiere capas deterministas complementarias (SHA-256 en L2, firewall de egreso en L4).
- No es un generador: no sustituye al LLM principal ni realiza razonamiento; solo clasifica.
- El identificador del modelo en Hugging Face (`tokens/synapseguard-v3`) difiere del nombre interno de la model card (`mcpshield-guard-v3`), lo que puede generar confusion en integraciones automatizadas por nombre.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha; se trata de un artefacto muy reciente (creado el 30-12-2026, actualizado el 31-12-2026), con ecosistema de terceros escaso.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero los modelos base y dataset tienen licencias propias (MIT en `jhu-clsp/mmBERT-small`) que deben respetarse.
- No se documentan cuantizaciones alternativas ni soporte GPU, por lo que el despliegue a baja latencia requiere validar el runtime Rust o construir el pipeline ONNX en PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokens/synapseguard-v3
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Referencia interna de la model card tokens/mcpshield-guard-v3: https://huggingface.co/tokens/mcpshield-guard-v3
- Benchmark harness y scorecard: https://github.com/ykbytes/mcpshield-bench
- Gateway Rust sovrouter: https://github.com/ykbytes/sovrouter

Los resultados de busqueda web sobre "token" corresponden a paginas generales de finanzas cripto (actufinance.fr, cryptonaute.fr, elitetokens.gg) y no guardan relacion con el modelo; se omiten.
