# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix es una exportación cuantizada del modelo Mistralai/Ministral-3-14B-Instruct-2512-BF16, publicada por Xylolabs como proyecto comunitario independiente para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un transformer de 14.000 millones de parámetros con capacidad de generación de texto y visión; esta versión elimina la torre de visión y su proyector, conservando únicamente el camino de texto cuantizado en formatos de bloque flotante propietarios del hardware Tensix (bfloat4_b y bfloat8_b).

La relevancia de esta ficha radica en que demuestra un flujo de cuantización orientado a NPUs de Tenstorrent mediante block floating point y GPTQ, con dos variantes empaquetadas (BFP4 y BFP8) que reducen el peso del modelo a 10,6 GB y 15,6 GB respectivamente, frente a los 23,5 GB del repositorio completo. El modelo mantiene la licencia Apache 2.0 del original y soporta once idiomas, incluidos español, inglés, francés, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Ministral-3-14B-Instruct-2512) |
| Parametros totales | 14.000 millones (14B) |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: bfloat4_b (MLP), bfloat8_b (atención y MLP), resto en bf16; empaquetado en carpetas `text-bfp4-packed/` y `text-bfp8-packed/` |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado tile-packed para Tensix; convertible a rejilla BF16 mediante `tensix_bfp.packed unpack`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 14.000 millones de parámetros de la familia Ministral-3, entrenado por Mistral AI con instrucciones y ajuste conversacional (formato chat template). Esta exportación no reentrena el modelo: aplica cuantización GPTQ con formatos de bloque flotante (bfloat4_b y bfloat8_b) específicos de Tenstorrent Tensix, dejando las capas restantes en bf16. La torre de visión y su proyector se excluyen deliberadamente, por lo que esta variante es solo de texto.

La cuantización se valida mediante divergencia KL frente al modelo BF16 original sobre 12.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con y sin plantilla de chat. La variante BFP4 alcanza una KL media de 0,01849 y la BFP8 de 0,00046, ambas por debajo del límite de 1,5 veces la referencia Q4_K_M. El autor no detalla el número de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO, ya que esos datos pertenecen a la model card de Mistral AI y no se reproducen aquí.

## Capacidades

- Generación de texto en once idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Razonamiento y respuesta conversacional con plantilla de chat (chat template).
- Generación de código y matemáticas (capacidades heredadas del modelo base Ministral-3-14B-Instruct).
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades de visión: ausentes en esta exportación (la torre de visión y el proyector se han eliminado).
- Modo thinking: no disponible en la información proporcionada.
- Ejecución nativa en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal, tt-nn y tt-forge.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo está empaquetado para ejecutarse en NPUs Blackhole (por ejemplo, TT-QuietBox 2) con tt-metal v0.81.1 y `simple_text_demo.py --use_hf_rope`, lo que permite servir generación de texto en hardware no-GPU con bajo consumo (76,1 W en decodificación según la model card).
- Asistentes conversacionales multilingües en producción: el soporte de once idiomas y la plantilla de chat lo hacen adecuado para atención al cliente en español, inglés, francés o alemán, siempre que el contexto requerido encaje en la ventana del modelo base (no especificada en esta ficha).
- Generación de código en pipelines internos: al heredar las capacidades de Ministral-3-14B-Instruct, puede integrarse en herramientas de autocompletado o revisión de código, ejecutándose en NPUs Tensix para reducir dependencia de GPUs.
- Prototipado de investigación en cuantización: las variantes BFP4 y BFP8 con métricas KL publicadas sirven para estudiar el impacto de block floating point en modelos de 14B, comparando fidelidad frente a BF16.
- Evaluación de rendimiento en NPUs: los datos de prefill (2.937 tok/s en pp512) y decodificación (20,4 tok/s en tg128) permiten dimensionar cargas de trabajo batch 1 en Blackhole p300c.
- Conversión y validación de pesos: el comando `tensix_bfp.packed unpack` permite reconstruir una rejilla BF16 en safetensors para inspección con Transformers, útil en auditorías de cuantización.
- Servicio de texto en entornos con restricciones de memoria: la variante BFP4 (10,6 GB empaquetados) reduce el footprint frente a los 23,5 GB del repositorio completo, facilitando el despliegue en nodos con memoria limitada.

## Benchmarks y rendimiento

Datos publicados en la model card para Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decodificación trazada simple, MTP off, tensix-runner `5fd3503` sobre TT-NN 0.83.0):

| Metrica | Valor (text-BFP8) |
|---|---|
| Prefill pp512 (tok/s) | 2.937 |
| Primer token con prompt de 512 tokens (ms) | 174,3 |
| Decode tg128 (tok/s) | 20,4 |
| Decode a profundidad 4096 (tok/s) | 19,6 |
| Potencia en decodificación (W) | 76,1 |
| KL media frente a BF16 (BFP4) | 0,01849 |
| KL media frente a BF16 (BFP8) | 0,00046 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 10,593 GB empaquetados para BFP4 y 15,627 GB para BFP8; el repositorio completo ocupa 23,5 GB.
- GPU recomendadas: no aplica de forma nativa; el modelo está orientado a NPUs Tenstorrent Tensix (Wormhole y Blackhole). Para ejecución en GPU sería necesario desempaquetar a BF16 y usar Transformers.
- Cabe en consumer GPU: no disponible como dato directo; el tamaño empaquetado (10,6-15,6 GB) sugiere que en BF16 no cabría en GPUs de 16 GB sin cuantización adicional.
- Opciones de despliegue: tt-metal v0.81.1 con `models/tt_transformers/demo/simple_text_demo.py --use_hf_rope` y `HF_MODEL=$WEIGHTS_DIR`; tensix-runner; tt-transformers (requiere tt-metal v0.81.1 y `--use_hf_rope`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta exportación.
- Latencia y throughput: prefill 2.937 tok/s (pp512), primer token 174,3 ms con prompt de 512 tokens, decodificación 20,4 tok/s (tg128) y 19,6 tok/s a profundidad 4096 en Blackhole p300c, batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix (BFP8) | 14B | No disponible | Prefill 2.937 tok/s, decode 20,4 tok/s en Blackhole p300c | Apache 2.0 | Hugging Face (116 descargas) |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | No disponible | Referencia BF16 (KL 0 frente a sí mismo) | Apache 2.0 | Hugging Face |
| Variante BFP4 del mismo modelo | 14B | No disponible | KL media 0,01849; 10,593 GB empaquetados | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de 14B (por ejemplo, Qwen o Llama) en la información proporcionada.

## Limitaciones y advertencias

- Sin capacidades de visión: la torre de visión y el proyector se han eliminado en esta exportación.
- Solo texto: no debe esperarse procesamiento de imágenes pese a que el modelo base pudiera soportarlo.
- Dependencia fuerte del stack Tenstorrent: requiere tt-metal v0.81.1, tt-nn 0.83.0 y `--use_hf_rope`; no es un checkpoint estándar de Transformers sin desempaquetar.
- Formato propietario de cuantización (block floating point bfloat4_b/bfloat8_b) que no es directamente compatible con vLLM, llama.cpp u Ollama.
- Riesgo de alucinación heredado del modelo base; no se han publicado evaluaciones de seguridad o sesgos en esta ficha.
- La licencia Apache 2.0 del modelo base incluye la cláusula de no infringir derechos de terceros, incluidos derechos de propiedad intelectual.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Longitud de contexto no especificada en la información disponible; debe consultarse la model card del modelo base para planificar cargas de contexto largo.
- El rendimiento medido es batch 1 con decodificación trazada simple y MTP desactivado; no representa escenarios de alta concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md dentro del repositorio de Hugging Face
- NOTICE y LICENSE: archivos incluidos en el repositorio de Hugging Face
