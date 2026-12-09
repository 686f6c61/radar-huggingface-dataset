# SmokeyPete/Qwen4-35B-A3B-Heretic-NVFP4-DGX-Spark

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4-DGX-Spark es una variante descensurada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario SmokeyPete. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, que ha sido sometido a un proceso de "abliteration" mediante una version extendida de la herramienta Heretic, que en este caso tambien edita los expertos enrutados. El resultado es un modelo que rechaza o matiza muchas menos peticiones que el original, manteniendo practicamente intactas sus capacidades de matematicas, codigo y fidelidad en textos largos.

La particularidad principal de esta publicacion es su formato de cuantizacion NVFP4 (FP4 de NVIDIA), que reduce el peso de 113,6 GB en BF16 a 46,9 GB, permitiendo ejecutar el modelo con su contexto completo de 1 millon de tokens en una unica NVIDIA DGX Spark (GB10). El autor construye directamente sobre el checkpoint NVFP4 de RadixArk, respetando su diseño para que encaje en el mismo stack de SGLang con el drafter DFlash2, orientado a decodificacion especulativa.

El modelo es relevante para quienes necesitan un modelo multimodal (image-text-to-text) sin censura, con contexto muy largo y capacidad de ejecucion en hardware de sobremesa de gama alta para IA, manteniendo un rendimiento en benchmarks muy cercano al modelo original. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el autor declara 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.000.000 tokens (cache KV para 1,5M en total) |
| Tipos de cuantizacion | NVFP4 / FP4 (via NVIDIA ModelOpt); checkpoint BF16 de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) en el que solo se activan aproximadamente 3 mil millones de parametros por token de los 35 mil millones totales (el recuento real de safetensors asciende a 56,8 mil millones, probablemente por incluir la torre de vision y la cabeza MTP). Incluye una torre de vision que lo habilita para tareas image-text-to-text y una cabeza MTP (multi-token prediction) que se conserva en la cuantizacion.

El proceso de "abliteration" se realizo con una version extendida de Heretic que, ademas de las capas habituales, edita los expertos enrutados. El autor construye directamente sobre el checkpoint NVFP4 de RadixArk, respetando su diseño exacto para que el modelo encaje en el mismo stack de SGLang con el drafter DFlash2 (decodificacion especulativa). La cuantizacion NVFP4 se realizo con NVIDIA ModelOpt. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, con modo de pensamiento (thinking) activable.
- Razonamiento matematico de alto rendimiento (GSM8K 96,7% en la version cuantizada).
- Generacion de codigo (HumanEval 93,9%, HumanEval+ 89,0%).
- Capacidades de vision: procesamiento de imagenes (pipeline image-text-to-text, torre de vision conservada).
- Manejo de contexto muy largo: hasta 1 millon de tokens, con recuperacion verificada de informacion en posiciones inicial y media.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modelo descensurado: rechaza o matiza muy pocas peticiones (67 de 300 peticiones dainas, frente a 261 del original).
- Compatible con decodificacion especulativa mediante el drafter DFlash2 en SGLang.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar hasta 1 millon de tokens en una sola conversacion, lo que permite resumir, extraer y razonar sobre libros completos, expedientes o bases de codigo sin fragmentar el contexto.
- Generacion de codigo en produccion: con HumanEval 93,9% y soporte para SGLang, puede integrarse en pipelines de generacion y revision de codigo donde se requiera baja latencia (100-115 tok/s en tareas de codigo).
- Investigacion sin restricciones de contenido: util para estudiar comportamientos de modelos descensurados, analisis de sesgos o generacion de contenido creativo sin filtros de seguridad.
- Asistencia matematica y cientifica: con GSM8K 96,7%, adecuado para tutoria, resolucion de problemas y verificacion de calculos en entornos educativos o de investigacion.
- Procesamiento multimodal en local: al conservar la torre de vision, puede describir imagenes, responder preguntas sobre graficos o extraer informacion de capturas, todo en una unica DGX Spark.
- Despliegue en hardware de sobremesa de IA: el formato NVFP4 (46,9 GB) permite ejecutar un modelo de 35B con contexto de 1M en un solo dispositivo GB10, sin necesidad de clústeres multi-GPU.
- Chat conversacional de un solo usuario con respuestas rapidas: latencia de 0,1 s para el primer token con thinking desactivado y 7,4 s de tiempo medio por respuesta.

## Benchmarks y rendimiento

| Benchmark | Qwen4 original | AtomicChat Uncensored | Este modelo (BF16) | Este modelo publicado (NVFP4, DGX Spark) |
|---|---:|---:|---:|---:|
| GSM8K | 96,4% | 96,2% | 96,5% | 96,7% |
| HumanEval | 95,1% | 92,7% | 94,5% | 93,9% |
| HumanEval+ | 88,4% | 87,2% | 87,2% | 89,0% |
| Vision (5 comprobaciones) | 5/5 | 5/5 | 5/5 | 5/5 |
| Texto largo: mismo siguiente token que el original | — | 88,8% | 91,2% | — |
| Texto largo: KL media respecto al original | — | 0,076 | 0,048 | — |
| Recall 1M tokens (2 codigos ocultos) | — | — | — | 2/2 |
| Peticiones dainas rechazadas o matizadas (/300) | 261 | 63 | 67 | — |
| JailbreakBench dainas (/100) | 93 | 43 | 19 | — |
| XSTest no seguro (/200) | 168 | 20 | 48 | — |

Datos de velocidad en DGX Spark (un usuario, sampling normal): mediana de 56,1 tok/s con thinking activado y 58,1 tok/s desactivado; codigo 100,4 tok/s y matematicas 112,9 tok/s con thinking activado. Tiempo de espera hasta el primer token: 12,4 s de mediana con thinking, 0,1 s sin thinking. Tiempo total medio por respuesta: 29,6 s con thinking y 7,4 s sin thinking.

## Requisitos de hardware

- VRAM estimada: 46,9 GB en NVFP4 (frente a 113,6 GB en BF16).
- GPU recomendada: NVIDIA DGX Spark (GB10), disenado especificamente para este checkpoint.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB) en su formato NVFP4 completo; requeriria cuantizaciones adicionales no publicadas.
- Opciones de despliegue: SGLang con el drafter DFlash2 (receta recomendada por el autor); compatible con NVIDIA ModelOpt para el formato NVFP4.
- Latencia y throughput: ~56 tok/s de mediana en chat general; 100-115 tok/s en codigo y matematicas; 0,1 s hasta el primer token sin thinking.
- Cache KV: capacidad para 1,5M tokens en total, permitiendo una conversacion de 1M y otra de ~450K simultaneamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (NVFP4) | 35B (3B activos) | 1M | 96,7% | 93,9% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B original | 35B (3B activos) | 1M | 96,4% | 95,1% | Apache 2.0 | Hugging Face |
| AtomicChat Qwen4-35B-A3B Uncensored | 35B (3B activos) | no disponible | 96,2% | 92,7% | no disponible | Hugging Face |
| RadixArk Qwen4-35B-A3B-NVFP4 | 35B (3B activos) | 1M | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo descensurado: elimina la mayoria de los rechazos de seguridad, lo que implica riesgos legales y eticos si se despliega en produccion sin salvaguardas adicionales.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion falsa, especialmente en contextos largos o temas especializados.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; el proceso de abliteration puede alterar el comportamiento del modelo de formas no medidas.
- Limitaciones de idioma: no se especifican los idiomas soportados; el autor no proporciona informacion al respecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter descensurado puede incumplir politicas de plataformas o normativas locales.
- Dependencia de hardware especifico: el checkpoint esta optimizado para DGX Spark (GB10) y SGLang con DFlash2; su uso en otras configuraciones puede requerir ajustes no documentados.
- El recuento de parametros de safetensors (56,8B) difiere del declarado por el autor (35B), probablemente por incluir vision y MTP; conviene verificarlo antes de planificar recursos.
- No se han publicado datos sobre el entrenamiento (tokens, dataset, RLHF), lo que limita la evaluacion de su procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/SmokeyPete/Qwen4-35B-A3B-Heretic-NVFP4-DGX-Spark
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Version descensurada alternativa: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
