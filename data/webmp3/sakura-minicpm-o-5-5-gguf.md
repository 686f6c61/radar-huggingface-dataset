# webmp3/Sakura-MiniCPM-o-5.5-GGUF

## Resumen

Sakura-MiniCPM-o-5.5-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal MiniCPM-o 5.5, desarrollado originalmente por OpenBMB y convertido de forma independiente por el usuario webmp3. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos (34.659.988.096 parametros segun metadatos del Hub), disenado para tareas de image-text-to-text, uso de herramientas y conversacion.

El modelo resuelve la necesidad de ejecutar un modelo multimodal de gran tamano en hardware de consumo o estaciones de trabajo con llama.cpp, ofreciendo cinco niveles de cuantizacion (Q3_K_M a Q8_0) mas un archivo mmproj de vision en F16. Su relevancia actual radica en que permite desplegar un modelo multimodal competitivo en tarjetas de 24 GB con Q3_K_M o Q4_K_M, con soporte de tool calling y modo de razonamiento opcional.

La ficha se centra en la cuantizacion GGUF distribuida en este repositorio, que incluye texto e imagen pero no voz; las capacidades de audio y video en directo requieren los archivos oficiales de OpenBMB y el programa llama.cpp-omni.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (etiqueta qwen3_5_moe en el repo; transformer de mezcla de expertos) |
| Parametros totales | 34.659.988.096 (35B) |
| Parametros activos | ~3B (denominacion 35B-A3B) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de ejecucion; la ficha no especifica maximo oficial |
| Tipos de cuantizacion | Q3_K_M (16,8 GB), Q4_K_M (21,2 GB), Q5_K_M (24,7 GB), Q6_K (28,5 GB), Q8_0 (36,9 GB); imagen en F16 (1,1 GB) |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo base) |

## Arquitectura y entrenamiento

El modelo MiniCPM-o 5.5 es un modelo de mezcla de expertos multimodal con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional en inferencia a cambio de mantener la capacidad representativa de un modelo de 35B. El repositorio etiqueta la arquitectura con qwen3_5_moe, indicando una estructura tipo transformer MoE compatible con llama.cpp.

Los archivos GGUF se convierten a BF16 con el conversor de llama.cpp b13805 y se cuantizan con `llama-quantize`. La matriz de importancia (imatrix) se calcula sobre el propio modelo (a partir del archivo Q8_0) con 216 bloques de 512 tokens de texto mixto, usando como texto de calibracion el dataset froggeric/imatrix. El soporte de MiniCPM-o 5.5 en llama.cpp fue aportado por geo-ghost en el PR 35686. No se dispone de datos del entrenamiento original (tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen).
- Comprension de imagenes: OCR, descripcion de fotografias y preguntas de forma en imagenes.
- Uso de herramientas y function calling (segun los tags del repo y que el modelo puntua en BFCL V4 y τ²-Bench).
- Razonamiento multi-paso y modo de pensamiento opcional (desactivado por defecto; se activa con `--chat-template-kwargs '{"enable_thinking": true}'`, es decir, etiquetas think).
- Capacidades multilingues limitadas a ingles y chino.
- Capacidad conversacional multi-turno.
- No incluye entrada de audio ni salida de voz en este repositorio (solo texto e imagen); la voz y el video en directo requieren los archivos oficiales de OpenBMB con llama.cpp-omni.

## Casos de uso

- Atencion al cliente automatizada basada en imagen: el modelo puede procesar capturas o fotos enviadas por el usuario y responder con contexto de hasta 32.768 tokens, adecuado para historiales largos de conversacion.
- Extraccion de datos de documentos escaneados: OCR y razonamiento sobre imagenes permiten extraer campos de facturas o formularios en un pipeline local con la cuantizacion Q4_K_M en una GPU de 24 GB.
- Agentes de automatizacion con tool calling: el soporte de function calling y los resultados en BFCL V4 y τ²-Bench permiten integrarlo como agente encargado de elegir y ejecutar herramientas en flujos multi-paso.
- Analisis visual en entornos sin conexion: al caber en una RTX 3090 o 4090, facilita el procesamiento de imagenes en localidades sin acceso a modelos en la nube.
- Asistente de codigo y simulacion ofimatica multimodal: genera fragmentos de codigo y, en paralelo, analiza capturas de interfaces o diagramas para asistir en tareas de documentacion tecnica.
- Prototipado de agentes de escritorio: al combinarse con llama.cpp y llama-server, puede usarse como backend de un asistente que observa capturas de pantalla y ejecuta acciones mediante herramientas.
- Razonamiento con modo think para auditoria de decisiones: el usuario activa el modo de pensamiento para obtener cadenas de razonamiento en tareas de verificacion antes de comprometer una accion.

## Benchmarks y rendimiento

Resultados del modelo original (publicados por OpenBMB, sin modo de pensamiento; no medidos sobre estos archivos GGUF):

| Benchmark | MiniCPM-o 5.5 | MiniCPM-V 4.7 35B-A3B | Qwen3.5-Omni-Flash | Gemini 3.5 Flash-Lite |
|---|---:|---:|---:|---:|
| MMMU | 80,3 | 80,2 | 76,9 | 78,8 |
| OCRBench v2 | 66,7 | 68,5 | 60,9 | 53,0 |
| Media de 22 pruebas de imagen y video | 70,7 | 70,5 | 66,1 | 66,4 |
| MMLU-Pro | 82,8 | 83,3 | 79,9 | 83,8 |
| GPQA Diamond | 76,1 | 75,3 | 76,4 | 75,7 |
| AIME 2026 | 75,0 | 78,1 | 59,0 | 59,2 |
| LiveCodeBench v6 | 57,0 | 58,3 | 56,6 | 56,8 |
| BFCL V4 (tool calls) | 63,8 | 60,1 | 55,3 | 55,9 |
| τ²-Bench (agent) | 78,2 | 84,7 | 78,0 | 46,4 |
| MMLU-ProX (muchos idiomas) | 53,6 | 65,5 | 49,1 | 75,3 |
| Media de 21 pruebas de lenguaje | 79,1 | 79,5 | 74,6 | 75,6 |

Calidad de las cuantizaciones frente a BF16 (medida por el autor del repo, KL diverge en 16 bloques de 512 tokens de WikiText-2; "misma primera eleccion" indica coincidencia con el token siguiente predicho por BF16):

| Archivo | Diferencia a BF16 (KLD) | Misma primera eleccion | Preguntas de prueba |
|---|---:|---:|---:|
| Q3_K_M | 0,0941 | 86,9 % | 8 de 8 |
| Q4_K_M | 0,0330 | 92,0 % | 8 de 8 |
| Q5_K_M | 0,0164 | 94,7 % | 8 de 8 |
| Q6_K | 0,0132 | 95,2 % | 8 de 8 |
| Q8_0 | 0,0061 | 96,8 % | 8 de 8 |

## Requisitos de hardware

- VRAM de pesos por cuantizacion (calculado con todas las capas en GPU, `-ngl 99`): Q3_K_M 15,4 GiB; Q4_K_M 19,5 GiB; Q5_K_M 22,7 GiB; Q6_K 26,2 GiB; Q8_0 33,9 GiB.
- Tarjeta minima recomendada por el autor: 24 GB para Q3_K_M y Q4_K_M (RTX 3090, RTX 4090, RX 7900 XTX); 32 GB para Q5_K_M y Q6_K (RTX 5090); 48 GB para Q8_0 (2 × RTX 3090 o 4090).
- Espacio libre para contexto tras cargar pesos: 8,6 GiB en Q3_K_M, 4,5 GiB en Q4_K_M, 9,3 GiB en Q5_K_M, 5,8 GiB en Q6_K y 14,1 GiB en Q8_0; la tabla de tokens permanece en RAM del sistema. La entrada de imagen requiere unos 1,0 GiB adicionales.
- En tarjetas mas pequenas puede usarse `--n-cpu-moe N` para mantener los expertos de N capas en RAM del sistema, a costa de menor velocidad.
- Requisito de software: llama.cpp b13762 o superior para leer imagenes con este modelo.
- Opciones de despliegue: llama-server con `-hf webmp3/Sakura-MiniCPM-o-5.5-GGUF:Q4_K_M --jinja -ngl 99 -c 32768 --temp 0.6 --top-p 0.95 --top-k 20`, o con archivos locales pasando `-m` y `--mmproj mmproj-Sakura-MiniCPM-o-5.5-35B-A3B-F16.gguf`.
- Latencia y throughput: no disponible (el autor indica que no se han medido velocidad ni GPUs concretas).

## Comparativa con modelos similares

Comparacion con el modelo base (no cuantizado) y con los alternativas de referencia citadas en los benchmarks del modelo original:

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Sakura-MiniCPM-o-5.5-GGUF (este repo) | 35B totales, ~3B activos | 32.768 en ejemplo | Apache 2.0 | GGUF, llama.cpp b13762+ |
| MiniCPM-o 5.5 (original OpenBMB) | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors y GGUF oficiales |
| MiniCPM-V 4.7 35B-A3B | 35B totales, ~3B activos | no disponible | no disponible | no disponible |
| Qwen3.5-Omni-Flash | no disponible | no disponible | no disponible | no disponible |
| Gemini 3.5 Flash-Lite | no disponible | no disponible | propietaria | API en la nube |

En los resultados del modelo original, MiniCPM-o 5.5 supera a MiniCPM-V 4.7 35B-A3B en OCRBench v2 (66,7 frente a 68,5, inferior en este caso), τ²-Bench (78,2 frente a 84,7, inferior) y MMLU-ProX (53,6 frente a 65,5, inferior), mientras que iguala o supera en MMMU, BFCL V4 y el promedio de pruebas de lenguaje. No se dispone de mas datos comparativos de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no soporta entrada de audio ni salida de voz: el llama.cpp estandar no implementa esas partes del modelo; para voz y video en directo hay que usar los GGUF oficiales de OpenBMB con llama.cpp-omni.
- Las cuantizaciones pierden calidad frente a BF16; Q3_K_M muestra una divergencia KL de 0,0941 y una coincidencia de primer token del 86,9 %. El propio autor advierte que mide capacidad de funcionamiento, no una clasificacion de calidad.
- Los benchmarks de la tabla corresponden al modelo original sin cuantizar y no se han medido sobre estos archivos; las cuantizaciones pueden puntuar por debajo.
- No se ha medido velocidad, rendimiento en GPU, contextos largos ni video por parte del autor del repo.
- Cobertura idiomatica limitada a ingles y chino; el resultado en MMLU-ProX (53,6) sugiere menor rendimiento multilingue que alternativas.
- Riesgo de alucinacion inherente a modelos generativos, agravado en tareas de OCR y tool calling si el archivo esta muy cuantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una cuantizacion comunitaria no oficial de OpenBMB; conviene verificar el cumplimiento de la licencia y de los terminos del modelo base.
- Para imagen, el repositorio oficial de OpenBMB no carga el vision file en llama.cpp b13805 segun el autor; se recomienda usar el mmproj de este repositorio.
- En caso de usar cuantizaciones muy agresivas con `--n-cpu-moe`, el rendimiento cae de forma significativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-MiniCPM-o-5.5-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- GGUF oficiales de OpenBMB: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de soporte MiniCPM-o 5.5 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35686
- Dataset de calibracion imatrix: https://huggingface.co/datasets/froggeric/imatrix
