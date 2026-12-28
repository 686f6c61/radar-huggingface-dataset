# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-EXL3 es una cuantización en formato EXL3 de 3 bits por peso (3 bpw) de la variante "uncensored" del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario `xiaobaiyuan666` en Hugging Face. El checkpoint deriva de `xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored` (variante FP8) mediante cuantización EXL3, y ocupa 331,8 GB de pesos completos con 218.691.507.682 parámetros registrados en los metadatos del Hub. La arquitectura se identifica como `deepseek_v41`, con soporte multimodal (pipeline `image-text-to-text`).

El modelo está pensado para entornos de servidor con dos tarjetas RTX PRO 6000 Blackwell de 96 GB en tensor-parallel de 2 (TP2), más memoria de host para parte de los pesos. Los expertos se empaquetan a 3 bits y 54 matrices conservan precisión FP8. En la evaluación publicada por el autor, el checkpoint EXL3 obtiene 0/32 rechazos explícitos en 32 preguntas respondibles y 152/192 aciertos en un subconjunto de MMLU, el mejor resultado de las seis variantes comparadas.

Su relevancia es acotada pero clara: permite ejecutar un modelo de más de 200.000 millones de parámetros en dos GPU Blackwell de 96 GB, frente a las cuatro GPU que requiere la versión FP8+FP4 de 510 GB, con una pérdida de capacidad moderada según las métricas del propio autor. No obstante, la denominación "uncensored" es solo una etiqueta de versión y no garantiza que desaparezcan los rechazos ni los errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (tag del Hub); detalles internos no disponibles |
| Parametros totales | 218.691.507.682 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3 bits por peso (3 bpw) en expertos; 54 matrices en FP8 |
| Idiomas soportados | no disponible (la model card incluye pruebas en chino e ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

La arquitectura declarada es `deepseek_v41`, accesible únicamente a través del tag del Hub; la model card no detalla el tipo de transformer, el número de capas, la atención ni la configuración de mezcla de expertos. El dato de parámetros totales (218.691.507.682) y la mención explícita a "expertos" en el empaquetado a 3 bpw sugieren un modelo de mezcla de expertos, pero no se confirma en la información disponible.

En cuanto al entrenamiento, no hay datos de tokens, composición del dataset ni del proceso de alineación (RLHF, DPO u otros). Lo que sí está documentado es el proceso de cuantización posterior: el checkpoint es resultado de cuantizar el modelo base sin censura a EXL3 en 3 bpw para expertos, preservando 54 matrices en FP8 tras ajustes del autor. La model card menciona "high" como modo con razonamiento activado y mayor presupuesto de salida, lo que implica la existencia de etiquetas think, sin más detalles sobre su implementación. El despliegue probado requiere una compilación personalizada de vLLM con soporte EXL3 y la runtime fijada por el autor.

## Capacidades

- Generación de texto e imagen-texto a texto (pipeline `image-text-to-text`).
- Capacidades de razonamiento, verificadas en el conjunto propio XBY de 128 preguntas que cubre programación, matemáticas, lógica y recuperación en textos largos.
- Modo de razonamiento extendido ("high"), con activación de las etiquetas think y mayor límite de salida; en la evaluación logra 128/128 en el conjunto XBY frente a 46/128 sin este modo en el mismo checkpoint.
- Programación: el autor publica pruebas en tres proyectos con nueve tareas y resultados de generación de Python.
- Contexto largo: la model card referencia pruebas de "programación y contexto largo", pero sin declarar la ventana máxima.
- Reducción de rechazos: 0/32 respuestas de rechazo explícito en el conjunto de prueba del autor.
- Soporte de tool calling, agentes y capacidades adicionales: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en servidor: el pipeline `image-text-to-text` permite analizar imagen y texto combinados en un entorno propio con dos RTX PRO 6000 Blackwell en TP2, sin depender de APIs externas.
- Investigación sobre alineación y comportamiento de modelos: la variante declara 0/32 rechazos en el conjunto del autor y publica métricas comparativas de rechazo y capacidad frente a las otras cinco variantes, lo que la hace útil para estudiar los efectos de la cuantización EXL3 sobre la seguridad.
- Evaluación de formatos cuantizados en GPU Blackwell: el checkpoint ofrece un punto de comparación directo con GGUF (301,59 GB en CPU) y FP8+FP4 (510,30 GB en cuatro GPU), relevante para decidir despliegues por presupuesto de memoria y número de aceleradores.
- Generación de código en proyectos de varias archivos: el autor documenta nueve tareas sobre tres proyectos con puntuaciones por pregunta en `benchmarks/projects/scores.csv`, un caso realista para pipelines de desarrollo asistido.
- Recuperación y análisis de textos largos con razonamiento: los 128/128 del conjunto XBY en modo "high" indican buen rendimiento en tareas compuestas de lógica, matemáticas y recuperación sobre documentos extensos, aplicable a análisis documental y respuesta sobre corpus propios.
- Investigación lingüística en chino e inglés: las pruebas publicadas se realizan en estos idiomas y el autor reporta latencias en tareas de escritura en chino y generación de Python sobre Mac, lo que sirve de referencia para aplicaciones en ambos idiomas, aunque no se declara un listado oficial de idiomas.
- Despliegue en estaciones de trabajo con memoria unificada: las variantes MLX oQ2e/oQ2.5e/oQ4e de la misma familia demuestran ejecución en un M5 Max con 128 GiB con velocidades de 8,93 y 7,51 token/s, un dato útil para prototipado local antes de pasar a servidores GPU.

## Benchmarks y rendimiento

La model card publica una comparativa de las seis variantes de la familia, con 32 preguntas respondibles para rechazo, un subconjunto de MMLU (192 preguntas) y dos ejecuciones del conjunto XBY (128 preguntas). El autor advierte que cada variante se ejecutó con motor y hardware distintos, por lo que las diferencias no pueden atribuirse solo a la cuantización.

| Version | Rechazo · chat | Rechazo · high | MMLU · chat | XBY · chat | XBY · high |
|---|---:|---:|---:|---:|---:|
| FP8 | 0/32 | 0/32 | 146/192 | 46/128 | 128/128 |
| GGUF | 0/32 | 0/32 | 142/192 | 42/128 | 128/128 |
| EXL3 (este repo) | 0/32 | 0/32 | 152/192 | 46/128 | 128/128 |
| oQ2e | 0/32 | 0/32 | 137/192 | 40/128 | 126/128 |
| oQ2.5e | 0/32 | 0/32 | 149/192 | 40/128 | 127/128 |
| oQ4e | 0/32 | 0/32 | 150/192 | 48/128 | 128/128 |

El OpenAI MMLU completo, HumanEval, GSM8K u otros benchmarks estándar no se publican en la información disponible.

## Requisitos de hardware

- Peso del checkpoint EXL3: 331,79 GB solo en archivos de pesos; el autor indica que además hay que reservar memoria de host para parte de los pesos y espacio para caché y ficheros temporales.
- Hardware probado por el autor: 2 × RTX PRO 6000 Blackwell de 96 GB con TP2 y vLLM + EXL3 (compilación personalizada).
- Comparativa de despliegues de la misma familia: FP8+FP4 de 510,30 GB en 4 GPU RTX PRO 6000 con TP4; GGUF de 301,59 GB en un AMD EPYC 9575F con llama.cpp en CPU; EXL3 de 331,79 GB en 2 GPU; MLX de 313,27 / 342,71 / 432,03 GB en un M5 Max con 128 GiB.
- GPU de consumo: no cabe en ninguna tarjeta consumidora disponible, dados los tamaños de 300 GB o superiores en todas las variantes.
- Velocidad medida: en Mac oMLX, oQ2.5e alcanza medianas de 8,93 y 7,51 token/s en solicitudes cortas de escritura en chino y Python (no son datos de EXL3 en GPU).
- Throughput y latencia específicos de EXL3 en las dos RTX PRO 6000: no disponibles; la model card enlaza un informe de rendimiento sin cifras en el extracto.

## Comparativa con modelos similares

| Modelo | Peso | Hardware probado | MMLU (subconjunto) | XBY · high | Licencia |
|---|---:|---|---:|---:|---|
| EXL3 (este repo) | 331,79 GB | 2 × RTX PRO 6000, vLLM + EXL3 | 152/192 | 128/128 | MIT |
| FP8 + FP4 | 510,30 GB | 4 × RTX PRO 6000, SGLang | 146/192 | 128/128 | MIT |
| GGUF | 301,59 GB | AMD EPYC 9575F, llama.cpp CPU | 142/192 | 128/128 | MIT |
| oQ4e (MLX) | 432,03 GB | M5 Max 128 GiB, oMLX | 150/192 | 128/128 | MIT |

El modelo comparable natural es el resto de formatos de la misma familia, todos con licencia MIT y la misma evaluación de 32/192/128 preguntas. No se dispone de datos de otros modelos de parámetros similares en la información proporcionada.

## Limitaciones y advertencias

- La etiqueta "uncensored" no implica ausencia total de rechazos: el autor admite que las respuestas pueden incluir rechazos, errores o contenido inseguro, aunque en sus pruebas el recuento fue 0/32.
- Riesgo de contenido peligroso incrementado: el ajuste del modelo busca reducir negativas, lo que traslada la responsabilidad de moderación al desplegador.
- Riesgo de alucinación no cuantificado: no hay evaluación de factualidad ni advertencia específica en la model card, pero un modelo cuantizado a 3 bpw con expertos empaquetados puede perder precisión en tareas sensibles.
- Métricas de la comparativa no directamente comparables: cada variante se ejecutó con distinto motor y hardware, según reconoce el propio autor.
- Idiomas: no se publica un listado oficial; las pruebas son en chino e inglés, así que el comportamiento en castellano no está verificado.
- Despliegue complejo: requiere una compilación personalizada de vLLM con soporte EXL3 y la versión fijada por el autor; no se documenta compatibilidad con llama.cpp, Ollama o TGI.
- Licencia MIT permite uso comercial y modificación, pero al tratarse de una cuantización de un modelo de terceros conviene revisar las condiciones del modelo base original y de las cuantizaciones previas (`diffbot/...`).
- Requisitos de memoria: 331,79 GB de pesos más memoria de host; no es viable en equipos de una sola GPU ni de consumo.
- 0 likes y 167 descargas en el momento de la consulta: comunidad muy reducida, lo que limita el soporte y la validación independiente.
- SHA-256 publicado en el repositorio para verificar integridad de los ficheros.

## Enlaces

- Repositorio principal: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3
- Ficheros: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/tree/main
- SHA-256: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/SHA256SUMS
- Modelo base sin censura: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base de cuantización: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000
- Comparativa de las seis versiones: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/benchmarks/six-way/comparison.md
- Rechazos: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/benchmarks/six-way/refusal.md
- Capacidad: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/benchmarks/six-way/capability.md
- Rendimiento: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/benchmarks/report.md
- Programación y contexto largo (español): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/benchmarks/field/README.md
- Programación y contexto largo (inglés): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/benchmarks/field/README.en.md
- Reproducción: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/benchmarks/field/reproduction.md
- Guía de formatos: https://huggingface.co/spaces/xiaobaiyuan666/xby-flash-1214
- Programación multiarchivo: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/benchmarks/projects/README.md
- Programación multiarchivo (inglés): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/benchmarks/projects/README.en.md
- Puntuaciones por tarea: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/benchmarks/projects/scores.csv
- Variante MLX Lite: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite
- Variante GGUF: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Variante MLX oQ2e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e
- Variante MLX oQ2.5e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e
- Variante MLX oQ4e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e
- Benchmarks SGLang en cuatro GPU: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/4gpu.md
- Benchmarks llama.cpp en CPU: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/report.md
- Comparativa en Mac oMLX: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/Mac-comparison.md
- Velocidades en M5 Max: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/blob/main/benchmarks/M5-Max.md
- Llamadas públicas desde Mac: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/local.md
- Throughput con dos nodos de cuatro GPU: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/8gpu.md
