# Serkan007/Kokoro-82M-CoreML

## Resumen

Kokoro-82M-CoreML es una exportación a CoreML del modelo de síntesis de voz hexgrad/Kokoro-82M, publicada por el usuario Serkan007. Se trata de un modelo text-to-speech (TTS) de 82 millones de parámetros convertido a FP16 y optimizado para ejecutarse en el Apple Neural Engine (ANE), lo que permite inferencia local en dispositivos Apple con iOS 18+ o macOS 15+. El pipeline completo (BERT, predicción de duración, alineamiento de forma fija, prosodia y decodificador) se ejecuta en una única llamada CoreML mediante el archivo `kokoro_5s.mlmodelc`, mientras que la conversión grafema-fonema (G2P) se realiza con un par de modelos CoreML separados.

El modelo resuelve la necesidad de generar voz neuronal de calidad en dispositivos Apple sin depender de la nube ni de GPUs dedicadas, aprovechando el acelerador neuronal integrado. Es relevante porque ofrece una alternativa ligera (325 MB en FP16, con una variante INT8 de 83 MB publicada por otro autor) y multilingüe (10 idiomas, 54 voces predefinidas) bajo licencia Apache-2.0, lo que facilita su integración en aplicaciones iOS y macOS.

El modelo base, Kokoro-82M, es conocido en la comunidad open source por su relación calidad-tamaño en TTS, y esta conversión CoreML lo hace directamente desplegable en el ecosistema Swift mediante la librería speech-swift.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS neuronal (BERT + predicción de duración + alineamiento + prosodia + decodificador), exportado a CoreML |
| Parametros totales | 82M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (máximo 128 fonemas por pasada; audio máximo 5 s, 200 frames a 40 fps) |
| Tipos de cuantizacion | FP16 (versión principal); existe variante INT8 k-means palettized de otro autor |
| Idiomas soportados | en, zh, es, fr, hi, it, ja, ko, pt (10 idiomas según la model card, incluyendo inglés US/UK) |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML (`.mlmodelc` precompilado) |

## Arquitectura y entrenamiento

El modelo es una exportación end-to-end a CoreML del modelo base hexgrad/Kokoro-82M. La arquitectura interna del pipeline incluye un codificador BERT para el texto, un predictor de duración, un módulo de alineamiento de forma fija, un modelo de prosodia y un decodificador de audio. Todo ello se empaqueta en un único `kokoro_5s.mlmodelc` de 325 MB en FP16, ejecutable en una sola llamada CoreML. La conversión G2P (grafema a fonema) se gestiona con dos modelos CoreML adicionales (`G2PEncoder.mlmodelc` de 0,7 MB y `G2PDecoder.mlmodelc` de 0,8 MB).

La model card no proporciona detalles sobre el entrenamiento del modelo base: no se indica el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La información disponible se limita a los parámetros de inferencia: frecuencia de muestreo de 24 kHz, dimensión de estilo de 256, máximo de 128 fonemas por pasada y audio máximo de 5 segundos (200 frames a 40 fps). La optimización principal de esta conversión es la compatibilidad con el Apple Neural Engine, lo que implica restricciones de forma fija (ventana de 5 segundos) para permitir la compilación a CoreML.

## Capacidades

- Síntesis de voz (text-to-speech) end-to-end en dispositivos Apple.
- Soporte multilingüe: 10 idiomas (inglés US/UK, español, francés, hindi, italiano, japonés, coreano, portugués y chino).
- 54 voces predefinidas mediante embeddings de estilo (dimensión 256).
- Conversión grafema-fonema (G2P) integrada mediante modelos CoreML separados.
- Ejecución en Apple Neural Engine (ANE) con una única llamada CoreML para el pipeline completo.
- Audio de salida a 24 kHz.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es un modelo exclusivamente TTS.

## Casos de uso

- Lectura de textos en aplicaciones iOS/macOS: el modelo puede integrarse en apps nativas mediante speech-swift para leer notificaciones, artículos o mensajes en voz alta, aprovechando el ANE para bajo consumo energético.
- Asistentes de voz offline: al ejecutarse localmente sin conexión, es adecuado para asistentes que deben funcionar sin red y con privacidad de datos, sintetizando respuestas de hasta 5 segundos por pasada.
- Audiolibros y contenido accesible: con 54 voces en 10 idiomas, permite generar narraciones multilingües para personas con discapacidad visual o para consumo de contenido en formato audio.
- Aprendizaje de idiomas: la variedad de idiomas y voces permite practicar pronunciación y comprensión auditiva con síntesis de calidad en español, francés, italiano, etc.
- Integración en pipelines Swift: mediante la librería speech-swift y su CLI (`swift run audio kokoro ...`), se puede automatizar la generación de audio en scripts de build o herramientas de desarrollo.
- Prototipado de interfaces conversacionales: para desarrolladores que necesitan un TTS ligero en macOS/iOS sin depender de APIs externas, el modelo ofrece una solución de 325 MB con licencia permisiva.
- Generación de avisos y alertas dinámicas: en apps de salud, finanzas o domótica, el modelo puede sintetizar mensajes cortos (menos de 5 s) en tiempo real en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona únicamente una métrica comparativa para la variante INT8 de otro autor: distancia log-spec de 0,42 frente a la referencia FP16 en una utterance de validación, pero no se proporcionan valores absolutos de calidad (MOS, WER, etc.) ni comparativas con otros modelos TTS.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo está diseñado para el Apple Neural Engine. El archivo principal ocupa 325 MB en FP16 (83 MB en la variante INT8 de otro autor).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Neural Engine; también compatible con CPU/GPU de Apple como fallback.
- Cabe en consumer GPU: sí, en cualquier Mac con Apple Silicon; no está pensado para GPUs NVIDIA/AMD.
- Sistema operativo: requiere iOS 18+ o macOS 15+.
- Opciones de despliegue: CoreML nativo, librería speech-swift (Swift Package), CLI incluida (`swift run audio kokoro`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS CoreML).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M-CoreML (este) | 82M | 128 fonemas / 5 s audio | 10 | Apache-2.0 | Hugging Face (CoreML) |
| hexgrad/Kokoro-82M (base) | 82M | No disponible | 10 | Apache-2.0 | Hugging Face (PyTorch) |
| aufklarer/Kokoro-82M-CoreML-INT8 | 82M | Igual (5 s) | 10 | Apache-2.0 | Hugging Face (CoreML, 83 MB) |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye otros modelos TTS comparables (como Piper, Coqui XTTS o Bark). La diferencia clave entre las tres versiones es el formato y la precisión: PyTorch original frente a CoreML FP16 (325 MB) y CoreML INT8 (83 MB, con una distancia log-spec de 0,42 respecto a FP16).

## Limitaciones y advertencias

- Límite de audio de 5 segundos por pasada y máximo de 128 fonemas, lo que obliga a fragmentar textos largos en múltiples llamadas.
- Restricción de plataforma: requiere iOS 18+ o macOS 15+ y hardware Apple con Neural Engine; no es desplegable en Linux, Windows ni GPUs NVIDIA.
- No se han publicado benchmarks de calidad (MOS, inteligibilidad) en la información disponible, por lo que el rendimiento real en producción no está cuantificado.
- El modelo es una conversión de terceros (Serkan007) del modelo base de hexgrad; la calidad depende de la fidelidad de la conversión CoreML.
- Riesgo de alucinación no aplica en el sentido de texto generativo, pero sí puede haber errores de pronunciación en G2P para palabras fuera de los diccionarios (`us_gold.json`, `us_silver.json` cubren inglés; otros idiomas pueden tener cobertura menor).
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las licencias de los diccionarios y del modelo base (ambas Apache-2.0 según la model card).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria extensa.
- La model card incluye un ejemplo de código que referencia `aufklarer/Kokoro-82M-CoreML` en lugar de `Serkan007/Kokoro-82M-CoreML`, lo que puede causar confusión al integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Serkan007/Kokoro-82M-CoreML
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Variante INT8: https://huggingface.co/aufklarer/Kokoro-82M-CoreML-INT8
- Librería speech-swift: https://github.com/soniqo/speech-swift
- Web del autor de speech-swift: https://soniqo.audio
- Blog: https://soniqo.audio/blog
- Artículo relacionado (MLX vs CoreML): https://blog.ivan.digital/mlx-vs-coreml-on-apple-silicon-a-practical-guide-to-picking-the-right-backend-and-why-you-should-f77ddea7b27a
