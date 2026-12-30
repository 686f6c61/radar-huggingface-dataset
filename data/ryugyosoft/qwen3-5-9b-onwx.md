# ryugyosoft/Qwen3.5-9B-onwx

## Resumen

Qwen3.5-9B-onwx es una conversión del modelo multimodal Qwen/Qwen3.5-9B de Alibaba, empaquetada por ryugyosoft para ejecutarse íntegramente en la NPU XDNA2 de los procesadores AMD Ryzen AI (Strix Point y Strix Halo). No es un modelo nuevo: es una redistribución de los pesos del modelo base en formato int4 con programas NPU precompilados (xclbin e instrucciones) para la aplicación onwx, que expone un servidor compatible con la API de OpenAI en `http://127.0.0.1:8100/v1`.

El interés de esta ficha radica en que demuestra inferencia multimodal (texto e imagen) completamente en NPU, sin GPU, con un consumo de memoria de unos 7,2 GB más 15 MB por cada 1.000 tokens de contexto. El modelo base combina capas DeltaNet con atención clásica (arquitectura híbrida gated-deltanet), soporta hasta 262.144 tokens de contexto, modo de razonamiento y tool calling, y está optimizado con cuantización int4 por bloques de 128 elementos con escalas y mínimos en bf16, rotación Hadamard de pesos y GPTQ.

La relevancia actual es práctica: permite ejecutar un modelo de 9B con visión en portátiles y mini-PC con Ryzen AI 300 o Ryzen AI Max, con velocidades de generación de 14 a 37 tok/s según el tipo de contenido y precarga de 1.000 a 1.300 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas DeltaNet (gated-deltanet) y atención, más codificador visual ViT de 27 capas |
| Parametros totales | 9B (según el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (límite del modelo) |
| Tipos de cuantizacion | Int4 con escala y mínimo por bloque de 128 (bf16), GPTQ, rotación Hadamard; activaciones int8 en precarga y caché KV int8 |
| Idiomas soportados | Japonés (ja) e inglés (en) según los metadatos; el modelo base Qwen3.5 probablemente soporta más, pero no se detalla |
| Licencia | Apache-2.0 |
| Formato de pesos | Blobs propietarios de onwx (`blobs/L*.wgt`, `head.wgt`), `embed.bf16`, `vision.npz`, `dflash/` (int4), más `plans/` con xclbin y `xdna.json`/`engine.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida que mezcla capas DeltaNet (una forma de atención lineal con estado recurrente) con capas de atención clásica, e incluye un codificador visual ViT de 27 capas que proyecta parches de 2×2 a tokens del modelo de lenguaje con posiciones MRoPE. También incorpora capas MTP (multi-token prediction) para decodificación especulativa nativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión de ryugyosoft aplica cuantización int4 a las capas lineales con GPTQ (calibración para redistribuir el error de redondeo), precedida de una rotación Hadamard con signos aleatorios por bloques de 1.024 entradas para dispersar valores atípicos. Según la model card, esto reduce la divergencia KL respecto al bf16 original de 0,058 (redondeo simple) a 0,013 (GPTQ). La precarga de prompts usa bloques de 1.024 o 2.048 tokens con aritmética de bloque flotante (bfp16) en los 32 motores de IA de la NPU, y la generación token a token reparte el trabajo entre 16 motores para las matrices, 8 para DeltaNet y 4 para atención. La decodificación especulativa se implementa con un modelo borrador DFlash 2 de 6 capas (predice 7 tokens y el modelo principal verifica 8) y con las capas MTP del propio Qwen3.5, eligiendo el método más rápido por bloques según la confianza del borrador.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens.
- Comprensión de imágenes (entrada image-text-to-text) con redimensionado a 512×512 o 1024×1024 y lectura de vídeo a 2 fps y hasta 128 fotogramas.
- Razonamiento con modo de pensamiento (etiquetas think) y matemáticas.
- Generación de código y explicación de cálculos.
- Tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües limitadas según metadatos a japonés e inglés.
- Decodificación especulativa integrada (DFlash 2 y MTP) para acelerar la generación.
- Exposición mediante API compatible con OpenAI, incluyendo imágenes como data URL en `image_url`.

## Casos de uso

- Asistente local en portátiles Ryzen AI: ejecutar un chatbot multimodal sin GPU ni conexión a la nube, con 7,2 GB de memoria y generación de 14 a 37 tok/s, adecuado para equipos con 16 GB de RAM o más.
- Análisis de documentos e imágenes en el escritorio: el modelo acepta imágenes de hasta 1024×1024 y puede responder preguntas sobre capturas, diagramas o fotos en unos 1,5 segundos de codificación por imagen de 512×512.
- Automatización de atención al cliente en japonés e inglés: conversaciones multi-turno con contexto largo (hasta 262.144 tokens) gestionadas localmente, sin coste de API externa.
- Generación de código asistida en el IDE: con tool calling y una velocidad de unos 28 tok/s en código, puede integrarse en flujos de autocompletado o revisión local mediante la API OpenAI-compatible.
- Procesamiento de vídeo corto: lectura de hasta 128 fotogramas a 2 fps para resumir o etiquetar clips en aplicaciones de edición o vigilancia local.
- Agentes autónomos de escritorio: el soporte de multi-step reasoning y tool calling permite orquestar acciones locales (lectura de archivos, consultas a servicios) desde un proceso en la NPU.
- Evaluación de modelos en entornos sin GPU: investigadores que quieran probar Qwen3.5-9B en hardware AMD pueden usar esta conversión como referencia de rendimiento en NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye mediciones de rendimiento de inferencia en Ryzen AI Max+ 395 con Windows 11 y modo de energía performance:

| Metrica | Valor |
|---|---|
| Precarga de prompt (1.000 tokens) | ~0,9 s (~1.000-1.300 tok/s) |
| Precarga de prompt (4.000 tokens) | ~3 s |
| Precarga de prompt (32.000 tokens) | ~30 s |
| Generación con DFlash 2 + MTP (código) | ~28 tok/s |
| Generación con DFlash 2 + MTP (cálculo/matemáticas) | ~35-37 tok/s |
| Generación con DFlash 2 + MTP (conversación) | ~14-17 tok/s |
| Generación sin decodificación especulativa | ~12 tok/s (9,3-11,9 tok/s en contexto 1K-32K) |
| Codificación de imagen 512×512 | ~1,5 s |
| Memoria usada | ~7,2 GB + ~15 MB por 1.000 tokens de contexto |
| Descarga | 8,7 GB (incluye 1 GB del modelo borrador) |

Comparado con FastFlowLM 1.0.17 en el mismo equipo, la precarga de onwx es 1,3-1,6 veces más lenta, mientras que la generación es similar (diferencias dentro del 30 %).

## Requisitos de hardware

- NPU XDNA2 de AMD Ryzen AI: Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370) y Ryzen AI Max (Strix Halo).
- Windows 11 con controlador NPU de AMD 32.0.203 o superior; Ubuntu es experimental y requiere el controlador amdxdna y XRT.
- Memoria RAM: 16 GB o más; uso aproximado de 7,2 GB más 15 MB por cada 1.000 tokens de contexto (con `ONWX_DFLASH=0` se reduce unos 1,4 GB).
- No requiere GPU; toda la inferencia (matrices, DeltaNet, atención, LM head y ViT) se ejecuta en los 32 motores de IA de la NPU.
- Despliegue: aplicación onwx (instalación mediante `install.ps1` en Windows o script `curl | bash` en Ubuntu), con servidor OpenAI-compatible en el puerto 8100. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks; el modo de energía estándar reduce el reloj de la NPU y ralentiza la inferencia alrededor de un 20 %; las funciones de IA de Copilot+ en Windows pueden competir por la NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-onwx | 9B | 262.144 tokens | NPU XDNA2 (Ryzen AI) | Apache-2.0 | Hugging Face, 65 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | 262.144 tokens | GPU/CPU genéricos | Apache-2.0 | Hugging Face |
| FastFlowLM 1.0.17 (ejecutor) | Ejecuta modelos en NPU | Depende del modelo | NPU XDNA2 | No disponible en la información | GitHub |
| SpaceB-Lab/Qwen3.5-9B-DFlash2 | Modelo borrador de 6 capas | No disponible | NPU/GPU | Apache-2.0 | Hugging Face |

La comparación relevante es con el modelo base (mismos pesos, distinto formato y runtime) y con FastFlowLM como ejecutor alternativo en la misma NPU. No se dispone de datos de otros modelos de 9B con visión para comparar rendimiento.

## Limitaciones y advertencias

- Idiomas: los metadatos solo declaran japonés e inglés; el rendimiento en castellano u otros idiomas no está verificado.
- La cuantización int4 introduce pérdida de precisión (KL 0,013 frente al bf16 original según el autor); puede afectar a tareas sensibles a la precisión numérica.
- La decodificación especulativa con DFlash 2 no produce salidas idénticas bit a bit al modo token a token (KL hasta 0,0003), incluso con temperatura 0; en empates de probabilidad puede elegir palabras distintas.
- El contexto efectivo se degrada con la longitud: por encima de 16K tokens solo se usa MTP y por encima de 24K se desactiva la especulación.
- Dependencia fuerte de la NPU y del controlador de AMD; no hay soporte documentado para GPU, CPU ni macOS. Ubuntu es experimental.
- El formato de pesos es propietario de onwx (blobs y xclbin); no es portable a otros runtimes sin reconversión.
- El rendimiento medido corresponde a Ryzen AI Max+ 395 en modo performance; en Ryzen AI 300 o en modo estándar será menor.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo borrador DFlash 2 y el runtime onwx deben verificarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/Qwen3.5-9B-onwx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
- Modelo borrador DFlash 2: https://huggingface.co/SpaceB-Lab/Qwen3.5-9B-DFlash2
- FastFlowLM (comparativa): https://github.com/FastFlowLM/FastFlowLM
- Instalador de onwx: https://huggingface.co/ryugyosoft/onwx/resolve/main/install.ps1
