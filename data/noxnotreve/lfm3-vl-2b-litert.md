# NoxNotreve/LFM3-VL-2B-LiteRT

## Resumen

LFM3-VL-2B-LiteRT es una conversión al formato LiteRT-LM del modelo vision-language LFM3-VL-2B de Liquid AI, orientada a inferencia totalmente en dispositivo (on-device) en teléfonos y equipos de borde. El modelo base combina un decodificador de lenguaje LFM3 de 1,73B parámetros con un codificador visual de 164M parámetros y un proyector de 25M, sumando 1,92B parámetros totales. Esta conversión, publicada por el usuario NoxNotreve, empaqueta los pesos en ficheros `.litertlm` optimizados para el runtime LiteRT-LM 0.18.1, con variantes int4 y fp16 y dos longitudes de contexto (2.048 y 4.096 tokens).

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo multimodal con razonamiento explícito en hardware móvil de consumo: según la model card, la variante int4 alcanza 37,88 tokens/s de decodificación en la GPU de un Galaxy S26 tras un prefill de 1.024 tokens, frente a 14,96 tokens/s de la variante fp16. El modelo acepta texto e imágenes (el vídeo no está incluido en esta conversión) y, por defecto, genera un bloque de razonamiento antes de responder.

La arquitectura del decodificador es híbrida: 24 capas compuestas por 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global. El codificador visual tiene 14 capas con 8 convoluciones depthwise 2D con compuerta y 6 capas de atención bidireccional. Cada imagen se tokeniza en 256 tokens a resolución 512 × 512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador LFM3 híbrido (convoluciones cortas con compuerta + atención de ventana deslizante + atención global) con codificador visual convolucional y proyector |
| Parametros totales | 1,92B (1,73B decodificador de lenguaje + 164M codificador visual + 25M proyector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (`int4` y `f16`) o 4.096 tokens (`int4_ctx4096`) |
| Tipos de cuantizacion | int4 (pesos en bloques de 32, proyección de salida int8, embeddings int8) y fp16; codificador visual en fp32 en ambas variantes |
| Idiomas soportados | Inglés (`en`) |
| Licencia | LFM 1.0 (`lfm1.0`, etiquetada como `other`) |
| Formato de pesos | `.litertlm` (LiteRT-LM); el repositorio base ofrece también GGUF, MLX y ONNX |

## Arquitectura y entrenamiento

El decodificador de lenguaje LFM3 emplea una arquitectura híbrida de 24 capas que alterna 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Esta combinación reduce el coste computacional y de memoria frente a un transformer de atención completa, lo que explica su viabilidad en GPU móvil. El codificador visual consta de 14 capas: 8 convoluciones depthwise 2D con compuerta y 6 capas de atención bidireccional, seguidas de un proyector de 25M parámetros que alinea las representaciones visuales con el espacio del decodificador. Cada imagen de 512 × 512 se convierte en 256 tokens.

La model card de esta conversión no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde a la model card del modelo base de Liquid AI y no se incluye en la información disponible. La innovación destacable de esta conversión es el propio pipeline de conversión (litert-torch 0.10.0 para el codificador visual y litert-lm-builder 0.18.1 para el decodificador), que produce artefactos ejecutables con backend GPU y vision-backend GPU en el runtime LiteRT-LM. El modelo incorpora además un modo de razonamiento (thinking) activable o desactivable mediante la etiqueta think.

## Capacidades

- Generación de texto y razonamiento multimodal: responde preguntas sobre imágenes con cadena de razonamiento opcional (thinking on/off).
- Comprensión visual: lectura de texto en imágenes (OCR), descripción de escenas y localización de objetos en fotografías.
- Razonamiento multi-paso: el modo thinking permite descomponer la respuesta en pasos antes de contestar; la variante de 4.096 tokens evita que el razonamiento agote el contexto.
- Procesamiento de imágenes a 512 × 512, con 256 tokens por imagen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Vídeo: el modelo base lo soporta, pero esta conversión LiteRT-LM no incluye la ruta de vídeo.

## Casos de uso

- Asistencia visual en movilidad sin conexión: una aplicación Android puede ejecutar el fichero int4 en la GPU del teléfono (37,88 tokens/s en un Galaxy S26) para describir escenas o leer carteles sin enviar imágenes a un servidor, lo que protege la privacidad del usuario.
- Lectura de documentos y etiquetas: el modelo responde a preguntas sobre texto presente en imágenes (por ejemplo, "¿qué palabras aparecen en el cartel amarillo?"), útil para accesibilidad o digitalización de recibos en campo.
- Localización de objetos para realidad aumentada: con el modo thinking activado y la variante de 4.096 tokens, el modelo indica dónde colocar un objeto en una foto; la model card reporta 21 de 30 peticiones correctas en esta tarea.
- Verificación visual en aplicaciones de campo: técnicos que necesitan comprobar el estado de un equipo a partir de una foto pueden obtener una respuesta razonada en el propio dispositivo, sin depender de conectividad.
- Prototipado de interfaces multimodales: desarrolladores que quieran validar flujos image-text-to-text con LiteRT-LM 0.18.1 pueden usar los tres artefactos publicados para comparar latencia y precisión entre int4 y fp16 antes de comprometerse con un despliegue.
- Filtrado y moderación de imágenes en el borde: clasificación y descripción de imágenes en el propio dispositivo antes de decidir si se suben a la nube, reduciendo ancho de banda y exposición de datos.
- Demostraciones educativas de IA en dispositivo: el tamaño de 2,07 GB del fichero int4 permite distribuirlo en terminales de gama alta para talleres sobre modelos multimodales cuantizados.

## Benchmarks y rendimiento

La model card proporciona mediciones de velocidad y precisión cualitativa, pero no resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | int4 (2.048 ctx) | int4 (4.096 ctx) | f16 |
|---|---|---|---|
| Decodificación en Galaxy S26 GPU (tras prefill de 1.024 tokens) | 37,88 tokens/s | 34,35 tokens/s | 14,96 tokens/s |
| Decodificación en Mac GPU | Referencia | 11 % más lenta que int4 | No disponible |
| Precisión en preguntas con respuesta única (Galaxy S26, Pixel 8a, Mac) | 7/7, 7/7, 18/18 | No disponible | Igual o inferior a int4 |
| Tarea de colocar objeto en foto (30 peticiones, Mac GPU) | 17 aciertos, 7 sin respuesta por agotar contexto | 21 aciertos, 0 sin respuesta | No disponible |
| Memoria en Pixel 8a | Más de 1,4 GB por debajo del límite de prueba | No disponible | En el límite de prueba |

## Requisitos de hardware

- VRAM/almacenamiento: el fichero int4 ocupa 2,07 GB y el fp16 4,44 GB; en el Pixel 8a el int4 queda más de 1,4 GB por debajo del límite de memoria de la prueba, mientras que el fp16 se sitúa en ese límite.
- GPU recomendadas: GPU integradas de móvil de gama alta (Galaxy S26, Pixel 8a) y GPU de Mac; no se especifican modelos de GPU de escritorio en la información disponible.
- Cabe en GPU de consumo: sí, en teléfonos de gama alta y en Mac; no hay datos sobre RTX 4090, A100 o H100.
- Opciones de despliegue: runtime LiteRT-LM 0.18.1 con backend GPU y vision-backend GPU, invocable mediante la herramienta de línea de comandos `litert-lm` (por ejemplo, con `uvx --from litert-lm==0.18.1`). Para otros runtimes, el repositorio base de Liquid AI ofrece GGUF, MLX 4-bit y ONNX.
- Latencia y throughput: 37,88 tokens/s (int4, Galaxy S26 GPU) y 34,35 tokens/s (int4_ctx4096, misma GPU) tras un prefill de 1.024 tokens; 14,96 tokens/s para fp16. No se publican cifras de prefill en milisegundos.
- Preprocesado obligatorio: LiteRT-LM 0.18.1 estira toda imagen a 512 × 512 sin conservar relación de aspecto ni orientación EXIF, por lo que hay que rotar y redimensionar la imagen antes de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-LiteRT (esta ficha) | 1,92B | 2.048 o 4.096 | LiteRT-LM, on-device | LFM 1.0 | Conversión comunitaria; int4 y fp16; solo texto e imagen |
| LiquidAI/LFM3-VL-2B (base) | 1,92B | No disponible en la información proporcionada | Safetensors y variantes GGUF, MLX, ONNX | LFM 1.0 | Modelo original de Liquid AI; incluye vídeo |
| LiquidAI/LFM3-VL-2B-GGUF | 1,92B | No disponible en la información proporcionada | GGUF (llama.cpp) | LFM 1.0 | Alternativa para CPU y GPU de escritorio |
| LiquidAI/LFM3-VL-2B-MLX-4bit | 1,92B | No disponible en la información proporcionada | MLX 4-bit | LFM 1.0 | Orientado a Apple Silicon |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el repositorio declara únicamente inglés; el rendimiento en castellano no está verificado.
- Contexto corto: 2.048 tokens en las variantes estándar; con thinking activado, el razonamiento puede agotar el contexto y dejar la respuesta sin completar (ocurrió en 7 de 30 peticiones con el fichero de 2.048 tokens).
- Preprocesado frágil: LiteRT-LM 0.18.1 no respeta la relación de aspecto ni la orientación EXIF, por lo que imágenes sin redimensionar a 512 × 512 producen resultados degradados.
- Sin vídeo: aunque el modelo base lo soporta, esta conversión no incluye la ruta de vídeo.
- Precisión: la variante fp16 reproduce con más fidelidad la redacción exacta del modelo fuente; la int4 prioriza velocidad y memoria.
- Licencia LFM 1.0: es una licencia propia de Liquid AI etiquetada como `other`; deben revisarse sus términos antes de un uso comercial.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de sesgos en la información disponible.
- Madurez: el repositorio tiene 4 descargas y 0 likes, y fue creado el 2 de diciembre de 2026; es una conversión comunitaria, no oficial de Liquid AI.
- Tool calling y agentes: no hay evidencia en la información proporcionada de que esta conversión los soporte.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/NoxNotreve/LFM3-VL-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- MLX 4-bit del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX-4bit
- ONNX del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-ONNX
- Licencia: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/blob/main/LICENSE
