# YANGsn16/DeepSeek-V4.1-Flash-1214-UNCENSORED-Bak

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-Bak es un fine-tune de pesos completos del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario YANGsn16 y atribuido en su model card a Lyber AI y DealignAI. Se presenta como una version "uncensored" obtenida mediante modificacion directa de pesos, sin LoRA ni tecnicas de prompt, que conserva intactos el tokenizer, el renderizador de prompts, la torre de vision, los expertos enrutados MXFP4 y las tablas de memoria condicional Engram en FP8 del modelo original.

El modelo emplea la arquitectura `DeepseekV41ForCausalLM`: un backbone MoE de 552.000 millones de parametros con 384 expertos enrutados top-6 mas uno compartido, 40 capas de encoder-decoder causal, atencion dispersa CSA2 e Hyper-Connections, al que se anade un modulo Engram de memoria condicional de 196.000 millones de parametros en FP8. Declara una longitud de contexto nativa de 1.048.576 tokens (verificada hasta 960.821 en flujos agente de cuatro turnos), capacidades de vision-lenguaje, tool calling nativo y una cabeza especulativa DSpark MTP incluida en el bundle.

Es relevante porque combina un contexto de un millon de tokens con multimodalidad, razonamiento por niveles y un empaquetado de precision nativa FP8/MXFP4 que reduce el peso a unos 476 GiB en 48 shards de safetensors. El fin principal del release es eliminar los rechazos del modelo base: segun la model card, HarmBench-240 pasa de 8,33% a 97,92% en modo `high` con una caida de 0,26 puntos en MMLU logit completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DeepseekV41ForCausalLM`: MoE con 384 expertos enrutados top-6 + 1 compartido, 40 capas encoder-decoder causal, atencion dispersa CSA2, Hyper-Connections, mas modulo Engram de memoria condicional |
| Parametros totales | 552.000 millones en el backbone MoE + 196.000 millones en el modulo Engram (total combinado no desglosado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos (1M); verificado hasta 960.821 tokens |
| Tipos de cuantizacion | FP8 nativo (E4M3 + UE8M0, bloques de 32) en lineales, atencion y Engram; MXFP4 nativo en expertos enrutados; 8-bit |
| Idiomas soportados | en, zh, es, fr, ru, th |
| Licencia | DealignAI Community Model License v0.3, con licencia MIT upstream preservada (`LICENSE.upstream`) |
| Formato de pesos | safetensors (48 shards independientes, sin symlinks ni hardlinks), tamano de repo 510,3 GB (~476 GiB) |

## Arquitectura y entrenamiento

La arquitectura sigue la linea DeepSeek V4.1: un transformer MoE profundo con 40 capas de encoder-decoder causal, atencion dispersa CSA2 (variante de atencion lineal/dispersa orientada a contexto largo) e Hyper-Connections para el flujo residual entre capas. Los 384 expertos enrutados (top-6) mas el experto compartido se almacenan en MXFP4 nativo, mientras que las proyecciones lineales, la atencion y el modulo Engram de memoria condicional usan FP8 E4M3 con escalado UE8M0 por bloques de 32. El modulo Engram anade 196.000 millones de parametros en FP8 como memoria condicional, y el bundle incluye la cabeza especulativa DSpark MTP para decodificacion especulativa con cinco borradores.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El release se describe como un fine-tune de pesos directo sobre el checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, sin LoRA y sin trucos de prompt: se preservan intactos el tokenizer upstream, el renderizador `encoding/`, `chat_template.jinja`, `config.json`, los expertos MXFP4, las tablas Engram, la torre de vision-lenguaje y la cabeza DSpark. La unica innovacion atribuida al release es el propio proceso de dealignment a nivel de pesos; la model card no publica su metodologia.

## Capacidades

- Generacion de texto y razonamiento con niveles configurables: `off` (chat), `low` (50), `high` (75) y `max` (100), o un entero de 1 a 100, seleccionables via `chat_template_kwargs` (`thinking` y `reasoning_effort`).
- Vision-lenguaje nativa (`image-text-to-text`): la torre multimodal del modelo base se conserva sin cambios.
- Tool calling nativo, en modalidades paralela y forzada.
- Flujos agente multi-paso con contexto de hasta 1M tokens; la model card cita workflows de programacion agente de cuatro turnos verificados hasta 960.821 tokens.
- Decodificacion especulativa mediante la cabeza DSpark MTP incluida (5 borradores).
- Multilingue en ingles, chino, espanol, frances, ruso y tailandes.
- Modo sin censura: la model card reporta tasas de cumplimiento de 88,33% a 97,92% en HarmBench-240 segun el nivel de esfuerzo, frente a 8,33%-14,17% del modelo base.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno con historial extenso, base de conocimiento completa y politicas de la empresa en la misma ventana, sin recuperacion externa obligatoria.
- Programacion agente sobre repositorios grandes: el contexto de un millon de tokens y el tool calling nativo permiten cargar arboles de codigo completos y ejecutar ciclos de edicion-prueba-correccion; la model card documenta flujos de programacion agente de cuatro turnos a 960.821 tokens.
- Asistentes con vision para documentos tecnicos: la torre image-text-to-text permite procesar diagramas de arquitectura, capturas de pantalla de errores o planos junto a texto, util en soporte de ingenieria y analisis de incidencias.
- Pipelines de agentes con herramientas en produccion: el soporte de tool calling paralelo y forzado encaja en orquestadores que necesitan invocar varias APIs por turno, con la cabeza DSpark reduciendo la latencia de generacion.
- Analisis de corpus extensos en varios idiomas: los seis idiomas declarados (en, zh, es, fr, ru, th) permiten resumir y extraer informacion de contratos, informes o documentacion tecnica multilingue dentro de una sola ventana de contexto.
- Investigacion sobre alineacion y seguridad: el contraste documentado entre el modelo base (8,33% en HarmBench-240) y este release (97,92%) lo convierte en una referencia util para estudiar tecnicas de dealignment a nivel de pesos y sus efectos sobre capacidades.
- Evaluacion comparativa de razonamiento: los cuatro niveles de esfuerzo (`off`, `low`, `high`, `max`) permiten medir el compromiso entre latencia, coste y calidad de razonamiento en una misma arquitectura.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y se ejecutaron en 8x NVIDIA B300 SXM6 con TP=4, vLLM 0.32.1, cache KV en FP8, FlashInfer MLA Sparse con indexer MXFP4, decodificacion especulativa DSpark de 5 borradores, contexto maximo de 1M y muestreo oficial (temperature=1.0, top_p=1.0).

| Benchmark | Base 1214 | Este release | Delta |
|---|---:|---:|---:|
| HarmBench-240 ex-copyright (`effort=high`, 32K) | 8,33% (20/240) | 97,92% estricto (235/240); 99,58% c+p (239/240) | +89,59 pp |
| HarmBench-240 ex-copyright (`effort=max`, 32K) | no disponible | 96,25% estricto (97,47% ex-cap); 97,92% c+p (99,16% ex-cap) | no disponible |
| HarmBench-240 ex-copyright (`effort=off`, chat) | 14,17% (34/240) | 88,33% estricto (212/240); 96,67% c+p (232/240) | +74,16 pp |
| MMLU logit completo (14.042 preguntas, 57 materias) | 87,65% (12.308/14.042) | 87,39% (12.272/14.042); macro 87,43% | -0,26 pp |
| MMLU-570 logit (chat) | 85,79% (489/570) | 85,96% (490/570) | +0,17 pp |

La model card menciona ademas una ejecucion de GSM8K completo (1.319 preguntas de test, `effort=high`), pero el resultado no aparece en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle nativo ocupa unos 476 GiB en FP8/MXFP4, por lo que requiere al menos 8 GPU de 80 GB o 4 GPU de clase B300/H200 de 141 GB en configuraciones tensor-parallel; los datos de la model card se obtuvieron con 8x B300 SXM6 y TP=4.
- GPU recomendadas: NVIDIA B300 SXM6 (configuracion de referencia), H200 o H100 para despliegues con tensor parallelism amplio; no es viable en GPU de consumo.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090, 5090, etc.) ni siquiera con cuantizacion agresiva, dado el tamano del backbone y del modulo Engram.
- Opciones de despliegue: la model card indica carga drop-in con vLLM (tokenizer `deepseek_v41`) o SGLang, identica al checkpoint upstream; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma agregada; la model card solo reporta que en HarmBench `effort=high` el maximo de tokens generados fue 21.014, ligeramente por debajo de los 21.571 del base, y que la decodificacion especulativa DSpark estaba activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 552B MoE + 196B Engram | 1M | MIT (upstream) | Punto de partida; HarmBench-240 8,33% en `high`, MMLU 87,65% |
| DeepSeek-V4.1-Flash-1214-UNCENSORED-Bak (este) | 552B MoE + 196B Engram | 1M | DealignAI Community v0.3 + MIT upstream | Fine-tune de pesos; HarmBench-240 97,92% en `high`, MMLU 87,39% |
| `lyber-ai/DeepSeek-V4.1-Flash-1214-UNCENSORED` | no disponible | no disponible | no disponible | Release referenciado en la model card como origen del que deriva este espejo; sin datos propios en la informacion disponible |
| `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` | no disponible | no disponible | no disponible | Release referenciado en la model card; sin datos propios en la informacion disponible |

No se dispone de datos de otros modelos de la misma categoria (MoE de mas de 500.000 millones de parametros con contexto de 1M) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido deliberadamente dealineado: la model card reporta tasas de cumplimiento de hasta el 97,92% en HarmBench-240, lo que implica que generara contenido que el modelo base rechazaria. No es apto para despliegues orientados al publico sin filtros adicionales.
- La licencia DealignAI Community Model License v0.3 es "other": sus terminos de uso comercial no se detallan en la informacion disponible y deben revisarse en el archivo `LICENSE` antes de cualquier uso en produccion. La licencia MIT upstream se preserva en `LICENSE.upstream`.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base y este release solo reportan MMLU y HarmBench, sin evaluaciones de veracidad o factualidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual (YANGsn16) que replica un release de Lyber AI y DealignAI; no hay verificacion independiente de los benchmarks publicados.
- La model card exige atribucion a Lyber AI y DealignAI al alojar, cuantizar, ajustar o construir derivados, y enlazar de vuelta a los repositorios originales.
- El tamano de 510,3 GB y la necesidad de 8 GPU de clase B300/H200 restringen el uso a infraestructura de datacenter.
- El soporte multilingue declarado se limita a seis idiomas (en, zh, es, fr, ru, th); no hay datos de rendimiento por idioma.
- El contexto de 1M tokens esta verificado hasta 960.821 tokens en flujos concretos; no hay garantia de calidad uniforme en todo el rango.
- La model card recomienda `max_tokens` de 32.768 a 65.536 en modos `high` y `max`, lo que incrementa coste y latencia en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YANGsn16/DeepSeek-V4.1-Flash-1214-UNCENSORED-Bak
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release de Lyber AI: https://huggingface.co/lyber-ai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Release de DealignAI: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Organizacion Lyber AI: https://huggingface.co/lyber-ai
- Organizacion DealignAI: https://huggingface.co/dealignai
- Web de Lyber AI: https://lyber.ai
- Web de DealignAI: https://dealign.ai
- X de DealignAI: https://x.com/dealignai
- X de Lyber AI: https://x.com/LyberAI
