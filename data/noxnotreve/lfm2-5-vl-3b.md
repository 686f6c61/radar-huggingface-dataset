# NoxNotreve/LFM2.5-VL-3B

## Resumen

LFM2.5-VL-3B es un modelo de vision-lenguaje (VLM) desarrollado originalmente por Liquid AI y distribuido en este repositorio por NoxNotreve en formato LiteRT-LM (`.litertlm`), el runtime on-device de Google (antes TensorFlow Lite). El modelo combina un backbone de texto híbrido de Liquid AI —22 bloques de convolución corta con compuertas (gated short-convolution) y 8 capas de atención con grouped-query— con una torre de visión SigLIP2 de 27 capas y dimensión oculta 1152, junto con un proyector de pixel-unshuffle. El resultado es un VLM de 3B parámetros optimizado para inferencia en dispositivos edge (moviles, portátiles) con un vocabulario de 128k tokens.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una conversión cuantizada del modelo base de Liquid AI al formato `.litertlm` para su ejecución con el runtime LiteRT-LM. El repositorio incluye tres variantes de cuantización (int8, int4 y una versión int4 "fixB" con los grafos de visión re-exportados) y documenta mediciones reales de rendimiento en un Galaxy S26. Es un caso práctico de despliegue de un VLM en hardware consumer y movil, con advertencias técnicas concretas sobre problemas conocidos en el runtime.

La información disponible sobre el modelo base es limitada: la model card se centra casi por completo en la conversión, el empaquetado y los problemas del runtime, y no detalla el dataset de entrenamiento, los benchmarks del modelo original ni los idiomas soportados. Esta ficha refleja esa asimetría y marca como "no disponible" todo aquello que no consta en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone de texto con 22 bloques de convolución corta con compuertas + 8 capas de atención con grouped-query; torre de visión SigLIP2 (27 capas, hidden 1152) + proyector pixel-unshuffle |
| Parametros totales | 3B (según denominación del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica; int4 blockwise-32 (lineales OCTAV), int8 en embedding y lm_head; versión int4 con grafos de visión re-exportados (fixB) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamaños: int8 3.55 GB, int4 2.35 GB |
| Vision | Imagen procesada a 512×512 en 256 soft tokens; una imagen por prompt |
| Vocabulario | 128k tokens |

## Arquitectura y entrenamiento

El backbone de texto es una arquitectura híbrida característica de la familia LFM de Liquid AI: 22 bloques de convolución corta con compuertas combinados con 8 capas de atención con grouped-query, lo que reduce el coste computacional frente a un transformer denso puro manteniendo capacidad de modelado secuencial. La torre de visión es un SigLIP2 de 27 capas con dimensión oculta 1152, conectada al backbone mediante un proyector que aplica un pixel-unshuffle 2×2. En el runtime LiteRT-LM, una imagen de entrada se procesa a 512×512 y se convierte en 256 soft tokens, con una sola imagen por prompt (el runtime redimensiona automáticamente).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La model card del repositorio se centra en la conversión al formato LiteRT-LM y en el empaquetado del encoder de visión, el adaptador y los metadatos de placeholder de imagen. La innovación técnica destacable de este repositorio no está en el modelo en sí, sino en el proceso de conversión: los grafos de visión se re-exportaron en la variante `fixB` para mover el pixel-unshuffle 2×2 del adaptador al encoder, corrigiendo una suposición de factor de reducción del runtime (issue LiteRT-LM#3246). Los pesos de texto, tokenizer y metadatos permanecen sin cambios en esa variante.

## Capacidades

- Generación de texto e imagen-a-texto (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y OCR de sujetos dominantes grandes.
- Comprensión visual básica: preguntas sobre color, subtítulos y reconocimiento de texto en imágenes.
- Capacidades posicionales limitadas: localizar, contar o enumerar elementos puede fallar en archivos con los grafos de visión estándar (solo la cuarta parte superior de la imagen llega al modelo en LiteRT-LM 0.16.0 y 0.17.0).
- Ejecución on-device: inferencia local en moviles y portátiles sin conexión a la nube.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: modo thinking, audio u otras: no disponible en la información proporcionada.

## Casos de uso

- Descripción de imágenes en aplicaciones moviles: el modelo puede generar subtítulos y descripciones de fotografías directamente en el dispositivo, sin enviar datos a un servidor, gracias a su formato LiteRT-LM y a su tamaño de 2.35 GB en int4.
- OCR de sujetos dominantes: lectura de texto grande y centrado en imágenes (por ejemplo, carteles o capturas) funciona de forma fiable según la model card, lo que lo hace útil para accesibilidad en el movil.
- Asistentes de accesibilidad visual: preguntas sobre color, contenido o presencia de objetos en una imagen capturada por la cámara, con latencia de TTFT de 0.33–0.36 s en GPU de Galaxy S26.
- Procesamiento de capturas de pantalla en apps de productividad: la variante `fixB` recupera la visibilidad completa de la imagen y permite responder sobre elementos distribuidos en la pantalla, aunque con limitaciones posicionales en los archivos estándar.
- Prototipado de VLM en edge: desarrolladores que quieran evaluar un VLM de 3B en hardware consumer (Mac M4 Max, Galaxy S26) con el runtime LiteRT-LM y el backend GPU/WebGPU.
- Aplicaciones de privacidad por diseño: clasificación y descripción de imágenes médicas o personales en local, evitando el envío de datos sensibles a APIs externas.
- Investigación en conversión de modelos: el repositorio sirve como referencia práctica para convertir un VLM de PyTorch a LiteRT-LM con `litert_torch.convert`, incluyendo la re-exportación de grafos de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye mediciones de rendimiento en dispositivo:

| Entorno | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT (s) |
|---|---|---|---|---|
| Galaxy S26, LiteRT-LM 0.16.0 | GPU | 20.15–20.23 | 670–744 | 0.33–0.36 |
| Galaxy S26, LiteRT-LM 0.16.0 | CPU | 18.77–19.87 | 228–277 | 0.79–0.95 |

Medición con prompt solo de texto sobre `LFM2.5-VL-3B_int8.litertlm`. Además, la conversión de PyTorch a LiteRT con `litert_torch.convert` coincidió con el original hasta 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05).

## Requisitos de hardware

- VRAM/RAM estimada: int8 3.55 GB, int4 2.35 GB de tamaño de archivo; el consumo en ejecución es algo superior por los buffers del runtime.
- GPU recomendadas: no se especifican GPU de servidor; el modelo está orientado a edge. Se ha probado en GPU de Galaxy S26 y en Mac M4 Max con backend GPU (WebGPU).
- Cabe en hardware consumer: sí, en moviles de gama alta (Galaxy S26) y en Mac con Apple Silicon (M4 Max); el tamaño int4 de 2.35 GB permite su despliegue en dispositivos con 4–8 GB de memoria.
- Opciones de despliegue: LiteRT-LM (runtime oficial, `litert-lm run`), con backend GPU o CPU; conversión desde PyTorch mediante `litert_torch.convert`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: decode 18.77–20.23 tok/s y TTFT 0.33–0.95 s en Galaxy S26 (ver tabla de benchmarks).
- Requisito de Python: litert-lm 0.20.0 desde PyPI requiere Python 3.10 o superior.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni comparaciones con otros VLM de 3B (por ejemplo, Qwen2.5-VL-3B, PaliGemma o SmolVLM), por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Problema posicional conocido: en archivos con los grafos de visión estándar y LiteRT-LM 0.16.0/0.17.0, solo la cuarta parte superior de la imagen llega al modelo; las respuestas posicionales (localizar, contar, enumerar) pueden ser incorrectas sin error visible. Afecta a todos los archivos LFM2.5-VL con grafos estándar, no solo a este.
- Corrección parcial: la variante `LFM2.5-VL-3B_int4_fixB.litertlm` re-exporta los grafos de visión para que el pixel-unshuffle ocurra dentro del encoder; en pruebas devolvió las 16 bandas de una regla de calibración y 10/10 en una captura de pantalla, frente a 2/10 del archivo estándar.
- Incompatibilidad de versiones: los archivos `_v0200` requieren LiteRT-LM 0.20.0 en GPU; con 0.19.2 imprimen texto corrupto sin error y con código de salida 0. No se han probado en teléfono.
- Descargas incompletas: el CLI de litert-lm puede conservar una descarga incompleta en `~/.litert-lm/cache/huggingface/` y reutilizarla sin verificar el tamaño, provocando bus errors (código 138 en Mac) o errores "too large for file size".
- Una sola imagen por prompt: el runtime solo admite una imagen por petición y la redimensiona a 512×512.
- Idiomas: no disponible; no se documenta el soporte multilingüe.
- Licencia: lfm-open-license-v1.0 (etiquetada como "other"); es necesario revisar el archivo LICENSE del repositorio antes de un uso comercial, ya que las condiciones no se detallan en la model card.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación; como VLM de 3B, es esperable una fiabilidad limitada en razonamiento complejo, pero no hay datos que lo cuantifiquen.
- Madurez del repositorio: 6 descargas y 0 likes en el momento de la ficha; es una conversión de terceros, no oficial de Liquid AI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NoxNotreve/LFM2.5-VL-3B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Repositorio espejo de los archivos LiteRT: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue del problema posicional de visión: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Ficha de medición en edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-vl-3b-int8/CARD.md
- Benchmark de conversión LiteRT en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Script de re-exportación de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py
- Script de reempaquetado de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
