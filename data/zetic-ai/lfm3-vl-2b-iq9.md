# ZETIC-ai/LFM3-VL-2B-IQ9

## Resumen

LFM3-VL-2B-IQ9 es un paquete de despliegue del modelo vision-lenguaje LFM3-VL-2B de Liquid AI, empaquetado por ZETIC-ai para ejecutarse en la NPU Hexagon del SoC Qualcomm Dragonwing IQ9 (QCS9075). No se trata de un modelo nuevo, sino de una conversión del checkpoint original de Liquid AI a un formato propietario `.ztc` que contiene pesos cuantizados, tokenizer, configuraciones y sumas de verificación en un único archivo que el runtime ixian Hexagon SDK lee in situ.

El modelo subyacente es un VLM de 2.000 millones de parámetros que responde preguntas sobre imágenes y vídeos cortos. La conversión aplica cuantización por bloques de 4 bits a los pesos de generación, 8 bits a la ruta de prefill (prompt) y mantiene el codificador visual en fp16. El resultado es un paquete de 3,10 GB (ambas NSP) o 2,37 GB (una NSP) que cabe íntegramente en el almacenamiento del dispositivo edge.

La relevancia de esta ficha es acotada: el artefacto solo es utilizable en hardware Dragonwing IQ9 con el SDK ixian 0.4.0 o superior, distribuido por separado en GitHub. Frente a la configuración más rápida probada con llama.cpp en las mismas NPUs Hexagon, ZETIC reporta 200 ms hasta el primer token en imagen (3,6× más rápido) y 59 tok/s de generación (1,5× más rápido).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (LFM3-VL-2B de Liquid AI); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 2.000 millones (2B, según nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 2.048 posiciones por defecto; ampliable a 131.072 con `LFM3-VL-2B.ztc` (ambas NSP) y a 4.096 con `LFM3-VL-2B-1nsp.ztc` (una NSP) |
| Tipos de cuantización | 4 bits por bloques (pesos de generación), 8 bits (ruta de prefill), fp16 (codificador visual) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (Liquid AI) |
| Formato de pesos | `.ztc` (paquete propietario ZETIC con pesos, tokenizer, configs y checksums); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es LFM3-VL-2B de Liquid AI, un vision-lenguaje de 2B parámetros que procesa texto, imágenes y fotogramas de vídeo decodificados, y produce texto. La información disponible no detalla la arquitectura interna del modelo original (tipo de transformer, mecanismos de atención, composición del dataset ni si hubo RLHF/DPO), por lo que esos datos se marcan como no disponibles.

La innovación relevante de este artefacto es el empaquetado y la optimización para NPU: la conversión de ZETIC genera pesos de 4 bits por bloques para la generación y de 8 bits para el prefill, mantiene el codificador visual en fp16 y compila el conjunto para las NPUs Hexagon del QCS9075. El SDK procesa las imágenes como el procesador de Hugging Face del modelo original: conserva la relación de aspecto y la resolución nativa, redimensionando a múltiplos de 32 píxeles. Para vídeo, muestrea a 2 fps con fotogramas del mismo tamaño.

## Capacidades

- Respuesta a preguntas sobre imágenes de cualquier tamaño (PNG, JPEG, BMP, GIF, PPM, o píxeles RGB/RGBA de 8 bits en memoria).
- Comprensión de vídeo corto a partir de fotogramas decodificados, con muestreo a 2 fps.
- Conversación multi-turno mediante el CLI (`-i`) y la API `LLM` (`zetic_llm.h`).
- Generación de texto condicionada por imagen (pipeline image-text-to-text).
- Control de contexto configurable en tiempo de carga (`LLMOptions::max_context`, CLI `--ctx`).
- Límite de píxeles de imagen ajustable (`GenerationConfig::max_image_pixels`).
- No se documentan en la información disponible capacidades de tool calling, agentes, matemáticas o razonamiento multi-paso.

## Casos de uso

- Inspección visual en dispositivos edge: un dispositivo con Dragonwing IQ9 puede responder preguntas sobre una foto capturada localmente sin enviar la imagen a la nube, usando el paquete de 2,37 GB en una sola NSP. Adecuado por la latencia de 200 ms hasta el primer token.
- Conteo y descripción de objetos en imágenes de alta resolución: con `--ctx 4096`, una foto de 1920×1080 (unos 2.000 tokens de imagen) se procesa a resolución nativa y el modelo responde, por ejemplo, "There are two cats in the image.".
- Asistencia visual en robótica o drones embarcados: el procesamiento local en la NPU Hexagon evita la dependencia de conectividad y reduce el consumo frente a ejecutar el modelo en CPU/GPU.
- Análisis de vídeo corto en el borde: con `Video::fromFrames(frames, fps)` y muestreo a 2 fps, útil para resumir o describir secuencias breves capturadas por una cámara integrada.
- Aplicaciones de accesibilidad en hardware portátil: descripción de escenas a partir de una imagen, ejecutada íntegramente en el dispositivo.
- Despliegue con reparto de recursos: cargando `LFM3-VL-2B-1nsp.ztc` se libera una NSP para otras tareas del sistema mientras el modelo corre en la otra.
- Integración en productos con Qualcomm Linux (linux-arm64): la API C++ `LLM::fromPath` y el CLI `zetic_lfm3_cli` permiten incorporar el modelo a una aplicación nativa del dispositivo.

## Benchmarks y rendimiento

Rendimiento medido en una placa Dragonwing IQ9 frente a la configuración más rápida probada con llama.cpp en sus NPUs Hexagon:

| Carga de trabajo | llama.cpp | ZETIC | Aceleración |
|---|---:|---:|---:|
| Imagen → primer token | 710 ms | 200 ms | 3,6× |
| Generación | 39 tok/s | 59 tok/s | 1,5× |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: SoC Qualcomm Dragonwing IQ9 (QCS9075) con NPUs Hexagon; el SDK solo funciona en Qualcomm Linux (linux-arm64).
- Almacenamiento: 3,10 GB (`LFM3-VL-2B.ztc`, ambas NSP) o 2,37 GB (`LFM3-VL-2B-1nsp.ztc`, una NSP).
- Memoria: el contexto por defecto es de 2.048 posiciones; ampliarlo a 32.768 consume aproximadamente 0,4 GB adicionales.
- SDK: ixian Hexagon SDK 0.4.0 o superior, distribuido por separado en GitHub; versiones anteriores no pueden leer los archivos `.ztc`.
- No es compatible con GPU de consumo (RTX 4090, etc.), A100, H100 ni con runtimes estándar como vLLM, llama.cpp, Ollama o TGI: el formato `.ztc` solo lo lee el SDK de ZETIC.
- Latencia y throughput: 200 ms hasta el primer token con imagen y 59 tok/s de generación en el QCS9075.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZETIC-ai/LFM3-VL-2B-IQ9 | 2B | 2.048 por defecto; hasta 131.072 | `.ztc` + ixian Hexagon SDK, solo Dragonwing IQ9 | LFM Open License v1.0 | Hugging Face (40 descargas) |
| LiquidAI/LFM3-VL-2B | 2B | no disponible en la información proporcionada | Checkpoint original de Hugging Face | LFM Open License v1.0 | Hugging Face (modelo base) |
| Configuración llama.cpp en Hexagon (referencia del benchmark) | 2B (mismo modelo) | no disponible | llama.cpp sobre NPUs Hexagon | según modelo base | Referencia interna del benchmark de ZETIC |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento cognitivo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia de hardware exclusiva: el paquete solo se ejecuta en Dragonwing IQ9 (QCS9075) con el SDK ixian 0.4.0 o superior; no hay ruta de despliegue en GPU, CPU de servidor ni otros SoC.
- Formato propietario: los archivos `.ztc` no son legibles por herramientas estándar (safetensors, GGUF, vLLM, llama.cpp); la portabilidad es nula fuera del ecosistema ZETIC.
- Contexto por defecto corto (2.048 posiciones): imágenes grandes pueden superar el límite; una foto de 1920×1080 ocupa unos 2.000 tokens de imagen, por lo que requiere ampliar el contexto y consume más memoria.
- El contexto máximo de 131.072 solo está disponible con el paquete de ambas NSP; con una NSP el límite es de 4.096 posiciones.
- Licencia LFM Open License v1.0: es necesario revisar el texto completo antes de uso comercial, ya que puede imponer restricciones adicionales a las de una licencia permisiva estándar.
- Idiomas soportados no documentados en la información disponible; no se puede garantizar un rendimiento multilingüe concreto.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; deben evaluarse empíricamente antes de producción.
- Capacidades de tool calling, agentes y razonamiento multi-paso no documentadas.
- El repositorio tiene 40 descargas y 0 likes, lo que indica una validación comunitaria todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZETIC-ai/LFM3-VL-2B-IQ9
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Revisión del checkpoint base: https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/f83d2b0a2296aaa277f394990a9b8b949ddf9691
- SDK ixian Hexagon para Dragonwing IQ9: https://github.com/zetic-ai/IxianHexagon
- Sitio de ZETIC: https://zetic.ai
