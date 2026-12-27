# Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4

## Resumen
Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-Instruct-2507 de Alibaba (Qwen) empaquetada especificamente para aceleradores Tenstorrent Tensix (Blackhole/Wormhole) usando block floating point `bfloat4_b` y `bfloat8_b` en el formato de pesos de Tenstorrent. La ficha corresponde a un proyecto independiente de la comunidad (Xylolabs) y no esta afiliado ni respaldado por Tenstorrent Inc., segun declara la propia model card.

El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones no-embedding, 36 capas, GQA con 32 cabezas Q y 8 KV) con 262.144 tokens de contexto nativo y modo no-thinking. Esta orientado a generacion de texto, razonamiento logico, matematicas, codigo y uso de herramientas, con mejoras sustanciales respecto a la version Qwen3-4B original en cobertura multilingue de conocimiento long-tail y tareas abiertas.

Es relevante ahora porque ofrece una via de despliegue de un modelo abierto de 4B en hardware Tenstorrent con cuantizacion agresiva (BFP4) que reduce el repositorio empaquetado a 3,612 GB frente a los 5,428 GB de la variante BFP8, con metricas publicadas de latencia y consumo en 1, 2 y 4 chips Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3-4B-Instruct-2507), decodificador con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parametros totales | 4,0B (modelo base); 3,6B no-embedding |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos (modelo base) |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (attention y MLP, resto BF16) y `bfloat8_b` (attention y MLP, resto BF16) |
| Idiomas soportados | No disponibles en la informacion proporcionada para esta cuantizacion; el modelo base declara mejoras multilingues |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors empaquetado en carpetas `bfp4-packed/` y `bfp8-packed/` para Tensix; requiere unpack a BF16 con `tensix_bfp.packed unpack` |

Otras caracteristicas del repositorio: tamano de 7,5 GB (según la informacion de Hugging Face, no verificado el recuento de parametros), creado el 2026-11-13, actualizado el 2026-12-24, 25 descargas y 0 likes.

## Arquitectura y entrenamiento
La capa base es Qwen3-4B-Instruct-2507, un transformer causal auto-regresivo de 36 capas con atencion grouped-query (GQA) para reducir el coste de KV caché a 8 cabezas de valor por cada 32 de query. El modelo soporta únicamente modo non-thinking: no emite bloques con etiquetas think y no requiere passar `enable_thinking=False`. Fue entrenado en dos fases (pretraining y post-training) y declara mejoras en instruction following, razonamiento lógico, matemáticas, ciencia, coding, tool usage y cobertura multilingue long-tail, asi como mejor alineación con preferencias en tareas subjetivas. El detalle exacto de tokens de entrenamiento y composición del dataset no está disponible en la informacion proporcionada.

Sobre esta base, Xylolabs aplica un pipeline de cuantizacion en pointwise / block floating point denominado `tensix-bfp-gptq`, que empaqueta las capas de atencion y MLP en `bfloat4_b` o `bfloat8_b` manteniendo el resto en BF16, adaptado al formato de pesos de Tensix (`tt-metal`, `ttnn`, `tt-forge`). El repo distribuye dos carpetas: `bfp4-packed/` (3,612 GB empaquetados, KL media 0,04267 sobre 16.272 posiciones en inglés y coreano, plantilla plana y de chat) y `bfp8-packed/` (5,428 GB, KL media 0,00092). La ejecución se realiza con `tensix-runner` (v0.2.0 o superior) y el unpack a BF16 con `tensix_bfp.packed unpack` del proyecto `tensix-bfp-gptq`.

## Capacidades
- Generacion de texto autoregresiva con plantilla de chat (chat template).
- Razonamiento logico, matematicas y resolucion de problemas multi-paso (modo non-thinking unico; no produce bloques think).
- Generacion de codigo y capacidades de programacion segun los tests de coding del modelo base (LiveCodeBench y similares).
- Soporte de tool calling / function calling y uso de herramientas en agentes.
- Comprensión de contexto largo hasta 262.144 tokens nativos en el modelo base.
- Cobertura multilingue mejorada respecto a Qwen3-4B original, con evaluación de KL realizada en ingles y coreano.
- Capacidad de ejecución en aceleradores Tenstorrent Tensix con formatos `bfloat4_b` y `bfloat8_b`, y ejecución trazada (traced decode) en `ttnn 0.83.0`.
- No soporta vision, audio ni thinking mode.

## Casos de uso
- Atencion al cliente automatizada: el modelo base gestiona conversaciones multi-turno con ventana de 262.144 tokens, permitiendo historiales largos y recuperacion de contexto sin truncar.
- Asistente de codigo en local sobre hardware Tenstorrent: el soporte de tool calling y su calidad de coding lo hacen adecuado para pipelines de completado y revisión en entornos con TT-QuietBox 2 y `tensix-runner`.
- Generacion de codigo en produccion: integración en CI/CD con `tenstorrent/tt-metal` para tareas de sintesis de scripts, explicación de errores y generacion de tests.
- Agentes de razonamiento multi-paso: el modelo puede encadenar llamadas a herramientas; conviene usar la variante BFP8 si se requiere maxima fidelidad (KL 0,00092) o BFP4 si se prioriza memoria y velocidad.
- Procesamiento de documentos largos: resumen y Q&A sobre contratos o informes de hasta 262.144 tokens en el modelo base, con despliegue en BFP4 para reducir footprint.
- Asistencia educativa y mates: explicación paso a paso con buen rendimiento en AIME25 (47,4) y HMMT25 (31,0) segun la tabla del modelo base.
- Evaluación comparativa de cuantizaciones en hardware Tenstorrent: uso del par BFP4/BFP8 para medir trade-offs de precision (KL) y throughput (pp512/tg128) en 1, 2 y 4 chips.
- Inferencia en clústeres de bajo consumo: con 73,5 W y 0,645 J/token en BFP4 con 1 chip, es viable para despliegues con restricciones energeticas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) especificos para esta cuantizacion en la informacion disponible. Si se publican datos del modelo base Qwen3-4B-Instruct-2507 (referencia, no de esta cuantizacion):

| Tarea | GPT-4.1-nano | Qwen3-30B-A3B non-thinking | Qwen3-4B non-thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |

Rendimiento de la cuantizacion Xylolabs en Tenstorrent Blackhole p300c (180 W TDP, batch 1, traced decode, MTP off, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.109,28 | 102,76 | 81,80 | 113,96 | 73,5 | 0,645 |
| `bfp4-packed/` | 2 | 6.072,06 | 145,41 | 111,80 | 166,82 | 128,0 | 0,767 |
| `bfp4-packed/` | 4 | 4.371,92 | 127,84 | 112,09 | 159,79 | 204,3 | 1,279 |
| `bfp8-packed/` | 1 | 4.302,26 | 84,06 | 72,02 | 87,11 | 78,6 | 0,903 |
| `bfp8-packed/` | 2 | 6.604,26 | 124,29 | 106,53 | 135,38 | 138,6 | 1,024 |
| `bfp8-packed/` | 4 | 7.877,70 | 132,95 | 114,50 | 144,26 | 218,8 | 1,517 |

Las capas 0, 18 y 35 alcanzan PCC >= 0,999968; greedy-32 coincide con Transformers (32/32 o 31+1/32). KL media: 0,04267 para BFP4 y 0,00092 para BFP8, calculada sobre 16.272 posiciones en inglés y coreano.

## Requisitos de hardware
- Acelerador obligatorio: Tenstorrent Tensix (Blackhole p300c medido; el repositorio menciona tambien Wormhole en las marcas registradas, pero no hay benchmarks en la informacion disponible).
- Tamanos empaquetados: `bfp4-packed/` 3,612 GB y `bfp8-packed/` 5,428 GB; el repo completo ocupa 7,5 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c con 73,5-218,8 W segun configuracion.
- No cabe en GPU consumer NVIDIA ni en CUDA: los pesos estan empaquetados en formato Tensix (`bfloat4_b`/`bfloat8_b`) y requieren `tensix-runner` v0.2.0 o superior y `ttnn 0.83.0` para ejecución nativa.
- Despliegue: `tensix-runner` (CLI `tensix-runner run <ruta> "<prompt>"`); descarga con `hf download` incluyendo `bfp4-packed/*`. Requiere unpack a BF16 con `tensix_bfp.packed unpack` para reutilizar pesos en otros runners.
- Rendimiento observado: mejores cifras en BFP4 con 2 chips (6.072,06 pp512, 166,82 tg steady) y BFP8 con 4 chips (7.877,70 pp512); la configuracion BFP4 con 1 chip es la mas eficiente energeticamente (0,645 J/tok). Latencia y throughput en GPU o CPU convencionales: no disponible.
- `llama.cpp`, vLLM, Ollama, TGI: no soportados directamente por el formato BFP Tensix, salvo tras unpack a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Formato | Benchmark/estado |
|---|---|---|---:|---|---|---|
| Qwen3-4B-Instruct-2507-Tensix-BFP4 (este) | 4,0B | 262.144 | Apache 2.0 | Tenstorrent Blackhole | safetensors empaquetado BFP4/BFP8 | KL 0,04267 (BFP4); pp512 3.109-7.877 segun chips/formato |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,0B | 262.144 | Apache 2.0 | GPU/CPU generica | safetensors BF16 | MMLU-Pro 69,6; GPQA 62,0; LiveBench 63,0 |
| Qwen3-4B non-thinking (version anterior) | 4,0B | 262.144 | Apache 2.0 | GPU/CPU generica | safetensors | MMLU-Pro 58,0; GPQA 41,7; LiveBench 48,4 |
| Qwen3-30B-A3B non-thinking (MoE) | 30B totales (A3B activos) | 262.144 | Apache 2.0 | GPU | safetensors | MMLU-Pro 69,1; GPQA 54,8; LiveBench 59,4 |
| GPT-4.1-nano (cerrado) | No disponible | No disponible | Propietaria | API | No disponible | MMLU-Pro 62,8; GPQA 50,3; LiveBench 41,5 |

No se dispone de resultados de benchmarks equivalentes para la cuantizacion Tensix BFP4 frente a otras cuantizaciones del mismo modelo (AWQ, GPTQ, GGUF Q4_K_M) en la informacion proporcionada.

## Limitaciones y advertencias
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Requiere hardware Tenstorrent; no es desplegable directamente en GPUs NVIDIA/AMD ni en stacks como vLLM, llama.cpp, Ollama o TGI sin unpack previo a BF16.
- La cuantizacion BFP4 introduce degradacion medible: KL media 0,04267 frente a 0,00092 de BFP8 sobre el conjunto de evaluación de 16.272 posiciones. Usar BFP8 si se prioriza fidelidad.
- El modelo base no soporta thinking mode y no produce bloques con etiquetas think; no debe esperarse razonamiento extendido tipo Qwen3 Thinking.
- La evaluación de KL reportada cubre solo inglés y coreano; no hay datos para otros idiomas.
- El recuento de parametros indicado por Hugging Face no ha sido verificado; no inferir VRAM a partir de el.
- Los benchmarks de latencia se midieron con tracing activado, MTP off y batch 1; throughput real en otras configuraciones puede diferir.
- Los tokens greedy-32 coinciden con Transformers solo en 32/32 o 31+1/32, lo que indica pequeñas divergencias por redondeo BFP.
- Riesgo de alucinacion y sesgos heredados del modelo base; no hay documentacion de mitigaciones especificas para esta cuantizacion.
- Licencia Apache 2.0, apta para uso comercial, con cambios documentados en el archivo NOTICE y con la LICENSE del modelo base.
- Existe un ID referenciado en el prompt de quickstart (`Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix`) que puede diferir del ID de este repositorio (`Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4`); conviene verificar rutas antes de desplegar.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación y benchmarks en el repo (BENCHMARKS.md): ver ruta `./BENCHMARKS.md` en el repositorio
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio QwenLM/Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Artículo referenciado en los tags: arxiv:2505.09388
- Chat Qwen: https://chat.qwen.ai
