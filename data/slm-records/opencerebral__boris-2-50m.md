# SLM-Records/opencerebral__Boris-2-50M

## Resumen

Boris-2-50M es un modelo de lenguaje base de 48,9 millones de parámetros desarrollado por OpenCerebral, destilado del modelo Boris-2 (144M) y entrenado íntegramente en una única NVIDIA V100. Mantiene la arquitectura y el tokenizador de su profesor con aproximadamente un tercio del tamaño, eliminando la tabla de n-gramas presente en el modelo original. Se entrenó como un modelo de 11 capas y 52,2M de parámetros sobre 5000 millones de tokens de destilación, y posteriormente se podó a 10 capas y se "curó" con 500 millones adicionales de tokens.

El modelo resuelve un caso muy concreto: ofrecer una línea base de investigación de tamaño extremadamente reducido, con un coste de entrenamiento mínimo y una arquitectura con innovaciones poco habituales (la capa Canon y el reinicio de contexto en fronteras de documento). Es relevante para quienes estudian destilación, poda de modelos o el suelo empírico de las métricas de razonamiento a escala de 50M.

Es un modelo base: continúa texto, no sigue instrucciones ni mantiene conversaciones. No dispone de datos publicados sobre cuantización ni de soporte multilingüe más allá del inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con capa Canon (convolución depthwise causal de 3 taps sobre proyección QKV fusionada), sin tabla de n-gramas |
| Parametros totales | 48,9M (48.946.688 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, `custom_code`) |

Desglose adicional: 32,2M en bloques transformer, 16,8M en embeddings de tokens (atados a la salida), 10 capas, hidden size 512, 8 cabezas de 64 con atención multi-cabeza completa, MLP SwiGLU con dimensión interna 1408, RoPE con theta 10.000 y vocabulario de 32.768 tokens (BPE a nivel de byte heredado de Boris-2).

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 10 capas. Su rasgo diferencial es la capa **Canon**, presente en cada bloque: una convolución depthwise causal de 3 taps aplicada sobre la proyección QKV fusionada, de modo que cada posición mezcla las dos posiciones anteriores antes de la atención. Esta innovación se conserva del modelo profesor Boris-2, pero el modelo destilado omite la tabla de n-gramas que sí tenía el original. El entrenamiento empaquetaba varios documentos por secuencia, enmascarando atención y Canon en las fronteras de documento; el código de modelado reproduce este comportamiento mediante el flag `eos_resets_context` de la configuración.

Se destiló primero un modelo de 11 capas y 52,2M de parámetros durante 5000 millones de tokens, sobre una mezcla de datasets que incluye karpathy/climbmix-400b-shuffle, HuggingFaceTB/smollm-corpus y cosmopedia, dclm-baseline-1.0, UltraData-Math, MetaMathQA, orca-math-word-problems-200k y Calc-ape210k/Calc-mawps. Después se probaron dos métodos de poda para reducir a 10 capas: eliminar un bloque completo o estrechar todos los MLP. Se liberó la variante de eliminación de bloque, que perdió menos antes de la curación, y se curó con 500 millones de tokens adicionales de destilación. No se realizó selección de checkpoint ni de semilla. No se reportan etapas de RLHF ni DPO: es un modelo base puro.

## Capacidades

- Generacion de texto autoregresiva (continuacion de texto), no ajustado a instrucciones ni chat.
- Modelado de lenguaje en ingles con vocabulario BPE byte-level de 32.768 tokens.
- Razonamiento basico de sentido comun y fisica cotidiana (evaluado en HellaSwag, PIQA, WinoGrande).
- Conocimiento cientifico elemental (SciQ) y aritmetica de dificultad baja (ArithMark-2 y ArithMark-3).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles; no disponible para otros idiomas.
- Capacidades especiales: no dispone de modo de razonamiento, vision ni audio. La unica particularidad arquitectonica es la capa Canon descrita arriba.

## Casos de uso

- Investigacion en destilacion y poda: sirve como referencia reproducible de un pipeline completo (destilacion 11 capas -> poda a 10 capas -> curacion) con un coste minimo en una unica V100.
- Linea base de comparacion en benchmarks de 50M: permite medir cuanto baja cada metrica (HellaSwag, ARC, PIQA) respecto al profesor de 144M y a la version sin podar de 52,2M.
- Experimentos de arquitectura con la capa Canon: al convivir con transformers y `trust_remote_code`, permite activar o desactivar `eos_resets_context` y estudiar el efecto de la mezcla local previa a la atencion.
- Generacion de texto de continuacion para prototipado rapido: completar frases tecnicas o corpora en ingles con `do_sample=False` para pruebas de inferencia determinista.
- Estudio de tokenizacion BPE byte-level: el vocabulario de 32.768 tokens coincide con el de Boris-2, lo que facilita comparaciones controladas de tokenizacion a distintas escalas.
- Enseñanza y divulgacion de LLMs: un modelo de 48,9M se puede cargar, inspeccionar y ejecutar en un portatil o en CPU, lo que lo hace util para ilustrar pesos, capas y embeddings sin infraestructura.
- Evaluacion de pipelines de `lm-evaluation-harness` (v0.4.12): el autor reporta metricas zero-shot con `acc_norm` o `acc` segun la tarea, util para validar harnesses propios.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index y model card), zero-shot, pesos en float32, `lm-evaluation-harness` 0.4.12. Los campos `verified` estan marcados como `false` en el model-index: son resultados autodeclarados.

| Benchmark | Metrica | Boris-2-50M | Version 11 capas sin podar (52,2M) | Boris-2 profesor (144M) |
|---|---|---:|---:|---:|
| HellaSwag | acc_norm | 34,77 | 35,64 | 50,27 |
| ARC-Easy | acc_norm | 48,32 | 48,74 | 59,76 |
| ARC-Challenge | acc_norm | 26,79 | 27,05 | 32,00 |
| PIQA | acc_norm | 67,25 | 67,90 | 72,85 |
| MMLU (continuacion) | acc | 26,01 | 26,00 | 28,96 |
| WinoGrande | acc | 53,51 | 53,35 | 52,57 |
| OpenBookQA | acc_norm | 31,40 | 31,80 | 36,60 |
| SciQ | acc_norm | 70,80 | 72,90 | 85,10 |
| CommonsenseQA | acc | 19,25 | 19,82 | 20,88 |
| Media de nueve tareas | - | 42,01 | 42,58 | 48,78 |
| ArithMark-3 | acc_norm | 38,80 | 38,80 | 45,10 |
| ArithMark-2 | acc | 35,20 | 34,56 | no disponible |
| Open SLM Index | - | 20,88 | 21,68 | 34,19 |

La formula del Open SLM Index que reporta la model card es `(N(HellaSwag,25) + N(mean(ARC-E, ARC-C),25) + N(PIQA,50) + 0,65 * N(ArithMark-3,25)) / 3,65`, con `N(v,c) = 100(v-c)/(100-c)`. Solo los seis primeros benchmarks (HellaSwag, ARC-Easy, ARC-Challenge, PIQA, SciQ y WinoGrande) estan en el model-index del Hub; el resto procede de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 200 MB en float32 para pesos en bf16/fp32 completos (48,9M parametros x 4 bytes) mas la cache de KV; el repositorio ocupa 0,2 GB.
- GPU recomendadas: el autor entrenó en una única NVIDIA V100; para inferencia basta con cualquier GPU de segmento bajo.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta actual (RTX 3060, RTX 4090, GTX 1660, iGPU con suficiente memoria compartida), y tambien en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via soportada (codigo PyTorch personalizado). No se reportan convertidores ni soporte en vLLM, llama.cpp, Ollama o TGI; no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
|---|---:|---:|---|---|---|
| Boris-2-50M | 48,9M | 2048 | Apache 2.0 | Hugging Face (SLM-Records) | Media 9 tareas 42,01; Open SLM Index 20,88 |
| Boris-2 (profesor) | 144M | no disponible | no disponible | Hugging Face (opencerebral) | Media 9 tareas 48,78; Open SLM Index 34,19 |
| Version 11 capas sin podar | 52,2M | 2048 | Apache 2.0 (cf. model card) | intermedia, no liberada | Media 9 tareas 42,58; Open SLM Index 21,68 |

No se dispone en la informacion proporcionada de otros modelos comparables de 50M con los que contrastar parametros, contexto y licencia; indicar esa comparativa adicional como no disponible.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no mantiene chat y no responde preguntas como asistente.
- Solo ingles; cualquier otro idioma degradara las salidas.
- Ventana de contexto de 2048 tokens, sin mecanismos de extension.
- Riesgo alto de alucinacion por tamaña: el conocimiento factual y las metricas de razonamiento son propios de un modelo de 50M (MMLU 26,01; CommonsenseQA 19,25).
- Las metricas del model-index estan marcadas como `verified: false`: son autodeclaradas por el autor.
- Rendimiento inferior al profesor Boris-2 en practicamente todas las tareas, aunque WinoGrande es ligeramente superior (53,51 frente a 52,57).
- Requiere `trust_remote_code=True`: el modelo usa codigo PyTorch personalizado, con la implicacion de seguridad que ello conlleva en produccion.
- No se han publicado datos de cuantizacion, por lo que el comportamiento en GGUF, int8 o int4 es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de que es un modelo base y sus limitaciones de idioma y contexto deben considerarse antes de cualquier despliegue.
- No hay seleccion de checkpoint ni de semilla, ni informacion sobre sesgos especificos del corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/opencerebral__Boris-2-50M
- Modelo profesor Boris-2: https://huggingface.co/opencerebral/Boris-2
- Model card de referencia del autor: https://huggingface.co/opencerebral/Boris-2-50M
- Organizacion OpenCerebral en Hugging Face: https://huggingface.co/opencerebral
- Wiki del proyecto: https://wiki.kunix.org/
- Codigo: https://git.kunix.org/boris-2
- Sitio de OpenCerebral: https://oc.kunix.org/
- Licencia: https://huggingface.co/opencerebral/Boris-2-50M/blob/main/LICENSE
