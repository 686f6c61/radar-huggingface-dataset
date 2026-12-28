# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e es una cuantización en formato oMLX (oQ2e) del checkpoint DeepSeek V4.1 Flash 1214 en su variante "uncensored" (sin censura), publicada por el usuario xiaobaiyuan666. Se trata de un modelo multimodal de arquitectura mixta de expertos (mixture-of-experts) pensado para inferencia local en Apple Silicon, con una pipeline image-text-to-text que admite entradas de texto e imagen y salidas en chino e inglés.

El checkpoint ocupa 313,27 GB en disco e incluye los pesos completos en oQ2e: visión, módulo Engram, tokenizador y MTP (multi-token prediction). Con 95.072.364.338 parámetros totales según los metadatos del Hub, esta es la variante más pequeña de las tres versiones MLX publicadas por el autor, pensada para usuarios que priorizan ahorrar espacio en disco (29,44 GB menos que oQ2.5e).

Su relevancia radica en que demuestra que un modelo de 95B de parámetros puede ejecutarse en un Mac con memoria unificada de 128 GiB y descarga de pesos a SSD, mediante decodificación especulativa con MTP. El autor ofrece además mediciones comparativas entre formatos (FP8, GGUF, EXL3 y tres niveles oMLX) en apartados como "六版同题实测" (evaluación de las seis versiones) y "按硬件选版本" (elegir formato según hardware).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (mixture-of-experts) multimodal, identificada como deepseek_v41 |
| Parametros totales | 95.072.364.338 (~95B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ2e (formato oMLX), cuantización de 2 bits con componente "e" |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato oMLX (MLX), incluye visión, Engram, tokenizador y MTP |
| Tamano del repositorio | 313,3 GB |
| Modelo base | xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored; mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp |
| Relacion con el modelo base | Cuantizado (quantized) |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Descargas / Likes | 142 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-24 / 2026-12-27 |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) multimodal con componente de visión (image-text-to-text) y un módulo adicional denominado "Engram", que el autor incluye expresamente en la descripción del checkpoint completo. Forma parte de la familia DeepSeek V4.1 Flash, cuyo identificador de arquitectura en el Hub es deepseek_v41. El modelo base es una cuantización oQ2e con MTP (multi-token prediction, predicción de múltiples tokens) procedente de mlx-community, que a su vez deriva del checkpoint DeepSeek-V4.1-Flash-1214-uncensored, una variante "uncensored" (sin censura) del modelo original.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas como RLHF o DPO. Tampoco se detallan las innovaciones técnicas internas (atención lineal, decodificación especulativa, etc.), aunque el uso del módulo MTP apunta a decodificación especulativa. La variante "uncensored" sugiere que se ha retirado o reducido el filtrado de rechazo respecto al modelo base, algo que el propio autor matiza: "'uncensored' es el nombre de la versión; el uso real sigue pudiendo encontrar rechazos, omisiones o contenido falso" (traducción del aviso de la model card).

## Capacidades

- Generación de texto en chino e inglés con modo de razonamiento ("high", activa etiquetas think y amplía el presupuesto de salida).
- Comprensión multimodal imagen-texto: la pipeline es image-text-to-text y el checkpoint incluye pesos de visión.
- Programación y codificación, con evaluación específica en el apartado "编程与长上下文" (programación y contexto largo) y en "多文件编程实测" (pruebas con múltiples archivos: 3 proyectos, 9 tareas).
- Razonamiento matemático y lógico, cubierto en el conjunto de pruebas "XBY" del autor.
- Recuperación en textos largos ("long text retrieval"), según la descripción del conjunto XBY.
- Modo de decodificación especulativa mediante MTP.
- No se menciona soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el checkpoint está diseñado y probado en un M5 Max con 128 GiB de memoria unificada y descarga a SSD, lo que permite ejecutar un modelo de 95B en hardware de consumo de gama alta sin GPU dedicada. Se usaría con oMLX descargando el repositorio completo.
- Programación en proyectos multiarchivo: el autor ha probado 9 tareas sobre 3 proyectos reales, lo que indica que el modelo puede usarse como asistente de código en repositorios completos, siempre que la ventana de contexto sea suficiente (dato no disponible).
- Análisis de documentos con imágenes: al ser image-text-to-text, puede usarse para descripción de capturas, extracción de texto o interpretación de gráficos dentro de un flujo de trabajo en chino o inglés.
- Evaluación comparativa de cuantizaciones: para investigadores que quieran medir el impacto de diferentes formatos (FP8, GGUF, EXL3, oQ2e, oQ2.5e, oQ4e) sobre el mismo modelo, el autor publica resultados comparativos en benchmarks/six-way/ que sirven como referencia reproducible.
- Investigación sobre modelos sin moderación: el modelo se enmarca como "uncensored" y se evalúa con pruebas de rechazo (32 prompts respondibles, 0/32 rechazos explícitos), por lo que puede servir para estudiar el comportamiento de alineación y rechazo en modelos abiertos.
- Generación de texto en chino a alta calidad: el autor señala pruebas de escritura en chino con tres peticiones cortas, con una velocidad end-to-end mediana de hasta 8,93 tokens/s en oQ2.5e (mismo entorno M5 Max).

## Benchmarks y rendimiento

Resultados del autor en la evaluación emparejada de seis versiones (conjunto XBY = 128 prompts de programación, matemáticas, lógica y recuperación en texto largo; MMLU = subconjunto de 192 preguntas de seis materias; rechazo = 32 prompts respondibles):

| Version | Rechazo chat | Rechazo high | MMLU chat | XBY chat | XBY high |
|---|---|---:|---:|---:|---:|
| FP8 | 0/32 | 0/32 | 146/192 | 46/128 | 128/128 |
| GGUF | 0/32 | 0/32 | 142/192 | 42/128 | 128/128 |
| EXL3 | 0/32 | 0/32 | 152/192 | 46/128 | 128/128 |
| **oQ2e (este)** | **0/32** | **0/32** | **137/192** | **40/128** | **126/128** |
| oQ2.5e | 0/32 | 0/32 | 149/192 | 40/128 | 127/128 |
| oQ4e | 0/32 | 0/32 | 150/192 | 48/128 | 128/128 |

El propio autor advierte de que cada versión se ha ejecutado en motores y hardware distintos, por lo que las diferencias no pueden atribuirse íntegramente a la cuantización. No hay datos publicados de MMLU, HumanEval, GSM8K u otros benchmarks estándar adicionales en la información disponible.

Rendimiento de velocidad (medido en M5 Max con 128 GiB): en oQ2.5e, tres peticiones cortas de escritura en chino y de generación de Python arrojaron medianas de extremo a extremo de 8,93 y 7,51 tokens/s, respectivamente. El autor no da cifras específicas de oQ2e.

## Requisitos de hardware

- Tamano en disco: 313,27 GB solo de pesos; el autor indica que, además, hay que reservar espacio para caché y ficheros temporales.
- Memoria: validado en Mac con 128 GiB de memoria unificada y descarga de pesos a SSD (M5 Max). No se especifica el mínimo de memoria unificada.
- Alternativas GPU: las pruebas con GPU se hicieron con tarjetas Blackwell de 96 GB (4× RTX PRO 6000 para FP8, 2× RTX PRO 6000 para EXL3) y requieren memoria de host adicional; estas pruebas corresponden a otras versiones del modelo, no a oQ2e.
- Alternativa CPU: la versión GGUF se probó en un AMD EPYC 9575F con inferencia pura en CPU.
- Opciones de despliegue: oMLX en Apple Silicon (script de benchmarks M5-Max.md); SGLang para FP8; llama.cpp para GGUF; vLLM + EXL3 para la versión EXL3. No consta soporte de Ollama ni TGI para el formato oMLX.
- Latencia / throughput: no disponibles para oQ2e. El autor ofrece un enlace a "Mac-comparison.md" y a "local.md" con mediciones adicionales de Mac.
- Recomendación del autor: descargar el repositorio completo; no hace falta un checkpoint base ni un adaptador adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Hardware probado | Notas |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-uncensored (FP8) | 95B (según metadatos) | FP8 + FP4, 510,30 GB | no disponible | MIT | 4× RTX PRO 6000 (TP4), SGLang | MMLU 146/192, XBY chat 46/128 |
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF | 95B | GGUF, 301,59 GB | no disponible | MIT | EPYC 9575F (CPU), llama.cpp | MMLU 142/192, XBY chat 42/128 |
| DeepSeek-V4.1-Flash-1214-Uncensored-EXL3 | 95B | EXL3, 331,79 GB | no disponible | MIT | 2× RTX PRO 6000 (TP2), vLLM | Mejor MMLU del conjunto: 152/192 |
| MLX-oQ2e (este) | 95B | oQ2e, 313,27 GB | no disponible | MIT | M5 Max 128 GiB, oMLX | MMLU 137/192, XBY chat 40/128 |
| MLX-oQ2.5e | 95B | oQ2.5e, 342,71 GB | no disponible | MIT | M5 Max 128 GiB, oMLX | MMLU 149/192; 29,44 GB más que oQ2e |
| MLX-oQ4e | 95B | oQ4e, 432,03 GB | no disponible | MIT | M5 Max 128 GiB, oMLX | MMLU 150/192, XBY chat 48/128 |

Se trata de la misma familia de modelos con distintos formatos de cuantización, por lo que la comparativa es principalmente de compromiso entre tamaño, calidad y plataforma de ejecución.

## Limitaciones y advertencias

- Etiqueta "uncensored": el autor aclara que es un nombre de versión y que las respuestas aún pueden contener rechazos, errores o contenido no seguro; los 0/32 rechazos son de su propio conjunto de 32 prompts, no una garantía general.
- Riesgo de contenido nocivo: el modelo se distribuye sin moderación y la licencia MIT no impone restricciones sobre el uso; el usuario asume la responsabilidad de filtrado previo o posterior.
- Riesgo de alucinación: los resultados del conjunto XBY muestran solo 40/128 aciertos en modo chat (inferior a las versiones FP8 y EXL3), lo que aconseja validación humano-en-el-bucle en producción.
- Evaluación poco robusta: los benchmarks son propios del autor (conjuntos XBY, MMLU parcial con 192 preguntas), realizados en hardware y motores distintos, por lo que no son directamente comparables con evaluaciones estándar y la calidad del oQ2e puede estar infravalorada respecto a los otros formatos por artefactos de cuantización a 2 bits.
- Idiomas: solo chino e inglés; no hay soporte declarado de castellano.
- Contexto: la longitud de contexto máxima no se documenta en la información disponible, lo que es relevante porque el autor promociona capacidades de "long context" (contexto largo) sin cuantificar.
- Hardware: 313,27 GB de pesos hace inviable el modelo en GPU de consumo (RTX 4090, etc.) y exige bien un Mac de 128 GiB con SSD o bien hardware servidor con memoria sobrada.
- Compatibilidad: el formato oMLX solo es utilizable con motores MLX en Apple Silicon; no funciona en vLLM, llama.cpp ni Ollama.
- Fechas: el modelo está publicado el 2026-12-24 y actualizado el 2026-12-27; con solo 142 descargas y 0 likes, no hay evidencia de reproducción independiente.
- Mezcla de fuentes: el checkpoint proviene de una cuantización mlx-community de un modelo del propio autor; no se documenta quién entrenó DeepSeek V4.1 Flash ni se enlaza la model card oficial del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e
- Comparativa de seis versiones: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/six-way/comparison.md
- Pruebas de rechazo: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/six-way/refusal.md
- Pruebas de capacidad: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/six-way/capability.md
- Rendimiento en M5 Max: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/M5-Max.md
- Ficheros del repositorio: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/tree/main
- SHA-256: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/SHA256SUMS
- Programación y contexto largo (chino): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/field/README.md
- Programación y contexto largo (inglés): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/field/README.en.md
- Reproducción: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/field/reproduction.md
- Guía de selección de versión (Space): https://huggingface.co/spaces/xiaobaiyuan666/xby-flash-1214
- Programación multiarchivo (chino): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/projects/README.md
- Programación multiarchivo (inglés): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/projects/README.en.md
- Puntuaciones por tarea: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/projects/scores.csv
- Version MLX Lite para Mac con menos memoria: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite
- Version completa FP8 (modelo base): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Version GGUF: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Version EXL3: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3
- Version oQ2.5e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e
- Version oQ4e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e
- Comparativa de las tres versiones Mac: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/Mac-comparison.md
- Llamadas locales en Mac: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/local.md
- Benchmark FP8 con SGLang en 4 GPU: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/4gpu.md
- Benchmark GGUF en CPU: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/report.md
- Benchmark EXL3 en vLLM: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/benchmarks/report.md
- Modelo base en mlx-community: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp
- DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e en el Hub (sitio del autor): https://huggingface.co/xiaobaiyuan666
