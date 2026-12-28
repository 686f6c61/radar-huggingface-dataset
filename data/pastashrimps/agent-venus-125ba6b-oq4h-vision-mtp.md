# pastashrimps/Agent-Venus-125BA6B-oQ4h-Vision-MTP

## Resumen

Agent-Venus-125BA6B (oQ4h) es una cuantización de 4 bits del modelo inclusionAI/Agent-Venus-125BA6B, publicada por el usuario pastashrimps. Se trata de un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros totales con 6.000 millones de parámetros activos por token, orientado a casos de uso de tipo agente, uso de herramientas (tool calling) y entrada de imagen y texto.

La publicación está pensada específicamente para Apple Silicon mediante la librería MLX (formato oMLX / oQ4h Trellis V2). La conversión reduce los pesos de 360,00 GB en BF16 a 107,58 GB en 20 ficheros safetensors, manteniendo la torre de visión en BF16 y la capa de borrador nativa de predicción multi-token (MTP). El contexto configurado alcanza las 262.144 posiciones.

Su relevancia radica en que permite ejecutar un modelo MoE de 125B en memoria unificada de un Mac de gama alta (probado en un M5 Ultra con 256 GiB), algo inviable en BF16. Es un repositorio recién creado (28 de diciembre de 2026) con escasas descargas, por lo que conviene tratarlo como un paquete experimental de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) de tipo transformer, con 48 capas principales, 36 capas de atención lineal y 12 capas de atención completa; torre de visión de 27 bloques; capa híbrida MTP |
| Parametros totales | 125B (etiqueta del modelo; el recuento no está verificado) |
| Parametros activos | 6B por token |
| Longitud de contexto | 262.144 posiciones (según configuración) |
| Tipos de cuantizacion | 4 bits (oQ4h Trellis V2); expertos en T5/T4, tabla PLE en 4 bits afinado por grupos de 32, proyecciones de siete bloques de atención completa en 8 bits, embeddings y cabeza de salida en 8 bits; torre de visión en BF16 |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (licencia "other") |
| Formato de pesos | safetensors (20 shards; 30 ficheros totales para carga, 107.607.948.697 bytes / 100,22 GiB) |

## Arquitectura y entrenamiento

El modelo es un MoE con 48 bancos principales de 512 expertos cada uno, del que se seleccionan 10 expertos por token (T5 en 25 capas y T4 en 23). Incluye expertos compartidos (T6 en las 48 capas principales) y una tabla PLE de n-gramas con 51.200 millones de valores repartidos en 128 particiones. La atención combina 36 capas lineales y 12 de atención completa. La torre de visión tiene 27 bloques más un merger (333 tensores en BF16), y la predicción multi-token se apoya en una capa híbrida de borrador con su propio banco de expertos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO. La model card del repositorio cuantizado detalla el proceso de conversión (paso de 163 shards BF16 a 20 shards safetensors, reducción del 70,1 %), pero no el entrenamiento del modelo base. El equipo original de Venus publica sus propios resultados en el paper arXiv 2612.39625.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable (por defecto nivel `xhigh` en la plantilla; el autor recomienda `medium` para respuestas más cortas).
- Comprensión de imágenes (pipeline image-text-to-text): lectura de gráficos y texto en imagen, con la torre de visión habilitada.
- Tool calling y function calling; el autor verificó una secuencia de 8 llamadas con acierto en 10 de 10 ejecuciones con la cabeza MTP por defecto.
- Uso como agente con razonamiento multi-paso (el autor probó corrección de expresiones Python en varios archivos).
- Decodificación especulativa mediante MTP (predicción multi-token) nativa, con profundidad adaptativa recomendada de 3.
- Capacidades multilingües limitadas a inglés y chino.
- Procesamiento de prompts largos: el autor probó hasta 65.014 tokens de prompt, con el límite configurado en 262.144.
- No se probó vídeo ni control de escritorio (descubrimiento explícito del autor).

## Casos de uso

- Agentes de automatización de herramientas: el modelo mantiene secuencias de tool calls (verificado con 8 llamadas encadenadas) y puede orquestar flujos multi-paso en un entorno local de Apple Silicon.
- Asistente de programación con razonamiento: corrección y refactorización de ficheros de código con pensamiento activado en nivel `xhigh`, útil para tareas que requieren planificación antes de escribir.
- Análisis de documentos técnicos en imagen: extracción de encabezados, gráficos y tablas de capturas o PDFs renderizados, aprovechando la torre de visión en BF16.
- Atención al cliente en inglés o chino: conversaciones multi-turno con ventana de 262.144 tokens que permiten incluir historiales extensos y bases de conocimiento largas.
- Procesamiento de prompts masivos en local: tareas de recuperación y resumen sobre entradas de hasta ~65.000 tokens (límite probado) sin salir del equipo.
- Despliegue de un MoE grande en estación de trabajo Mac: prototipado y evaluación de modelos de 125B en memoria unificada de 256 GiB cuando no se dispone de GPU de centro de datos.
- Investigación sobre decodificación especulativa: evaluación de MTP con y sin cabeza BF16 en entorno MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sólo reporta pruebas propias:

| Prueba | Resultado |
|---|---|
| Corrección de dos expresiones Python por tarea (162 entradas enteras) | 4 de 5 tareas resueltas con pensamiento desactivado; la tarea fiscal falló con `xhigh` y se resolvió en 4 de 4 repeticiones |
| Secuencia de 8 llamadas a herramientas | Acierto en 10 de 10 ejecuciones (cabeza MTP por defecto) |
| Lectura de encabezados en imagen | Correcta en el gráfico de referencia de Venus (comprobación básica) |
| Recuperación con prompts largos | Hasta 65.014 tokens de prompt; error detectado con fila de inventario partida (corregido) |

Rendimiento medido por el autor en un M5 Ultra con 256 GiB (ejecuciones en caliente, 30 tareas):

| Escenario | Aciertos | Tiempo total | Mediana primer token | Decodificación | Borradores aceptados | Pico Metal |
|---|---:|---:|---:|---:|---:|---:|
| Venus solo | 25/30 | 29,28 s | 215 ms | 136,8 tok/s | 1.013/1.082 | 102,58 GiB |
| Venus con 5 workers Nano 95B | 25/30 | 106,73 s | 320 ms | 58,7 tok/s | 1.012/1.083 | 158,22 GiB |

## Requisitos de hardware

- Memoria: el repositorio ocupa 107,6 GB en disco; el pico medido en Metal es de 102,58 GiB con Venus solo y 158,22 GiB con cinco workers adicionales cargados. El autor advierte que la memoria unificada debe dejar margen para el sistema operativo, aplicaciones, caché KV y prefill.
- Plataforma: Apple Silicon exclusivamente (MLX / oMLX). Requiere un loader con soporte de `qwen4_exp` y oQh Trellis V2; el autor usó una compilación parcheada localmente de oMLX 0.8.9 con motor MLX VLM.
- GPU: no aplica CUDA. El hardware probado es un Mac M5 Ultra con 256 GiB de memoria unificada.
- Consumidor: no cabe en GPUs de consumo convencionales (ni VRAM de 24-48 GB); encaja en Mac de gama alta con 128-256 GiB.
- Despliegue: oMLX (0.8.9 parcheado); no se ha probado con loaders MLX genéricos ni compilaciones sin modificar. No hay conversión GGUF ni soporte vLLM/TGI indicado.
- Ajustes recomendados: visión activada, "Trust Remote Code" desactivado, Lightning MTP activado con profundidad adaptativa máxima de 3. Parámetros de muestreo: temperatura 1.0, top-p 0.95, top-k 20.
- Latencia y throughput: mediana de primer token de 215 ms y 136,8 tokens/s en decodificación en solitario; 320 ms y 58,7 tokens/s con carga concurrente. Sustituir la cabeza de borrador por BF16 cuesta 3,45 GiB adicionales sin ganancia medible de velocidad (123,88 s frente a 123,25 s).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Agent-Venus-125BA6B oQ4h (este) | 125B | 6B | 262.144 | 4 bits (oQ4h) | qwen-community-1.0 | Apple Silicon / MLX |
| inclusionAI/Agent-Venus-125BA6B | 125B | 6B | no disponible | BF16 | no disponible en esta ficha | múltiple (modelo base) |
| Nano 95B (citado por el autor) | 95B | no disponible | no disponible | no disponible | no disponible | MLX (usado como carga concurrente) |

No se dispone de datos de rendimiento del modelo base BF16 frente a esta cuantización; el autor no ejecutó el BF16 completo en sus pruebas y no puede aportar la diferencia de calidad.

## Limitaciones y advertencias

- Cuantización agresiva de 4 bits: puede degradar precisión en tareas numéricas y de cálculo; el propio autor observó un error de cálculo fiscal (75 % en lugar de 7,5 %) con pensamiento desactivado.
- Riesgo de alucinación inherente a modelos de razonamiento de gran tamaño; no se han publicado evaluaciones de seguridad o de fidelidad factual.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- Licencia qwen-community-1.0: revisar sus condiciones para uso comercial antes de desplegar en producto.
- Dependencia de un loader específico: exige soporte de `qwen4_exp` y oQh Trellis V2 en MLX; no se ha validado en otras herramientas (llama.cpp, vLLM, Ollama, TGI).
- Repositorio reciente y de terceros: 0 descargas y 0 likes en el momento de la ficha; conviene verificar los SHA256 y reproducir las pruebas antes de producción.
- El contexto máximo configurado (262.144) no equivale al contexto probado (65.014 tokens de prompt); por encima de ese umbral la calidad no está validada.
- La tabla PLE ocupa 32 GB en disco en 4 bits, parte importante del código comprimido dependiente de n-gramas; su comportamiento en dominios nuevos no está evaluado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pastashrimps/Agent-Venus-125BA6B-oQ4h-Vision-MTP
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Revisión del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/tree/9a2d2b8b7ced6bb795341d32ec644393eb913ff1
- README del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/9a2d2b8b7ced6bb795341d32ec644393eb913ff1/README.md
- Paper: https://arxiv.org/abs/2612.39625
- Licencia: https://huggingface.co/pastashrimps/Agent-Venus-125BA6B-oQ4h-Vision-MTP/blob/main/LICENSE
- Checksums: https://huggingface.co/pastashrimps/Agent-Venus-125BA6B-oQ4h-Vision-MTP/blob/main/SHA256SUMS
- Detalles de evaluación: https://huggingface.co/pastashrimps/Agent-Venus-125BA6B-oQ4h-Vision-MTP/blob/main/EVALUATION.md
- Datos de pruebas: https://huggingface.co/pastashrimps/Agent-Venus-125BA6B-oQ4h-Vision-MTP/blob/main/details/trials.csv
- oMLX 0.8.9: https://github.com/jundot/omlx/releases/tag/v0.8.9
- Gráfico de referencia de Venus: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/9a2d2b8b7ced6bb795341d32ec644393eb913ff1/assets/agent-venus-overview.png
