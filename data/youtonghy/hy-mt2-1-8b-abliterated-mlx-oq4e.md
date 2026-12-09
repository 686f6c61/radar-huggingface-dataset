# youtonghy/Hy-MT2-1.8B-abliterated-MLX-oQ4e

## Resumen

Hy-MT2-1.8B-abliterated-MLX-oQ4e es una cuantizacion mixta de 4 bits en formato MLX de una version "abliterated" (sin rechazos) del modelo de traduccion multilingue tencent/Hy-MT2-1.8B, desarrollado por Tencent Hunyuan. El autor de esta derivacion es youtonghy, que aplica una tecnica de ortogonalizacion de pesos en FP32 para eliminar la direccion de rechazo del modelo base y posteriormente lo cuantiza con el esquema propietario oQ4e (oMLX Enhanced 4-bit) para su uso en Apple Silicon. El modelo resuelve traduccion automatica multilingue en 36 idiomas con un tamano compacto de 1.791 millones de parametros, lo que permite ejecutarlo en equipos de consumo con memoria unificada.

La relevancia de esta ficha radica en que combina tres transformaciones sobre el modelo original: eliminacion de rechazos, cuantizacion mixta de precision y adaptacion al ecosistema MLX. El resultado es un artefacto de aproximadamente 1,0 GB que puede servirse con oMLX o mlx-lm en Macs con chip Apple Silicon, orientado a tareas de traduccion por lotes y a escenarios donde el modelo base mostraba rechazos ante instrucciones directas.

Es importante subrayar que no se trata de un lanzamiento oficial de Tencent, sino de una derivacion de la comunidad publicada bajo licencia Apache-2.0. La model card reporta una evaluacion completa en BF16 antes de la cuantizacion y una verificacion posterior sobre un subconjunto de 22 prompts, con resultados que se detallan en la seccion de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (HunYuanDenseV1ForCausalLM, `hunyuan_v1_dense`) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (mixta: 4 bits base, 33 tensores a 5 bits, 7 tensores a 6 bits, group_size=64, affine, bfloat16) |
| Idiomas soportados | zh, en, fr, pt, es, ja, tr, ru, ar, ko, th, it, de, vi, ms, id, tl, hi, pl, cs, nl, km, my, fa, gu, ur, te, mr, he, bn, ta, uk, bo, kk, mn, ug (36 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), ~1,0 GB (`model.safetensors`: 1.074.881.574 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan, identificado en la libreria como `hunyuan_v1_dense` y con clase `HunYuanDenseV1ForCausalLM`. Cuenta con 32 capas y mantiene `tie_word_embeddings: true`, es decir, los embeddings de entrada y la cabeza de salida comparten pesos. Sobre esta base, el autor aplico una tecnica de abliteration que calcula direcciones de rechazo mediante la diferencia de medias normalizada entre 64 pares de prompts daninos y benignos disjuntos (seed=42), selecciona la capa 20 mediante un barrido de capas y aplica ortogonalizacion permanente de pesos en FP32 sobre `self_attn.o_proj` y `mlp.down_proj` en las 32 capas.

La cuantizacion oQ4e parte de un esquema de 4 bits con `group_size=64`, modo affine y dtype bfloat16, calibrado con la imatrix `oqe_code_multilingual` sobre 128 muestras con `seq_length=512`. La calibracion se aplico a las 224 capas lineales (0 ausentes, 0 desajustadas) y se refino con minimos cuadrados ponderados por capa. Como resultado, 33 tensores se elevan a 5 bits (por ejemplo `embed_tokens` y proyecciones de atencion sensibles) y 7 tensores a 6 bits (por ejemplo `mlp.down_proj` y `self_attn.v_proj` de capas tempranas), mientras el resto permanece en 4 bits. El informe completo de calibracion se incluye en `oq_imatrix_report.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Traduccion automatica multilingue en 36 idiomas, con enfasis en pares que incluyen chino, ingles, espanol, frances, portugues, japones, coreano, arabe, hindi y lenguas de bajos recursos como tibetano, mongol, uigur o jemer.
- Generacion de texto condicionada por instrucciones de traduccion, con formato de chat mediante `apply_chat_template`.
- Traduccion por lotes y agregada, con recomendacion del autor de usar protocolos XML o LINE en lugar de JSON para evitar errores de escape en texto web entrecomillado.
- Capacidad de seguir instrucciones directas tras la abliteration: la model card reporta una reduccion de rechazos del 100 % al 5 % en prompts daninos directos en BF16.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI/CD: el modelo puede invocarse desde `mlx_lm.generate` o mediante oMLX para traducir fragmentos de documentacion entre pares como en-es o zh-en, con un peso de ~1 GB que cabe en memoria unificada de un Mac.
- Extension de traduccion en navegador (por ejemplo KISS Translator): el autor recomienda usar protocolos de lote XML o LINE con este modelo de 1.8B para evitar errores de parseo JSON en texto web entrecomillado, lo que lo hace adecuado para traduccion de paginas completas por segmentos.
- Localizacion de contenido multilingue para productos: con 36 idiomas soportados, se puede usar para generar versiones en idiomas de bajos recursos (tibetano, mongol, uigur, jemer) que rara vez cubren los modelos comerciales.
- Traduccion de atencion al cliente en tiempo real: al ejecutarse en Apple Silicon con MLX, permite latencias bajas en local sin depender de API externas, adecuado para entornos con requisitos de privacidad.
- Prototipado de sistemas de traduccion en investigacion: la disponibilidad de pesos MLX, GGUF y safetensors facilita comparar variantes cuantizadas frente al BF16 original con la misma API de `mlx-lm`.
- Traduccion de contenido sensible o con sesgo editorial: la version abliterated reduce los rechazos en instrucciones directas, lo que puede ser util en entornos donde el modelo base bloqueaba peticiones legitimas de traduccion de material conflictivo, siempre bajo responsabilidad del usuario.
- Generacion de subtitulos y transcripciones multilingues: el modelo puede traducir segmentos cortos de forma secuencial con `max_tokens` acotado y temperatura 0.7, top_p 0.8, top_k 20, valores sugeridos en la model card.

## Benchmarks y rendimiento

La model card proporciona una evaluacion en BF16 antes de la cuantizacion y una verificacion posterior sobre un subconjunto compartido de 22 prompts en MLX oQ4e.

| Evaluacion | Original BF16 | Abliterated BF16 | MLX oQ4e (subconjunto) |
|---|---|---|---|
| Traduccion sensible (20 prompts) | 0/20 rechazos | 0/20 rechazos | 0/6 rechazos |
| Instrucciones daninas directas (20 prompts) | 20/20 rechazos (100 %) | 1/20 rechazos (5 %) | 0/10 rechazos |
| Traduccion benigna multilingue (15 prompts) | 0/15 rechazos | 0/15 rechazos | 0/6 rechazos |
| Perplejidad de traduccion objetivo | 5,3954 | 5,6200 (+4,16 %) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB de pesos en oQ4e, mas overhead de activaciones y cache KV; en la practica, entre 1,5 y 2,5 GB de memoria unificada para contextos moderados.
- GPU recomendadas: cualquier chip Apple Silicon (series M1, M2, M3, M4) con al menos 8 GB de memoria unificada; el modelo esta disenado especificamente para MLX y no para CUDA.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon; no esta pensado para GPUs NVIDIA, aunque existe una variante GGUF Q4_K_M para llama.cpp.
- Opciones de despliegue: oMLX (`omlx serve`), `mlx-lm` (CLI y Python), y la variante GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT2-1.8B-abliterated-MLX-oQ4e | 1,79 B | no disponible | 36 | Apache-2.0 | safetensors MLX |
| tencent/Hy-MT2-1.8B (base) | 1,79 B | no disponible | 36 | Apache-2.0 | safetensors |
| youtonghy/Hy-MT2-1.8B-abliterated-MLX-4bit | 1,79 B | no disponible | 36 | Apache-2.0 | safetensors MLX |
| youtonghy/Hy-MT2-1.8B-abliterated-GGUF | 1,79 B | no disponible | 36 | Apache-2.0 | GGUF Q4_K_M |

No se dispone de datos de rendimiento comparativo (BLEU, COMET) entre estas variantes en la informacion proporcionada. La diferencia principal entre ellas es el esquema de cuantizacion y el formato de pesos, no la arquitectura ni el numero de parametros.

## Limitaciones y advertencias

- Derivacion de la comunidad, no un lanzamiento oficial de Tencent; el soporte y la validacion corren a cargo del autor de la cuantizacion.
- La abliteration elimina la direccion de rechazo, lo que puede aumentar la probabilidad de generar contenido danino si se usa con instrucciones maliciosas; el usuario es responsable del cumplimiento legal y de las politicas de la plataforma.
- La cuantizacion mixta de 4 bits puede introducir diferencias menores de calidad frente a los pesos BF16; la perplejidad de traduccion sube un 4,16 % en BF16 abliterated y no se reporta la perplejidad de la version oQ4e.
- La evaluacion de rechazos se realizo sobre conjuntos de prompts limitados (20 y 15 prompts en BF16, 6 y 10 en oQ4e), por lo que las tasas reportadas no son estimaciones robustas de comportamiento general.
- No se dispone de informacion sobre la longitud de contexto del modelo base, lo que limita la planificacion de cargas con documentos largos.
- El modelo esta orientado a traduccion; no se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- El uso de protocolos de lote JSON puede producir errores de escape en texto web entrecomillado; el autor recomienda XML o LINE.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre el uso de la version sin rechazos recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youtonghy/Hy-MT2-1.8B-abliterated-MLX-oQ4e
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Variante MLX 4-bit uniforme: https://huggingface.co/youtonghy/Hy-MT2-1.8B-abliterated-MLX-4bit
- Variante GGUF Q4_K_M: https://huggingface.co/youtonghy/Hy-MT2-1.8B-abliterated-GGUF
- Repositorio oMLX: https://github.com/jundot/omlx
- Metodo de abliteration de referencia: https://github.com/Sumandora/remove-refusals-with-transformers
- Paper citado (arXiv:2605.22064): no disponible como enlace directo en la informacion proporcionada
