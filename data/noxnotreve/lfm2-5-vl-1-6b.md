# NoxNotreve/LFM2.5-VL-1.6B

## Resumen

LFM2.5-VL-1.6B es un modelo de visión-lenguaje (VLM) de 1.600 millones de parámetros desarrollado por LiquidAI, publicado originalmente en formato nativo y aquí distribuido por NoxNotreve como conversión al formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo (on-device). Se sitúa en el centro de la familia LFM2.5-VL, entre las variantes de 450M y 3B, y combina un backbone de texto híbrido LFM2 con una torre de visión SigLIP2.

El modelo resuelve el problema de ejecutar comprensión de imagen y texto en hardware de borde (móviles Android, portátiles, dispositivos sin GPU dedicada) con un consumo de almacenamiento reducido: las cuantizaciones int4 ocupan 1,30 GB y las int8 1,81 GB. Su relevancia actual radica en que permite OCR, captioning y respuesta visual a preguntas directamente en el dispositivo, sin llamadas a la nube.

La arquitectura combina 16 capas de texto con convoluciones cortas con compuerta y atención con consultas agrupadas (GQA), junto con una torre SigLIP2 de 27 capas y dimensión oculta 1152, idéntica a la del modelo de 3B. Cada imagen se procesa a 512×512 y se convierte en 256 tokens suaves, con un vocabulario de 64k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (convoluciones cortas con compuerta + atención GQA) con torre de visión SigLIP2 |
| Parametros totales | 1.600 millones (1.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinámica; int4 blockwise-32 (lineales de texto) con embedding y lm_head int8; torre de visión int8 |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base en safetensors |
| Capas de texto | 16 |
| Dimensión oculta (texto) | 2048 |
| Vocabulario | 64k |
| Capas de visión | 27 (SigLIP2), dimensión oculta 1152 |
| Resolución de imagen | 512×512, 256 tokens suaves por imagen |
| Imágenes por prompt | Una |

## Arquitectura y entrenamiento

El backbone de texto es un transformer híbrido LFM2 de 16 capas que alterna convoluciones cortas con compuerta (gated short-convolutions) y atención con consultas agrupadas (GQA), con dimensión oculta 2048 y vocabulario de 64k tokens. La torre de visión es un SigLIP2 de 27 capas con dimensión oculta 1152, la misma que emplea la variante de 3B de la familia. La conexión entre visión y texto se realiza mediante un adaptador que aplica un pixel-unshuffle 2×2 antes de proyectar los tokens visuales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio se centra en la conversión y el empaquetado para LiteRT-LM, no en el proceso de entrenamiento del modelo original. La innovación técnica destacable de esta distribución es el formato `.litertlm`: cada archivo incluye el codificador de visión, el adaptador visual y los metadatos de marcadores de posición de imagen, de modo que la CLI `litert-lm run … --attachment` funciona de extremo a extremo.

## Capacidades

- Generación de texto y respuesta visual a preguntas (VQA) sobre una imagen por prompt.
- OCR y lectura de texto en imágenes: la prueba de referencia del autor detecta correctamente el texto "HELLO" en una fotografía.
- Captioning y descripción de imágenes.
- Preguntas sobre color y atributos visuales de sujetos dominantes.
- Procesamiento de imagen a 512×512 con 256 tokens suaves por imagen.
- Inferencia en dispositivo con el codificador de visión en CPU y el modelo de lenguaje en GPU, o ambos en CPU.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- OCR en movilidad: digitalización de tickets, carteles o documentos fotografiados directamente en un móvil Android, usando la cuantización int4 de 1,30 GB que cabe en el almacenamiento de un teléfono de gama media.
- Accesibilidad visual: descripción de escenas o lectura en voz alta de texto para usuarios con discapacidad visual, ejecutándose localmente sin enviar imágenes a la nube.
- Asistente de captura de pantalla: análisis de capturas para extraer información estructurada, con la salvedad de que las preguntas posicionales requieren el build reparado `_fixB`.
- Etiquetado y moderación de imágenes en el borde: clasificación y descripción de contenido subido por usuarios antes de decidir si se envía a un servidor.
- Traducción y extracción de texto en entornos sin conectividad, como almacenes, campo o zonas con red intermitente.
- Prototipado rápido de aplicaciones VLM en portátiles: la CLI `litert-lm` permite probar el modelo con un solo comando sobre macOS (backend WebGPU) sin infraestructura de servidor.
- Verificación de documentos en punto de venta o kiosco: lectura de códigos, formularios o etiquetas con latencia local y sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta verificaciones funcionales: respuesta correcta a una pregunta de texto y a una pregunta de imagen en un Pixel 8a (Android 16, LiteRT-LM 0.16.1), con el modelo de lenguaje en GPU y el codificador de visión en CPU, y de nuevo con ambos en CPU. También se reporta una coincidencia de 4e-7 entre un modelo PyTorch convertido con `litert_torch.convert` y el original en un Galaxy S26, medida que corresponde a la herramienta de conversión, no a este modelo.

## Requisitos de hardware

- Almacenamiento: 1,30 GB para la cuantización int4 y 1,81 GB para la int8.
- VRAM/RAM estimada: no disponible de forma explícita; por el tamaño de los archivos, la inferencia cabe en la memoria compartida de un móvil moderno.
- Verificado en Pixel 8a (Android 16) con LiteRT-LM 0.16.1, tanto con el modelo de lenguaje en GPU y visión en CPU como con ambos en CPU.
- Verificado en Mac M4 Max con `litert-lm` 0.20.0 desde PyPI, usando `--backend gpu` (WebGPU en macOS).
- No se documenta compatibilidad con GPU de escritorio NVIDIA (A100, H100, RTX 4090) ni con vLLM, llama.cpp, Ollama o TGI; el runtime objetivo es LiteRT-LM.
- Latencia y throughput: no disponibles.
- Requisito de Python: 3.10 o superior para `litert-lm` 0.20.0 desde PyPI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B (este) | 1.6B | No disponible | SigLIP2, 512×512, 256 tokens | lfm-open-license-v1.0 | `.litertlm` |
| LFM2.5-VL-450M | 450M | No disponible | Sí (misma familia) | lfm-open-license-v1.0 | `.litertlm` |
| LFM2.5-VL-3B | 3B | No disponible | SigLIP2, 27 capas | lfm-open-license-v1.0 | `.litertlm` |

Las tres variantes pertenecen a la misma familia y comparten licencia y runtime; la de 1.6B ocupa la posición intermedia en tamaño. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Problema conocido en los archivos con los grafos de visión originales (medido con litert-lm 0.16.0, 0.16.1 y 0.17.0): solo el cuarto superior de la imagen llega al modelo. Las preguntas posicionales (localizar, contar, enumerar, "cuál está abajo") pueden devolver respuestas incorrectas sin error y con salida bien formada. La causa es una suposición de factor de reducción en la ruta de visión del runtime, reportada como LiteRT-LM#3246.
- El build reparado `LFM2.5-VL-1.6B_int4_fixB.litertlm` restaura el área visible, pero no el anclaje de coordenadas, que sigue siendo una capacidad del modelo de 3B.
- Con una imagen de 512×512 con 16 bandas numeradas, el modelo de 1.6B degenera en un conteo desbocado en lugar de detenerse limpiamente en 16.
- En GPU con litert-lm 0.19.2, los archivos `_v0200` producen texto corrupto sin error y con código de salida 0; deben usarse con LiteRT-LM 0.20.0.
- Los archivos `_v0200` no se han probado en teléfono con LiteRT-LM 0.20.0 ni en iOS.
- Descargas incompletas: si `run` se detiene tras la descarga (error de bus, código 138 en Mac) o registra `too large for file size`, el archivo puede estar incompleto en `~/.litert-lm/cache/huggingface/`; hay que borrarlo y repetir.
- Solo admite una imagen por prompt.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia lfm-open-license-v1.0: es necesario revisar sus términos antes de un uso comercial; la model card no detalla restricciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NoxNotreve/LFM2.5-VL-1.6B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Variante 450M: https://huggingface.co/litert-community/LFM2.5-VL-450M
- Variante 3B: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue LiteRT-LM#3246: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Script de reexportación de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py
- Script de reempaquetado: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
- Benchmark de runtimes en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
