# Xylolabs/Qwen3-4B-Thinking-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-GGUF es un repositorio de cuantizaciones GGUF calibradas con matriz de importancia (imatrix) del modelo Qwen/Qwen3-4B-Thinking-2507, publicado por Xylolabs. El modelo subyacente es un transformer denso de 4.022.468.096 parámetros (unos 4B) especializado en razonamiento en modo "thinking", desarrollado por el equipo Qwen de Alibaba. El repositorio ofrece 18 variantes de cuantización que van desde IQ1_S (1,06 GB) hasta Q8_0 (4,28 GB), todas en formato GGUF para su uso con llama.cpp.

La relevancia de esta publicación radica en que permite ejecutar un modelo de razonamiento de 4B en hardware muy modesto: la variante Q8_0 cabe en una GPU de 12 GB con una ventana de contexto de 32K, y las variantes de 2 a 3 GB pueden correr íntegramente en CPU o en GPUs de consumo de gama media. El repositorio incluye una tabla de fidelidad (divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y prosa reservada) que permite elegir el nivel de cuantización en función de la pérdida de calidad aceptable.

El repositorio acumula 23.767 descargas y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Su tamaño total es de 37,0 GB, correspondiente a la suma de todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según el modelo base Qwen3-4B-Thinking-2507); detalles específicos de capas y atención no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K mencionada para la variante Q8_0 en GPU de 12 GB (ventana nativa del modelo base no disponible) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (18 variantes) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con matriz de importancia imatrix incluida) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen3-4B-Thinking-2507 original, por lo que hereda su arquitectura: un transformer denso de aproximadamente 4.022 millones de parámetros. El sufijo "Thinking-2507" indica la variante de Qwen3 orientada a razonamiento explícito, que emite un texto intermedio de razonamiento antes de la respuesta final. Las especificaciones concretas de capas, cabezas de atención y datos de entrenamiento no se detallan en la información disponible de este repositorio.

El trabajo de Xylolabs se centra en la cuantización post-entrenamiento. Se empleó una matriz de importancia (imatrix, archivo Qwen3-4B-Thinking-2507-imat.imatrix) para calibrar las cuantizaciones de baja precisión, lo que según la model card mejora el comportamiento de las variantes tipo IQ frente a cuantizaciones estándar. El repositorio proporciona métricas de fidelidad frente al GGUF de referencia en BF16: divergencia KL media y acuerdo top-1 de token en WikiText-2 y en prosa reservada. Por ejemplo, Q8_0 alcanza una KL de 0,001171 y un 98,28% de acuerdo top-1 en WikiText-2, mientras que IQ1_S baja a una KL de 3,025038 y un 29,41% de acuerdo top-1. La propia model card recomienda IQ3_XXS (1,67 GB) frente a Q2_K para el mismo tamaño de archivo.

## Capacidades

- Generación de texto conversacional en modo razonamiento (thinking), emitiendo razonamiento intermedio antes de la respuesta; la model card menciona el término "etiquetas think".
- Razonamiento de varios pasos y resolución de problemas, al ser la variante Thinking del modelo base.
- Generación y análisis de código, tarea habitual en los modelos Qwen3.
- Capacidades matemáticas y lógica, derivadas del entrenamiento en razonamiento del modelo base.
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- Uso en llama.cpp y servidores compatibles con GGUF de llama.cpp.
- Capacidades multilingües: no confirmadas en este repositorio (idiomas "no disponibles" en los metadatos).
- Tool calling y uso como agente: no confirmados explícitamente en la información disponible.

## Casos de uso

- Ejecución local en portátiles y equipos sin GPU dedicada: con variantes de 1,06 GB a 2,50 GB (IQ1_S a Q4_K_M), el modelo puede correr en CPU mediante llama.cpp con llama-cli, lo que permite tener un modelo de razonamiento de 4B sin conexión a internet.
- Asistente de razonamiento en GPU de consumo de gama media: la variante Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) deja margen para un contexto amplio en tarjetas de 8 GB, manteniendo un 92-95% de acuerdo top-1 con la referencia BF16.
- Aplicaciones de contexto largo en GPU de 12 GB: la model card indica que Q8_0 (4,28 GB) cabe en una GPU de 12 GB con 32K de contexto, útil para análisis de documentos extensos o resumen de código.
- Evaluación de la pérdida de calidad por cuantización: el repositorio publica KL y acuerdo top-1 para cada variante, lo que permite a equipos de investigación elegir el punto de compromiso tamaño/fidelidad antes de desplegar.
- Integración en pipelines de generación de texto con servidores compatibles con llama.cpp: útil para prototipado rápido de chat o generación de texto con endpoints compatibles.
- Experimentación en laboratorio con razonamiento multi-paso: la variante Thinking permite estudiar el comportamiento de cadenas de razonamiento sin el coste de un modelo mayor, ajustando la cuantización según el presupuesto de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El repositorio publica métricas de fidelidad de cuantización frente al BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,06 GB | 3,025038 | 29,41% | 3,620272 | 19,70% |
| IQ1_M | 1,13 GB | 1,808929 | 45,38% | 2,151873 | 37,33% |
| IQ2_XXS | 1,25 GB | 1,013193 | 58,86% | 1,240838 | 53,58% |
| IQ2_XS | 1,35 GB | 0,604004 | 67,97% | 0,717815 | 64,81% |
| IQ2_S | 1,42 GB | 0,495976 | 70,41% | 0,586079 | 68,02% |
| IQ2_M | 1,51 GB | 0,379102 | 74,21% | 0,429158 | 73,43% |
| Q2_K | 1,67 GB | 0,309184 | 76,69% | 0,376487 | 74,98% |
| IQ3_XXS | 1,67 GB | 0,215395 | 80,41% | 0,241915 | 79,84% |
| IQ3_S | 1,90 GB | 0,108463 | 85,86% | 0,118483 | 85,27% |
| IQ3_M | 1,96 GB | 0,105451 | 86,15% | 0,111910 | 85,51% |
| Q3_K_M | 2,08 GB | 0,098871 | 86,38% | 0,111466 | 86,72% |
| IQ4_XS | 2,27 GB | 0,034857 | 91,54% | 0,036137 | 91,71% |
| IQ4_NL | 2,38 GB | 0,034554 | 91,66% | 0,035632 | 91,82% |
| Q4_K_S | 2,38 GB | 0,034398 | 91,89% | 0,035464 | 91,90% |
| Q4_K_M | 2,50 GB | 0,029217 | 92,47% | 0,031708 | 92,19% |
| Q5_K_M | 2,89 GB | 0,010457 | 95,20% | 0,012350 | 95,46% |
| Q6_K | 3,31 GB | 0,004391 | 96,83% | 0,005375 | 96,82% |
| Q8_0 | 4,28 GB | 0,001171 | 98,28% | 0,001327 | 98,22% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,06 GB (IQ1_S) y 4,28 GB (Q8_0) solo para los pesos, más memoria para el contexto KV; la model card indica que Q8_0 cabe en una GPU de 12 GB con 32K de contexto.
- GPU recomendadas: GPU de 12 GB o más para Q8_0 y contexto largo; GPU de 8 GB para Q4_K_M/Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: sí; las variantes de 1 a 3 GB pueden ejecutarse también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, con descarga directa mediante -hf), y servidores compatibles con GGUF de llama.cpp; la etiqueta "endpoints_compatible" indica compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles; no se publican medidas de tokens por segundo en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-GGUF | 4.022.468.096 | 32K (Q8_0 en 12 GB) | Fidelidad de cuantización publicada; sin benchmarks estándar | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-4B-Thinking-2507 (original) | 4.022.468.096 | No disponible | Referencia BF16 del repositorio | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3-4B-Thinking-2507 de terceros | 4B | No disponible | No disponible | Varía | No disponible |

La única comparación directa documentada es con el modelo base Qwen/Qwen3-4B-Thinking-2507, del que este repositorio es una cuantización calibrada. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión presentan pérdida sustancial de fidelidad: IQ1_S solo logra un 29,41% de acuerdo top-1 en WikiText-2, y IQ2_XXS un 58,86%; para uso en producción se recomienda al menos Q4_K_M (92,47%).
- Riesgo de alucinación propio de un modelo de 4B: los modelos pequeños de razonamiento pueden generar cadenas de razonamiento plausibles pero incorrectas; no hay datos de evaluación específicos en este repositorio.
- Idiomas soportados no documentados en este repositorio: la cobertura multilingüe debe verificarse con el modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, siempre que se cumplan las condiciones de la licencia (atribución y aviso de cambios).
- En producción, las variantes por debajo de Q4_K_M requieren validación de calidad en la tarea concreta; la tabla KL/top-1 es orientativa y se mide sobre texto general, no sobre tareas de razonamiento.
- El repositorio ocupa 37,0 GB en total; descargar todas las variantes no es necesario y consume espacio considerable.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de importancia: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-GGUF/blob/main/Qwen3-4B-Thinking-2507-imat.imatrix
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
