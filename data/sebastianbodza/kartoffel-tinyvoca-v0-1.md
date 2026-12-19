# SebastianBodza/Kartoffel-TinyVoca-v0.1

## Resumen

Kartoffel-TinyVoca-v0.1 es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza. Se trata de un modelo no autorregresivo extremadamente compacto, con 6,8 millones de parámetros y un tamaño de pesos de aproximadamente 26 MB, diseñado para ejecutarse en CPU sin dependencia de la nube. El modelo forma parte de la familia Kartoffel-TinyVoca, cuya versión estable en la rama `main` es la v0.3, mientras que la v0.1 corresponde a la revisión inicial con vocoder NSF-iSTFTNet anti-metálico y G2P alemán `dizione` incluido.

La relevancia de este modelo radica en su relación entre calidad y coste computacional: con solo 6,8M de parámetros logra una velocidad de 15,7× tiempo real en un único hilo de CPU (19,3× con el vocoder ONNX) y una puntuación UTMOS media de 4,403 en la versión v0.3. Está orientado a aplicaciones de TTS local en dispositivos con recursos limitados, como portátiles, smartphones o entornos embebidos, donde no es viable desplegar modelos de varios cientos de millones de parámetros.

La versión v0.1 aquí documentada emplea una arquitectura NSF-iSTFTNet con supervisión perceptual basada en WavLM y un módulo G2P alemán nativo (Apache-2.0) que elimina la dependencia de `espeak-ng` en tiempo de ejecución. El modelo está publicado bajo licencia CC-BY-4.0 y soporta únicamente el idioma alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No autorregresiva, NSF-iSTFTNet (vocoder neuronal con síntesis de fase) |
| Parametros totales | 6.799.144 (aproximadamente 6,8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y ONNX; el vocoder ONNX ocupa 7,83 MB) |
| Idiomas soportados | Alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

Kartoffel-TinyVoca-v0.1 es un modelo TTS no autorregresivo basado en NSF-iSTFTNet (Neural Source-Filter iSTFTNet), una variante de vocoder neuronal que combina una fuente armónica con un filtro aprendido y síntesis mediante STFT inversa. Esta arquitectura permite generar audio de forma rápida y con menor artefacto metálico que los vocoders basados únicamente en redes convolucionales. El modelo incluye un módulo G2P (grapheme-to-phoneme) alemán nativo llamado `dizione`, publicado bajo Apache-2.0, que evita la dependencia de `espeak-ng` en producción.

El entrenamiento de la familia Kartoffel-TinyVoca emplea supervisión perceptual mediante características multicapa de `microsoft/wavlm-base-plus` (capas 2, 4, 6, 8, 10 y 12) y consistencia de timbre de hablante (capas 3 y 6). La versión v0.3 añade optimización diferenciable de SpeechMOS anclada (DiffRO) con pérdidas multiescala Mel de BigVGAN-v2, pérdida de fase anti-wrapping (APNet2) y discriminadores MPD/Complex-STFT. La v0.1, documentada aquí, corresponde a la revisión inicial con el vocoder NSF-iSTFTNet anti-metálico y el G2P alemán incluido. No se dispone de datos sobre el número exacto de tokens de entrenamiento ni sobre la composición completa del dataset en la información proporcionada.

## Capacidades

- Generación de voz en alemán a partir de texto, con 74 voces disponibles en la familia (la v0.1 comparte el mismo tamaño de 6,8M de parámetros).
- Síntesis no autorregresiva de alta velocidad: 15,7× tiempo real en un único hilo de CPU; 19,3× con el vocoder ONNX.
- Ejecución completamente local sin dependencia de la nube ni de `espeak-ng` en tiempo de ejecución.
- Soporte de conversión de grafemas a fonemas alemán mediante el módulo `dizione` incluido.
- Compatibilidad con exportación a ONNX para despliegue en entornos con recursos limitados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (es un modelo exclusivamente TTS).

## Casos de uso

- **Lectura de textos en aplicaciones de accesibilidad**: el modelo puede convertir texto alemán en voz sintética en tiempo real en un portátil o smartphone sin conexión, gracias a su velocidad de 15,7× tiempo real en CPU y su tamaño de 26 MB.
- **Asistentes de voz embebidos en dispositivos IoT**: al ejecutarse en un solo hilo de CPU y ocupar menos de 30 MB, es adecuado para dispositivos con memoria y cómputo restringidos donde no cabe un modelo TTS de cientos de millones de parámetros.
- **Generación de audiolibros y podcasts locales**: con 74 voces disponibles en la familia y una puntuación UTMOS media de 4,403 en v0.3, puede narrar textos largos en alemán de forma local sin coste de API.
- **Síntesis de voz para pruebas y prototipado**: los desarrolladores pueden integrar el modelo en pipelines de CI/CD para generar audio de prueba en alemán sin depender de servicios externos.
- **Locución de notificaciones y avisos en aplicaciones de escritorio**: la baja latencia y el reducido consumo de recursos permiten generar avisos hablados en alemán bajo demanda en aplicaciones de escritorio.
- **Generación de contenido para vídeos y demos**: la disponibilidad de múltiples estilos de voz (masculina profunda, femenina clara, narrador, presentador de noticias) permite producir locuciones para prototipos y demostraciones sin contratar servicios de TTS en la nube.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles corresponden a la suite de evaluación de 48 frases en alemán (hold-out) y se presentan por versión de la familia Kartoffel-TinyVoca. La v0.1 aparece con los siguientes valores:

| Version | Size | Low-Male UTMOS ↑ | Female UTMOS ↑ | Hard Tech/Anglicisms UTMOS ↑ | Avg UTMOS ↑ | Low hop14 ↓ | WavLM Spk Sim ↑ | 1-Thread CPU Speed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline TinyVoca | 17,5 MB | 3,602 | 4,059 | — | — | -3,21 dB | — | 55,5× RT |
| Studio Ground Truth | — | 4,174 | 4,273 | — | — | -1,99 dB | — | — |
| Kartoffel-TinyVoca-v0.1 | 25,97 MB | 4,198 | 4,243 | — | — | -3,27 dB | — | 15,7× RT |
| Kartoffel-TinyVoca-v0.2 | 25,97 MB | 4,223 | 4,229 | 4,168 | 4,207 | -3,87 dB | 0,7568 | 15,7× RT |
| Kartoffel-TinyVoca-v0.3 | 25,97 MB | 4,391 | 4,422 | 4,397 | 4,403 | — | — | 15,7× RT |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la información disponible, dado que se trata de un modelo TTS y no de un modelo de lenguaje.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no requiere GPU; el modelo está diseñado para ejecutarse en CPU. En GPU, el consumo de memoria sería inferior a 1 GB dado el tamaño de 26 MB de pesos.
- **GPU recomendadas**: no aplica; cualquier GPU con al menos 1 GB de VRAM podría ejecutarlo, pero el diseño está optimizado para CPU.
- **Cabe en consumer GPU**: sí, en cualquier GPU consumer, aunque su uso previsto es en CPU.
- **Opciones de despliegue**: PyTorch (librería nativa), ONNX Runtime (vocoder ONNX de 7,83 MB), y cualquier entorno que soporte safetensors. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput estimados**: 15,7× tiempo real en un único hilo de CPU; 19,3× tiempo real con el vocoder ONNX. No se proporcionan cifras de latencia absoluta en milisegundos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de TTS alemán de tamaño similar en la información proporcionada. La comparativa interna de la familia Kartoffel-TinyVoca se muestra a continuación:

| Modelo | Parametros | Contexto | Rendimiento (UTMOS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kartoffel-TinyVoca-v0.1 | 6,8M | No aplica | 4,198 (male) / 4,243 (female) | CC-BY-4.0 | Hugging Face |
| Kartoffel-TinyVoca-v0.2 | 6,8M | No aplica | 4,207 (avg) | CC-BY-4.0 | Hugging Face (rama v0.2) |
| Kartoffel-TinyVoca-v0.3 | 6,8M | No aplica | 4,403 (avg) | CC-BY-4.0 | Hugging Face (rama main) |
| Baseline TinyVoca | 4,56M | No aplica | 3,602 (low) | No disponible | Hugging Face (rama baseline) |

No se conocen alternativas externas comparables en la información disponible.

## Limitaciones y advertencias

- **Idioma único**: el modelo solo soporta alemán; no genera voz en otros idiomas.
- **Sesgos conocidos**: no se documentan sesgos específicos, pero al entrenarse con 74 voces concretas, la diversidad de acentos y estilos puede ser limitada.
- **Riesgo de alucinación**: en TTS, el riesgo se manifiesta como pronunciación incorrecta de palabras técnicas, anglicismos o nombres propios; la v0.2 añadió 5.415 enunciados de tecnología/anglicismos para mitigarlo (WER del 5,50% y 8,20% en tech).
- **Limitaciones de contexto**: al ser un modelo TTS no autorregresivo, la longitud de las frases está limitada por el entrenamiento (la v0.3 usa crops de 128 frames, 1,37 s); frases muy largas pueden requerir segmentación.
- **Restricciones de licencia**: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia.
- **Caveats para producción**: la v0.1 es una revisión inicial; la rama `main` (v0.3) es la estable y recomendada para producción. La v0.1 no incluye las mejoras de WavLM perceptual, prosodia de contexto largo ni optimización DiffRO de versiones posteriores.

## Enlaces

- [Hugging Face: SebastianBodza/Kartoffel-TinyVoca-v0.1](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.1)
- [Rama v0.2](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca/tree/v0.2)
- [Rama v0.1](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca/tree/v0.1)
- [Rama baseline](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca/tree/baseline)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca)
- [Imagen del proyecto](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca/resolve/main/kartoffel.webp)
