# taobao-mnn/LFM3-Omni-2B-MNN

## Resumen

LFM3-Omni-2B-MNN es la versión cuantizada y empaquetada para el runtime MNN del modelo multimodal LiquidAI/LFM3-Omni-2B, desarrollado originalmente por Liquid AI. El repositorio lo publica taobao-mnn, el equipo vinculado al motor de inferencia MNN de Alibaba, y su propósito no es entrenar un modelo nuevo sino ofrecer una conversión lista para ejecutar en CPU y Metal (Apple Silicon) con un consumo de memoria reducido. El modelo cubre una modalidad any-to-any: acepta texto, imágenes, fotogramas de vídeo y audio como entrada, y produce texto y voz como salida.

La relevancia de esta ficha está en que permite desplegar un modelo omni de 2B parámetros en hardware de consumo sin GPU dedicada, gracias a la cuantización HQQ INT4 del núcleo lingüístico, INT8 en los codificadores visual y de audio, y BF16 en los embeddings de audio. El paquete completo ocupa 1,7 GB en el repositorio, lo que lo hace manejable para aplicaciones locales y entornos embebidos.

La arquitectura concreta del modelo base no se detalla en la información disponible; la model card solo describe los componentes del paquete MNN (llm, visual, audio, depth, codec) y su configuración de ejecución por defecto en CPU con 4 hilos y modos de precisión y memoria bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-Omni-2B; paquete MNN con submodelos llm, visual, audio, depth y codec) |
| Parametros totales | 2B (según el nombre del modelo base; desglose no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HQQ INT4 (grupo 64, escalas FP16) en pesos del lenguaje, cabezas de salida y embeddings compartidos; INT8 en codificador visual y codificador de audio; BF16 en embeddings de audio; FP16 en depth/codec de voz |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0; condiciones de uso comercial en la sección 5) |
| Formato de pesos | MNN (`llm.mnn` / `llm.mnn.weight`, `visual.mnn` / `visual.mnn.weight`, `audio.mnn`, `depth.mnn`, `codec.mnn`, `audio_embeddings_bf16.bin`, `tokenizer.mtok`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La model card del repositorio MNN se limita a describir la estructura del paquete de inferencia: un submodelo lingüístico principal, un codificador visual, un codificador de audio, un módulo de profundidad para la generación de voz y un códec de audio. La salida de voz se produce a 24 kHz mediante `Llm::generateTTS` y se recibe a través de `setWavformCallback`.

La innovación técnica destacable de este repositorio es el pipeline de cuantización mixta orientado a ejecución en CPU: HQQ INT4 con grupo de 64 y escalas FP16 para el transformer lingüístico, INT8 para los codificadores de percepción y BF16 para los embeddings de audio, combinado con las optimizaciones de MNN (`MNN_LOW_MEMORY`, `MNN_SUPPORT_TRANSFORMER_FUSE`). En Apple Silicon se puede activar el backend Metal para el modelo principal manteniendo el submodelo multimodal en CPU.

## Capacidades

- Generación de texto a partir de entradas multimodales: texto, imágenes, fotogramas de vídeo y audio.
- Respuesta en texto y síntesis de voz (salida de audio a 24 kHz).
- Comprensión de imágenes para preguntas y respuestas visuales (image question answering).
- Reconocimiento de voz en inglés, validado en pruebas de humo tanto en CPU como en Metal.
- Entrada combinada de imagen, texto y voz, con verificación de reconocimiento posterior sobre la voz sintetizada.
- Procesamiento de vídeo mediante fotogramas repetidos introducidos con `MultimodalPrompt` (la validación se realizó con imágenes estáticas repetidas).
- Inferencia local en CPU con 4 hilos y modos de baja precisión y baja memoria.
- Soporte de backend Metal en Apple Silicon para el submodelo lingüístico.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Asistentes de voz locales: el modelo puede recibir audio y devolver texto y voz sintetizada a 24 kHz, lo que permite construir interfaces conversacionales por voz que se ejecutan íntegramente en el dispositivo sin depender de servicios en la nube.
- Descripción y análisis de imágenes en aplicaciones de accesibilidad: la entrada de imagen mediante la etiqueta de imagen en el prompt y la salida de texto permiten generar descripciones automáticas o responder preguntas sobre el contenido visual en tiempo real.
- Procesamiento de vídeo por muestreo de fotogramas: para resúmenes o preguntas sobre secuencias, se pueden enviar fotogramas seleccionados con `MultimodalPrompt` y obtener respuestas textuales, útil en herramientas de análisis de contenido grabado.
- Aplicaciones de escritorio y móviles con MNN: al estar empaquetado para MNN, encaja en apps que ya usan este runtime en Android, iOS, macOS o Linux, con un footprint de 1,7 GB y ejecución en CPU de 4 hilos.
- Prototipado en Apple Silicon: con el backend Metal activado para el modelo lingüístico, sirve para validar flujos omni (imagen, voz, texto) en portátiles y equipos de sobremesa con chip de Apple.
- Transcripción y respuesta hablada en inglés: dado que el reconocimiento de voz en inglés está validado, puede usarse como base para dictado o asistentes de voz en inglés con respuesta sintetizada.
- Evaluación comparativa de cuantización: para investigadores interesados en medir el impacto de HQQ INT4 frente al modelo original en tareas multimodales, el repositorio incluye `conversion_manifest.json` con la versión de origen, la información de cuantización y los registros de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta pruebas de humo funcionales realizadas el 2026-11-17 en macOS Apple Silicon: reconocimiento de voz en inglés en CPU y Metal, preguntas y respuestas sobre imagen en Metal, síntesis de voz, entrada conjunta de imagen, texto y voz, y re-reconocimiento de la voz sintetizada. También se señala que en un caso de salida intercalada en chino se observó una inconsistencia entre el texto y la voz, presente tanto en el modelo original como en la versión MNN.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 1,7 GB y la configuración por defecto está pensada para CPU con `precision=low` y `memory=low`, lo que sugiere un consumo de memoria del orden de pocos gigabytes.
- GPU recomendadas: no se especifican; la validación oficial se hizo en CPU y en Metal sobre Apple Silicon. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- GPU de consumo: el modelo está diseñado para CPU y para el backend Metal de Apple Silicon; no se documenta compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: MNN (compilación con `MNN_BUILD_LLM=ON`, `MNN_LOW_MEMORY=ON`, `MNN_SUPPORT_TRANSFORMER_FUSE=ON`, `MNN_BUILD_AUDIO=ON`, `MNN_BUILD_OPENCV=ON`, `MNN_IMGCODECS=ON`; opcionalmente `MNN_METAL=ON`), usando el binario `llm_demo` o la API `Llm` para TTS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito de versión: se debe usar el commit `5085d56221b939b8fd5e52885d2a4f295c6bbcc6` de MNN, que incluye soporte para LFM3.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos alternativos de la misma categoría (omni de ~2B parámetros), por lo que no es posible establecer una comparación rigurosa.

## Limitaciones y advertencias

- La salida intercalada de texto y voz en chino presenta inconsistencias entre ambas modalidades, según la propia model card, y el fenómeno también aparece en el modelo original.
- El reconocimiento de voz validado es únicamente en inglés; no hay datos sobre otros idiomas.
- La validación de vídeo se realizó con imágenes estáticas repetidas, no con vídeo real en movimiento.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no documentados.
- Licencia LFM Open License v1.0: el uso comercial está sujeto a las condiciones de la sección 5 de la licencia, que deben revisarse antes de desplegar en producción.
- El paquete depende de una versión concreta de MNN; usar otra compilación puede romper la compatibilidad.
- La cuantización HQQ INT4 puede degradar la calidad respecto al modelo original; no se han publicado mediciones de esa degradación.
- Es un artefacto de conversión de terceros (taobao-mnn), no una publicación oficial de Liquid AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taobao-mnn/LFM3-Omni-2B-MNN
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio ModelScope: https://modelscope.cn/models/MNN/LFM3-Omni-2B-MNN
- Repositorio MNN en GitHub: https://github.com/alibaba/MNN
- Documentación de MNN-LLM: https://mnn-docs.readthedocs.io/en/latest/transformers/llm.html
- Manifiesto de conversión: `conversion_manifest.json` (incluido en el repositorio)
- Licencia: `LICENSE` (LFM Open License v1.0, incluida en el repositorio)
