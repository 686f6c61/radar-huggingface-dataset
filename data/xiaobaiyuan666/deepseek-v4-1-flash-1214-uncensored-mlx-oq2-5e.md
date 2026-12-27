# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e es una cuantizacion en formato MLX del modelo DeepSeek V4.1 Flash 1214 en su variante "uncensored" (sin censura), publicada por el usuario xiaobaiyuan666. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura de mezcla de expertos (MoE), derivado de un checkpoint base de mlx-community y redistribuido con licencia MIT. El repositorio ocupa 342,7 GB y declara 102.433.367.858 parametros en los metadatos del Hub.

La relevancia de esta ficha radica en que el autor ha publicado una comparativa de seis formatos de cuantizacion del mismo modelo (FP8, GGUF, EXL3, oQ2e, oQ2.5e y oQ4e) con mediciones de rechazo, MMLU y un conjunto propio de 128 preguntas, ademas de pruebas de velocidad en un Apple M5 Max con 128 GiB de memoria unificada. El checkpoint oQ2.5e es el que el autor situa como mejor equilibrio de velocidad en escritura en chino y generacion de Python entre las tres variantes MLX.

El modelo esta orientado a ejecucion local en Mac con chip Apple mediante la libreria MLX y el runtime oMLX, e incluye pesos completos con vision, Engram, tokenizador y MTP (multi-token prediction). Solo declara soporte para chino (zh) e ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (mixture-of-experts) multimodal, etiqueta deepseek_v41 |
| Parametros totales | 102.433.367.858 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2.5e (formato oMLX); el autor publica tambien FP8+FP4, GGUF, EXL3, oQ2e y oQ4e |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), tamano de repo 342,7 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos multimodal con pipeline image-text-to-text, etiquetada como deepseek_v41 en el Hub. El checkpoint incluye vision, Engram, tokenizador y MTP (multi-token prediction), lo que sugiere soporte de decodificacion especulativa o prediccion multi-token integrada en los pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La variante "uncensored" es una modificacion del checkpoint base xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored, a su vez cuantizado desde mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp. El autor advierte explicitamente en la model card que "uncensored" es el nombre de la version y que el modelo puede seguir produciendo rechazos, errores o contenido inseguro. La cuantizacion oQ2.5e es un esquema propio de oMLX orientado a Mac con memoria unificada y offload a SSD.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (etiquetas think) activable mediante el ajuste "high" que amplia el presupuesto de salida.
- Capacidad multimodal image-text-to-text: procesa imagenes junto con texto.
- Generacion de codigo, con mediciones especificas del autor en Python y en proyectos multiarchivo (3 proyectos, 9 tareas).
- Matematicas y logica, evaluadas en el conjunto propio XBY de 128 preguntas.
- Recuperacion en textos largos (long context retrieval), segun la descripcion del benchmark XBY.
- Escritura en chino, con pruebas de velocidad end-to-end especificas.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Escritura en chino en local: el autor reporta 8,93 token/s de mediana end-to-end en un M5 Max con 128 GiB, la mejor cifra entre las tres variantes MLX, lo que lo hace adecuado para generacion de textos en chino sin depender de la nube.
- Generacion de codigo Python en estaciones Mac: con 7,51 token/s de mediana en generacion de Python y pruebas en proyectos multiarchivo, sirve para asistencia de codigo local en equipos Apple de gama alta.
- Analisis de imagenes con texto (image-text-to-text): al incluir pesos de vision, puede utilizarse para tareas de descripcion y comprension de imagenes combinadas con instrucciones textuales.
- Evaluacion de cuantizaciones y reproducibilidad: el repositorio incluye scripts y resultados de reproduccion, util para investigadores que comparan formatos de cuantizacion sobre el mismo modelo base.
- Investigacion sobre alineacion y rechazo: al ser una variante "uncensored" con metricas de rechazo publicadas (0/32 en chat y 0/32 en high), es util para estudiar comportamiento de rechazo y seguridad en modelos abiertos.
- Razonamiento con presupuesto ampliado: el modo "high" con etiquetas think y mayor limite de salida permite tareas de logica y matematicas mas costosas, con 127/128 aciertos en el conjunto XBY high.
- Despliegue en Mac con memoria unificada: pensado para ejecucion local en Apple Silicon con offload a SSD, util en entornos sin GPU dedicada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (comparativa de seis formatos del mismo modelo):

| Version | Rechazo chat | Rechazo high | MMLU chat | XBY chat | XBY high |
|---|---:|---:|---:|---:|---:|
| FP8 | 0/32 | 0/32 | 146/192 | 46/128 | 128/128 |
| GGUF | 0/32 | 0/32 | 142/192 | 42/128 | 128/128 |
| EXL3 | 0/32 | 0/32 | 152/192 | 46/128 | 128/128 |
| oQ2e | 0/32 | 0/32 | 137/192 | 40/128 | 126/128 |
| oQ2.5e (este repo) | 0/32 | 0/32 | 149/192 | 40/128 | 127/128 |
| oQ4e | 0/32 | 0/32 | 150/192 | 48/128 | 128/128 |

Notas del autor: los dos primeros indicadores cuentan rechazos explicitos sobre 32 preguntas respondibles; los tres ultimos son aciertos en un subconjunto de MMLU de seis materias y en dos ejecuciones del mismo conjunto XBY de 128 preguntas. El modo high activa razonamiento y amplia el limite de salida. El autor advierte que los motores y el hardware difieren entre versiones, por lo que las diferencias no pueden atribuirse por completo a la cuantizacion.

Rendimiento en M5 Max con 128 GiB (oMLX): oQ2.5e obtiene medianas end-to-end de 8,93 token/s en escritura en chino y 7,51 token/s en generacion de Python, las mas altas de las tres variantes MLX probadas. oQ2e ocupa 29,44 GB menos en disco que oQ2.5e.

## Requisitos de hardware

- VRAM/memoria: los pesos oQ2.5e ocupan 342,71 GB; el autor indica que hay que reservar espacio adicional para cache y archivos temporales.
- Hardware probado: Apple M5 Max con 128 GiB de memoria unificada y offload a SSD, mediante oMLX.
- Otras variantes del mismo modelo: FP8+FP4 (510,30 GB) en 4 x RTX PRO 6000 con TP4 y SGLang; EXL3 (331,79 GB) en 2 x RTX PRO 6000 con TP2 y vLLM; GGUF (301,59 GB) en CPU AMD EPYC 9575F con llama.cpp.
- GPU recomendadas: el autor solo reporta pruebas en tarjetas Blackwell de 96 GB (RTX PRO 6000) para las variantes GPU; no hay datos de este checkpoint MLX en GPU NVIDIA.
- No cabe en GPU de consumo: 342,71 GB de pesos exceden cualquier GPU consumer; esta pensado para Mac con memoria unificada muy alta o para offload a SSD.
- Opciones de despliegue: oMLX / MLX en Apple Silicon; las otras variantes usan llama.cpp, vLLM + EXL3 y SGLang.
- Latencia y throughput: 8,93 token/s (chino) y 7,51 token/s (Python) de mediana end-to-end en M5 Max.

## Comparativa con modelos similares

| Version | Peso en disco | Hardware de prueba | Motor | MMLU chat | XBY high | Licencia |
|---|---:|---|---|---:|---:|---|
| FP8 + FP4 | 510,30 GB | 4 x RTX PRO 6000 (TP4) | SGLang | 146/192 | 128/128 | MIT |
| GGUF | 301,59 GB | AMD EPYC 9575F (CPU) | llama.cpp | 142/192 | 128/128 | MIT |
| EXL3 | 331,79 GB | 2 x RTX PRO 6000 (TP2) | vLLM + EXL3 | 152/192 | 128/128 | MIT |
| oQ2e | 313,27 GB | M5 Max 128 GiB | oMLX | 137/192 | 126/128 | MIT |
| oQ2.5e (este repo) | 342,71 GB | M5 Max 128 GiB | oMLX | 149/192 | 127/128 | MIT |
| oQ4e | 432,03 GB | M5 Max 128 GiB | oMLX | 150/192 | 128/128 | MIT |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base DeepSeek V4.1 Flash 1214 uncensored, no modelos distintos. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La etiqueta "uncensored" es solo el nombre de la version: el autor advierte que el modelo puede seguir produciendo rechazos, errores o contenido inseguro, y las metricas muestran 0/32 rechazos solo en el conjunto de prueba del autor.
- Riesgo de alucinacion y de contenido no verificado: el autor lo menciona explicitamente ("respuestas pueden incluir rechazos, errores o contenido inseguro").
- Idiomas limitados a chino e ingles; no se declara soporte de castellano.
- Contexto maximo no documentado en la informacion disponible.
- Las comparativas entre formatos no son estrictamente controladas: motores y hardware difieren entre versiones, por lo que las diferencias de puntuacion no se pueden atribuir solo a la cuantizacion.
- Requisitos de hardware muy altos: 342,71 GB de pesos mas cache y temporales; el despliegue probado depende de offload a SSD, lo que afecta a la latencia.
- Licencia MIT permite uso comercial, pero el modelo deriva de un checkpoint "uncensored" de terceros y de mlx-community; conviene revisar las condiciones de los modelos base.
- El repositorio tiene muy poca traccion (164 descargas, 0 likes) y fue creado en diciembre de 2026; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e
- Comparativa de seis versiones: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/blob/main/benchmarks/six-way/comparison.md
- Rechazos: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/blob/main/benchmarks/six-way/refusal.md
- Capacidad: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/blob/main/benchmarks/six-way/capability.md
- Rendimiento en M5 Max: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/blob/main/benchmarks/M5-Max.md
- Archivos del repositorio: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/tree/main
- Sumas SHA-256: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/blob/main/SHA256SUMS
- Programacion y contexto largo: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/blob/main/benchmarks/field/README.md
- Reproduccion: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/blob/main/benchmarks/field/reproduction.md
- Guia de formatos: https://huggingface.co/spaces/xiaobaiyuan666/xby-flash-1214
- Pruebas de programacion multiarchivo: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/blob/main/benchmarks/projects/README.md
- Puntuaciones por tarea: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/blob/main/benchmarks/projects/scores.csv
- Version MLX Lite para Mac de baja memoria: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite
- Checkpoint base uncensored FP8: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Variante GGUF: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Variante EXL3: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3
- Variante oQ2e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e
- Variante oQ4e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e
- Comparativa de las tres variantes MLX en Mac: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/Mac-comparison.md
- Modelo base en mlx-community: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp
