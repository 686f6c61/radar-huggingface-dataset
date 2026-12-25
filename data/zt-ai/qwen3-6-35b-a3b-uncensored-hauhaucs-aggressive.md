# zt-ai/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen/Qwen3.6-35B-A3B, preparada por el usuario HauhauCS y redistribuida en el repositorio zt-ai. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite una inferencia sorprendentemente ligera para su tamano en disco. El autor afirma haber eliminado los rechazos del modelo original ("0/465 refusals") sin alterar el dataset ni las capacidades del modelo base.

La relevancia de esta ficha radica en dos factores: por un lado, es un modelo nativamente multimodal (texto, imagen y video) con una ventana de contexto nativa de 262K tokens, lo que lo sitúa en la gama alta de los modelos abiertos de su categoria; por otro, la variante "Aggressive" elimina los filtros de seguridad, lo que la hace interesante para investigación en alineacion, red-teaming y aplicaciones creativas sin restricciones, aunque plantea serias advertencias para despliegues en produccion.

El repositorio se publica bajo licencia Apache 2.0, con pesos en formato GGUF optimizados con importance matrix (imatrix) y cuantizaciones propietarias K_P ("Perfect") del autor. El modelo base es Qwen/Qwen3.6-35B-A3B de Qwen (Alibaba), del que hereda arquitectura, idiomas (ingles, chino y multilingue) y capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (linear attention + full softmax attention, ratio 3:1), 40 capas, 256 expertos, 8 enrutados por token |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B por forward pass |
| Longitud de contexto | 262K nativo (se recomienda mantener al menos 128K para preservar capacidades de razonamiento) |
| Tipos de cuantizacion | Q8_K_P, Q8_0, Q6_K_P, Q6_K, Q5_K_P, Q5_K_M, Q4_K_P, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_P, Q3_K_M, IQ3_M, Q2_K_P, IQ2_M, mmproj f16 (vision) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, LM Studio y runtimes GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B: un transformer de mezcla de expertos con 40 capas, 256 expertos y 8 expertos enrutados por token, con un ratio 3:1 entre atencion lineal y atencion softmax completa. Esta combinacion hibrida reduce el coste de atencion en contextos largos (hasta 262K tokens nativos) manteniendo la calidad de la atencion completa en las capas criticas. El modelo es nativamente multimodal: procesa texto, imagen y video mediante un proyector multimodal (mmproj) que se distribuye como archivo GGUF separado en f16 (899 MB).

La variante "Uncensored-HauhauCS-Aggressive" es un proceso de abliteration sobre los pesos del modelo base: se identifica la direccion de rechazo en el espacio de activaciones y se proyecta fuera de los pesos, eliminando la tendencia a rechazar peticiones. El autor indica que no se han modificado datasets ni capacidades, y que las cuantizaciones se generaron con importance matrix (imatrix) para preservar la calidad tras la abliteration. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base. Las cuantizaciones K_P son una propuesta del autor que, segun indica, mejora 1-2 niveles de calidad respecto a la cuantizacion base a cambio de un 5-15% de tamano adicional.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think) y no-thinking, con ajustes de sampling recomendados por el autor para cada modo.
- Capacidades multimodales nativas: texto, imagen y video (requiere el archivo mmproj junto al GGUF principal).
- Generacion de codigo y tareas de precision, con ajustes de sampling especificos recomendados (temperature 0.6 en modo thinking).
- Razonamiento matemático y tareas de varios pasos.
- Capacidades multilingues en ingles, chino y otros idiomas (etiqueta "multilingual").
- Compatibilidad con endpoints y chat template tipo Jinja en llama.cpp (flag `--jinja`).
- Modelo "uncensored": sin rechazos en la evaluacion del autor (0/465), con posible aparicion ocasional de disclaimers breves heredados del entrenamiento base.
- No se documenta en la informacion disponible si soporta tool calling / function calling ni agentes multi-paso de forma explicita.

## Casos de uso

- Investigacion en alineacion y red-teaming: el modelo permite explorar respuestas sin filtros de seguridad para estudiar sesgos, jailbreaks y comportamiento de modelos abliterated frente a sus originales alineados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones y contenido narrativo adulto o sensible que los modelos alineados suelen rechazar, con la ventaja de que el autor reporta 0/465 rechazos.
- Analisis de imagenes y video en local: al ser multimodal y caber en GPUs de consumo en cuantizaciones Q4, permite pipelines de descripcion de imagenes, extraccion de informacion visual y analisis de video sin depender de APIs.
- Asistente de codigo en local para entornos aislados: las cuantizaciones Q4_K_M (21 GB) y Q4_K_P (23 GB) caben en una RTX 4090 de 24 GB, permitiendo asistencia de codigo offline con contexto largo (hasta 128K+ tokens).
- Procesamiento de documentos extensos: la ventana de 262K tokens permite resumir contratos, libros o expedientes completos en una sola pasada, algo util para analisis legal y tecnico en local.
- Chat conversacional multilingue (ingles/chino): util para aplicaciones de atencion al cliente o traduccion en entornos donde se prioriza privacidad y ejecucion local.
- Experimentacion con cuantizaciones K_P: el modelo sirve como banco de pruebas para evaluar el impacto de las cuantizaciones "Perfect" del autor frente a cuantizaciones estandar (Q8_0, Q4_K_M, IQ4_NL) en tareas de razonamiento y multimodalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una metrica propia de rechazos ("0/465 Refusals") y las tablas de cuantizacion (BPW y tamano de archivo), sin comparativas con MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos): IQ2_M ~11 GB; Q3_K_M/IQ3_M ~15 GB; Q4_K_M ~21 GB; Q4_K_P ~23 GB; Q5_K_P ~28 GB; Q6_K_P ~31 GB; Q8_K_P ~44 GB. A esto hay que anadir el mmproj (899 MB) si se usa vision, y la KV cache, que puede ser significativa con contexto largo (262K tokens).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q4_K_P con contexto moderado; RTX 3090/4080 (24/16 GB) para cuantizaciones Q3/IQ3 o Q4 con contexto reducido; A100 40/80 GB, H100 80 GB o RTX 6000 Ada para Q6/Q8 y contexto largo.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M (21 GB) o IQ4_XS (19 GB) en tarjetas de 24 GB (RTX 3090, RTX 4090); en 16 GB caben IQ3_M (15 GB), Q3_K_M (15 GB) o IQ2_M (11 GB) con margen para KV cache limitada.
- Opciones de despliegue: llama.cpp (con flag `--jinja`), LM Studio, y en general cualquier runtime compatible con GGUF. Para endpoints compatibles se menciona la etiqueta "endpoints_compatible". No se documentan despliegues en vLLM o TGI para este formato GGUF.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones. Dado que solo ~3B parametros estan activos por token, el throughput deberia ser sustancialmente mayor que el de un modelo denso de 35B, pero no hay cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 35B | ~3B | 262K | Apache 2.0 | safetensors/GGUF | Modelo original alineado, con rechazos; misma arquitectura y capacidades |
| Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive (este) | 35B | ~3B | 262K | Apache 2.0 | GGUF | Variante abliterated, 0/465 rechazos, cuantizaciones K_P propietarias |
| Variante "Balanced" de HauhauCS | 35B | ~3B | 262K | Apache 2.0 | GGUF | Mencionada en la model card como futura, conserva algunas barreras de seguridad; no disponible aun |
| Otros modelos abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion de comparativas concretas en la documentacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes; la unica diferencia verificable es la ausencia de rechazos y el esquema de cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una abliteration del modelo base sin reentrenamiento, se eliminan los mecanismos de rechazo pero no los sesgos subyacentes del dataset original; no hay informacion disponible sobre evaluaciones de sesgo.
- Riesgo de alucinacion: el modelo puede generar contenido factualmente incorrecto o inventado, especialmente en modo non-thinking; no hay mediciones de tasas de alucinacion publicadas.
- Ausencia de barreras de seguridad: la variante "Aggressive" no rechaza peticiones dañinas, lo que la hace inapropiada para despliegues de cara al publico sin moderacion adicional. Puede generar contenido ilegal, peligroso o sensible sin aviso.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado; el autor no ofrece garantias.
- Limitaciones de contexto: aunque el contexto nativo es 262K, el autor recomienda mantener al menos 128K para preservar las capacidades de razonamiento; en cuantizaciones bajas (Q2/IQ2) la calidad degrada notablemente.
- Compatibilidad: las cuantizaciones K_P pueden aparecer como "?" en la columna de cuantizacion de LM Studio (problema de visualizacion, no de carga); el widget de compatibilidad de Hugging Face no reconoce K_P y puede mostrar menos archivos de los que existen.
- Vision: sin el archivo mmproj f16, el modelo pierde capacidades multimodales; la model card no detalla limitaciones especificas de vision (resolucion, video).
- Idioma: el soporte multilingue esta documentado pero no se detallan evaluaciones por idioma; el rendimiento fuera de ingles y chino puede ser inferior.

## Enlaces

- Modelo en Hugging Face (redistribucion): https://huggingface.co/zt-ai/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Repositorio original del autor (HauhauCS): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Discord del autor: https://discord.gg/SZ5vacTXYf
