# netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-3bit es una compilación cuantizada a 3 bits, empaquetada para Apple Silicon mediante la librería MLX, del modelo vision-language Qwen4-35B-A3B desarrollado por el equipo Qwen (Alibaba Group). Lo publica NetProjects en Hugging Face y resuelve el problema de ejecutar un MoE multimodal de gran tamaño en equipos con memoria unificada limitada, mediante una cuantización selectiva por capas que concentra los bits en las rutas sensibles y reduce los expertos enrutados a 3 bits.

El modelo base combina 35.000 millones de parámetros totales con 3.000 millones activos por token, además de una tabla de embeddings de n-gramas de 20.000 millones de parámetros y una cabeza MTP nativa. Esta build mantiene text, entrada de imagen, tool calling y la cabeza MTP, en 7 shards que suman 30,9 GB de pesos.

Su relevancia radica en la relación fidelidad-memoria: frente a los pesos BF16 originales alcanza un 91,1 % de coincidencia top-1 en respuestas de chat y un 85,5 % en texto y código, con un pico de memoria MLX medido de 16,7 GB al 100 % de expertos residentes y de 6,8 GB al 25 %, lo que permite desplegarlo en Macs de 16 GB con descarga de expertos a memoria masiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE vision-language con atención lineal en parte de las proyecciones, mezcladores hyper-connection, tabla de embeddings de n-gramas y cabeza MTP nativa; formato de pesos MLX |
| Parametros totales | 35B (35.000 millones), según el modelo base; más tabla de n-gramas de 20B de parámetros |
| Parametros activos | 3B (3.000 millones) por token; 8 de 256 expertos enrutados activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit 3-bit: expertos enrutados a 3 bits (grupo 64), rutas siempre activas a 5-8 bits, cabeza de salida a 6 bits, tabla de n-gramas en affine 4-bit (grupo 32); cuantización híbrida por sensibilidad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en 7 shards, librería MLX; total 30,9 GB |
| Tamano del repositorio | 30,9 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B (revisión upstream 849378c8db0d4537b7c6731738147378729d8920) |
| Libreria | mlx |
| Descargas / likes | 785 descargas, 0 likes (a 1 de enero de 2027) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 35B parámetros totales y 3B activos por token. Según la model card, cada token enruta 8 de 256 expertos, lo que concentra la mayor parte de los parámetros en los expertos enrutados. Además de los bloques de atención estándar, el modelo incluye proyecciones de atención lineal, mezcladores hyper-connection, una tabla de embeddings de n-gramas de 20B de parámetros y una cabeza MTP (multi-token prediction) nativa. La build añadida por NetProjects incorpora texto, entrada de imagen, tool calling y la cabeza MTP; la model card indica que la cabeza MTP se actualizó el 8 de diciembre de 2026 con los nuevos pesos publicados por Qwen el 7 de diciembre de 2026 (commit e45bb952), sin cambiar los pesos principales.

La cuantización se realiza con LayerFit 3-bit, que asigna bits según la sensibilidad medida por capa: las rutas siempre activas (expertos compartidos, proyecciones de atención lineal y tabla de embeddings) se mantienen a 8 bits; atención y mezcladores hyper-connection, a 5-8 bits según sensibilidad; la cabeza de salida, a 6 bits; los expertos enrutados, a 3 bits con grupo 64; y la tabla de n-gramas de 12,8 GB, en affine 4-bit con grupo 32, mapeable en memoria. El redondeo usa matrices de importancia obtenidas con 1.024 muestras de calibración de 512 tokens sobre los pesos BF16 originales, capa a capa. La herramienta empleada es oMLX 0.8.5 (oq, modo enhanced, calibración en streaming). La model card no detalla datos de preentrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno, con pipeline image-text-to-text.
- Comprensión de imagen: la model card documenta una prueba de pregunta sobre imagen («Which shape is blue?») y el soporte de `--image` en MLX-VLM.
- Generación y manejo de código y texto técnico.
- Tool calling / function calling estructurado: la build pasó una prueba de llamada a herramienta estructurada y del uso del resultado de la herramienta.
- Decodificación especulativa mediante la cabeza MTP incluida y actualizada a los pesos de diciembre de 2026.
- Razonamiento multi-paso orientado a agentes, por el formato conversacional y el soporte de herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución en Apple Silicon con MLX, con opciones de offload de la tabla de n-gramas a SSD y de expertos MoE a memoria masiva.

## Casos de uso

- Asistente conversacional local en Mac: se ejecuta con MLX-VLM u oMLX y mantiene conversaciones multi-turno con contexto creciente en memoria KV; adecuado para usuarios que requieren privacidad sin GPU dedicada.
- Preguntas y respuestas sobre imágenes en flujo local: la build incluye entrada de imagen y el runner `run_qwen4.py` admite `--image`, por lo que sirve para clasificación visual, descripción y QA sobre capturas o documentos escaneados.
- Automatización con herramientas en agentes: el soporte de tool calling verificado permite encadenar llamadas a funciones desde un orquestador local, con la cabeza MTP como apoyo a la decodificación.
- Evaluación comparativa de cuantizaciones: al disponer de builds de 2,5, 3, 4, 5, 6 y 8 bits del mismo modelo base, permite medir la degradación de fidelidad frente al coste de memoria antes de decidir una configuración de producción.
- Desarrollo con modelos GGUF equivalentes: la familia de builds de NetProjects incluye GGUF con proyector de imagen para llama.cpp, lo que permite trasladar los mismos flujos a entornos con CPU o GPU no Apple.
- Prototipado de visión-lenguaje en investigación: la coincidencia top-1 del 91,1 % en chat frente a BF16 permite validar pipelines de VLMs en portátiles antes de escalar a servidores.
- Despliegue en Macs de 16 GB: con `moe_expert_offload_resident_fraction: 0.25` y la tabla de n-gramas en SSD, la propia model card lo dimensiona para 16 GB de memoria unificada (probado con un límite de 10 GB en un M5 Max).

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos son de fidelidad frente a los pesos BF16 originales, medidos el 4 de diciembre de 2026 con los mismos token ids:

| Conjunto de prueba | Posiciones | Coincidencia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 85,5 % | 0,104 |
| Respuestas de chat (12 prompts) | 451 | 91,1 % | 0,153 |

Rendimiento medido en un M5 Max con límite de memoria MLX de 10 GB, prompts cortos, a 4 de diciembre de 2026 (la caché KV crece con el contexto):

| Expertos en memoria | Pico de memoria MLX | Top-1 en chat vs BF16 | Decodificación indicativa |
|---|---|---|---|
| 100 % | 16,7 GB | 91,1 % | ~100 tok/s |
| 25 % | 6,8 GB | 90,5 % | ~29 tok/s |
| 15 % | 5,5 GB | 90,9 % | ~24 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada: 30,9 GB de pesos en disco; pico de memoria MLX medido de 16,7 GB con todos los expertos residentes, 6,8 GB con el 25 % y 5,5 GB con el 15 % (con la tabla de n-gramas de 12,8 GB en SSD).
- Hardware objetivo: Apple Silicon; las pruebas se hicieron en un M5 Max. No hay medidas en GPU NVIDIA.
- Macs de 16 GB: la model card indica que, al 25 % de expertos residentes, la build está dimensionada para equipos de 16 GB, aunque solo se verificó con un límite de 10 GB MLX en un M5 Max.
- Opciones de despliegue: MLX-VLM (0.8.6 o superior), oMLX 0.8.5 (runtime Qwen4 vía Homebrew) y el runner offline incluido `run_qwen4.py` (decodificación greedy, una petición a la vez). Para entornos no Apple, la familia ofrece GGUF con proyector de imagen para llama.cpp.
- Latencia y throughput: ~100 tok/s con todos los expertos residentes, ~29 tok/s al 25 % y ~24 tok/s al 15 %, en M5 Max con prompts cortos.
- Dependencias de procesador: tokenizer y chat processor upstream cargados localmente; el flujo offline requiere `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / entorno | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-3bit (esta build) | 35B totales, 3B activos | no disponible | Apache 2.0 | MLX safetensors, 30,9 GB | Fidelidad 91,1 % chat / 85,5 % texto-código; ~100 tok/s en M5 Max |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | 35B totales, 3B activos | no disponible | Apache 2.0 | MLX | Misma cuantización selectiva a 4 bits; más memoria, mayor fidelidad (no detallada) |
| Qwen4-35B-A3B-LayerFit-MLX-6bit | 35B totales, 3B activos | no disponible | Apache 2.0 | MLX | Misma cuantización selectiva a 6 bits; requiere más memoria (no detallada) |
| Qwen4-35B-A3B-GGUF | 35B totales, 3B activos | no disponible | Apache 2.0 | GGUF, 9 tamaños IQ2_M a Q8_0, con proyector de imagen | Alternativa para llama.cpp en entornos no Apple |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35B totales, 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Referencia de fidelidad; pesos no cuantizados |

Las builds de 2,5 y 8 bits figuran también en la lista de otras builds de NetProjects, lo que completa un abanico de seis niveles de cuantización sobre el mismo modelo base. No hay datos de terceros para comparar en rendimiento absoluto.

## Limitaciones y advertencias

- Fidelidad inferior a BF16: solo un 85,5 % de coincidencia top-1 en texto y código, con KL media de 0,104; el uso en tareas de razón estricto o código de producción debe validarse.
- Alucinación: se desconocen tasas; la cuantización agresiva de los expertos enrutados puede incrementar el riesgo.
- Memoria: la decodificación con todos los expertos residentes supera los 16 GB; el offload a SSD reduce la velocidad a ~24-29 tok/s y no se ha probado en un Mac de 16 GB físico, solo con un límite de 10 GB en un M5 Max.
- El runner offline incluido es greedy y de una petición a la vez; no es un servidor de producción.
- Licencia Apache 2.0: uso comercial permitido con atribución; el repositorio contiene pesos cuantizados derivados y el código de tokenizer/processor sin modificar del upstream.
- Idiomas soportados y longitud de contexto: no disponibles en la información proporcionada; no debe asumirse cobertura multilingüe sin verificación.
- El empaquetador (NetProjects) no está afiliado ni respaldado por Alibaba Group; la actualización de la cabeza MTP del 8 de diciembre de 2026 cambia el comportamiento de decodificación especulativa respecto a builds anteriores.
- La model card no documenta sesgos conocidos del modelo base ni datos de su entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Build de 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build de 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil de NetProjects en Hugging Face: https://huggingface.co/netprojects
- Sitio de NetProjects: https://netprojects.com
- Imagen de portada: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit/resolve/main/qwen4-layerfit-overview.png
