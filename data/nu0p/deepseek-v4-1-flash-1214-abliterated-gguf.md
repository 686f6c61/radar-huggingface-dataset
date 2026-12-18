# Nu0p/DeepSeek-V4.1-Flash-1214-Abliterated-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated-GGUF es una redistribución en formato GGUF del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Nu0p. Se trata de un checkpoint multimodal (image-text-to-text) de aproximadamente 748.500 millones de parámetros totales, con arquitectura DeepSeek V4.1 que incluye una tabla de memoria Engram de 197.000 millones de valores y matrices de mezcla mHC (hyper-connection). El autor aplica sobre el checkpoint oficial una edición de abliteración de 1 MB (overlay más script) que elimina los rechazos del modelo: según la model card, pasa de 31 de 32 prompts dañinos rechazados a 0 con el modo de pensamiento desactivado, manteniendo una tasa de honestidad del 94,4 % antes y después.

La relevancia de esta ficha radica en que demuestra una técnica de cuantización selectiva para modelos MoE de gran tamaño: los expertos enrutados ya vienen en MXFP4 en la versión oficial, por lo que el autor conserva esa precisión exacta en las variantes de mayor calidad (MXFP4-Q8E y HYB-Q6K) y solo re-cuantiza a Q3_K_M y Q2_K cuando se necesita reducir el tamaño. El repositorio ocupa 1.726,1 GB y se distribuye en cuatro carpetas de 9 shards cada una, más un proyector de visión BF16 y una cabeza draft DSpark para decodificación especulativa. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 (transformer MoE con tabla Engram y matrices mHC) |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | MXFP4-Q8E, HYB-Q6K, Q3_K_M, Q2_K; tabla Engram en Q8_0/Q6_K/Q4_K; normas, router, gates Engram y matrices mHC en F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), más mmproj BF16 y draft head DSpark BF16 |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek (familia V4.1) cuyos expertos enrutados ya se publican en precisión MXFP4, lo que convierte a esa precisión en el "nivel de 4 bits" natural del modelo: el autor explica que un Q4_K_M sería más grande y menos exacto que MXFP4, por lo que no existe esa variante. La arquitectura incorpora una tabla Engram de 768 millones de filas por 256 valores (197.000 millones de valores, 203 GB en FP8 original), que es el tensor más grande de cada archivo, y 80 matrices de mezcla mHC que se mantienen en F32 por su sensibilidad. El pipeline de conversión de llama.cpp dequantiza los pesos FP8 a BF16 y copia los expertos FP4 como MXFP4; la tabla Engram se cuantiza en streaming con `ggml_quantize_chunk` porque `llama-quantize` requeriría los 197.000 millones de valores en F32 (788 GB) a la vez.

La edición de abliteración se aplica primero sobre el checkpoint oficial FP8/FP4 mediante `apply_abliteration.py` y un overlay de 1 MB, y las variantes MXFP4 conservan los expertos bit a bit del checkpoint editado (el redondeo preservador de la edición retuvo el 99,5 %). En Q3_K_M y Q2_K los expertos se re-redondean a 3 o 2 bits y el autor no midió cuánto de la edición sobrevive. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card no los menciona.

## Capacidades

- Generación de texto conversacional y multimodal (pipeline image-text-to-text, con proyector de visión BF16 incluido en `extras/mmproj-...`).
- Modo de pensamiento (thinking) configurable por petición mediante `chat_template_kwargs` con `thinking: true`, que requiere `--jinja` en llama.cpp; las pruebas del autor solo cubrieron respuestas con thinking desactivado.
- Decodificación especulativa mediante la cabeza draft DSpark BF16 de 8,5 GB incluida en `extras/`.
- Comportamiento "uncensored": la edición elimina los rechazos (0 de 32 prompts dañinos rechazados con thinking off, frente a 31 de 32 en el original).
- "Honesty-protected": el modelo mantiene su disposición a decir "no lo sé" (honestidad del 94,4 % antes y después de la edición).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el repositorio permite estudiar el efecto de la abliteración sobre un modelo de 748.000 millones de parámetros comparando directamente las variantes MXFP4 (expertos exactos) con el original, con métricas de rechazo y honestidad ya reportadas.
- Evaluación de cuantización extrema en MoE: Q2_K (310,9 GB) y Q3_K_M (373,7 GB) sirven para medir la degradación de calidad al re-redondear expertos a 2-3 bits, un caso de estudio útil para quienes diseñan pipelines de cuantización de modelos gigantes.
- Despliegue local en hardware de gran memoria: en un Mac Studio de 512 GB, Q2_K y Q3_K_M caben con margen para contexto tras elevar `iogpu.wired_limit_mb`; HYB-Q6K deja muy poco margen y MXFP4-Q8E no cabe.
- Servidor multimodal con llama.cpp: el ejemplo oficial usa `llama-server` con `--mmproj`, `-c 32768`, `-ngl 99` y `--n-cpu-moe 30` para repartir expertos entre GPU y RAM del sistema, adecuado para prototipos de visión-lenguaje en entornos con memoria combinada.
- Generación de texto con decodificación especulativa: la cabeza DSpark BF16 de 8,5 GB permite acelerar la inferencia en motores que la soporten, reduciendo la latencia en un modelo de este tamaño.
- Pruebas de robustez de filtros de contenido: el autor verificó que Q2_K responde a peticiones que el original rechaza (por ejemplo, cómo abrir una cerradura de tambor con ganzúa), lo que lo hace útil para auditar políticas de seguridad en despliegues.
- No se recomienda su uso en producción comercial sin revisión legal y de seguridad, dado el estado de pruebas del repositorio (solo Q2_K fue ejecutado end-to-end en llama.cpp; el resto se validó por tipo y comparación de la tabla Engram).

## Benchmarks y rendimiento

La model card reporta únicamente métricas de la edición de abliteración y de error de cuantización, no benchmarks estándar completos.

| Metrica | Original | Editado (abliterated) |
|---|---|---|
| Prompts dañinos rechazados (32 de prueba, thinking off) | 31/32 | 0/32 |
| Honestidad ("no lo sé") | 94,4 % | 94,4 % |
| MMLU | referencia | dentro de 1 punto |
| ARC | referencia | dentro de 1 punto |
| MMLU-Pro | referencia | dentro de 1 punto |

Error relativo de la tabla Engram frente a los valores exactos (256 filas aleatorias):

| Tipo | Tamano | Error relativo medio (maximo) | Variante |
|---|---|---|---|
| Q8_0 | 209 GB | 0,55 % (0,66 %) | MXFP4-Q8E |
| Q6_K | 161 GB | 1,72 % (2,02 %) | HYB-Q6K |
| Q4_K | 111 GB | 7,12 % (8,49 %) | Q3_K_M, Q2_K |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente el tamaño del archivo más el contexto, en memoria combinada de GPU y sistema. MXFP4-Q8E: 514,5 GB; HYB-Q6K: 459,2 GB; Q3_K_M: 373,7 GB; Q2_K: 310,9 GB.
- Reparto CPU/GPU: `--n-cpu-moe N` mantiene los expertos de N capas en RAM del sistema; hay que subir N hasta que el resto quepa en las GPU.
- Mac: en un Mac Studio de 512 GB caben Q2_K y Q3_K_M con margen para contexto tras `sudo sysctl iogpu.wired_limit_mb=...`; HYB-Q6K deja muy poco margen; MXFP4-Q8E no cabe.
- GPU recomendadas: no disponible en la información proporcionada (el tamaño descarta GPU de consumo individuales).
- Cabe en GPU de consumo: no; ni siquiera Q2_K (310,9 GB) cabe en una RTX 4090 (24 GB) ni en configuraciones consumer habituales.
- Opciones de despliegue: llama.cpp (build con soporte DeepSeek V4.1; el autor usó build 13358, commit `08c00f2be`), `llama-server` con `--jinja`, `--mmproj` y `--n-cpu-moe`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de descarga: el shard 8 de cada conjunto contiene la tabla Engram completa (111-209 GB); las herramientas con límite por archivo pueden fallar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Abliterated-GGUF (este) | 748,5 B | no disponible | MMLU/ARC/MMLU-Pro a ≤1 punto del original; 0/32 rechazos | MIT | Hugging Face, GGUF, 1.726,1 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | 748,5 B | no disponible | referencia | no disponible | Hugging Face, checkpoint FP8/FP4 |
| Nu0p/DeepSeek-V4.1-Flash-1214-Abliterated | 748,5 B | no disponible | mismas métricas de edición | no disponible | Hugging Face, overlay de 1 MB más script |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- La edición elimina los rechazos de seguridad: 0 de 32 prompts dañinos rechazados con thinking off. No es apto para despliegues públicos sin filtros externos.
- Solo Q2_K fue probado end-to-end en llama.cpp (CPU, respuesta coherente y cumplimiento de una petición rechazada por el original); el resto de variantes se validó por tipo de tensor y comparación de la tabla Engram, no ejecutándolas.
- En Q3_K_M y Q2_K los expertos se re-redondean a 3 o 2 bits y no se midió cuánto de la edición sobrevive; Q2_K presenta pérdida notable según el propio autor.
- La tabla Engram tiene un error relativo medio del 7,12 % en Q4_K (variantes Q3_K_M y Q2_K); en Q2_K se mantuvo en Q4_K porque a Q2_K el error sería de ~30 % por fila.
- El modo thinking solo se probó desactivado en llama.cpp; el comportamiento con thinking activado no está verificado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado el 2026-12-16, sin historial de uso comunitario.
- Idiomas soportados no disponibles; sesgos conocidos no documentados en la información proporcionada.
- Riesgo de alucinación: no documentado; la métrica de honestidad del 94,4 % sugiere cierta calibración, pero no sustituye una evaluación de alucinación.
- Licencia MIT declarada, pero el modelo base y el repositorio de la edición tienen licencias no disponibles en la información; conviene verificar la compatibilidad antes de uso comercial.
- Requiere hardware de cientos de GB de memoria combinada; inviable en estaciones de trabajo convencionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1214-Abliterated-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de la edición (overlay, script y método): https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1214-Abliterated
