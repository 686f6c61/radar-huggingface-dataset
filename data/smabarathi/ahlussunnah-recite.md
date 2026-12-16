# smabarathi/ahlussunnah-recite

## Resumen

`smabarathi/ahlussunnah-recite` es una conversión a formato GGML de whisper.cpp del modelo `tarteel-ai/whisper-base-ar-quran`, un Whisper base afinado por Tarteel AI para reconocimiento de voz en árabe coránico. El autor, smabarathi, publica el artefacto cuantizado en q8_0 sin modificaciones adicionales respecto al modelo base, con el objetivo declarado de ejecutar comprobación de recitación en dispositivo dentro de la aplicación Ahlussunnah Family (Qirthas).

Se trata de un modelo de reconocimiento automático de voz (ASR) de tipo encoder-decoder transformer, con aproximadamente 74 millones de parámetros (arquitectura Whisper base estándar), distribuido como un único fichero binario GGML de unos 0,2 GB. Su relevancia es práctica: permite inferencia local sin GPU en dispositivos móviles o embebidos para transcripción de recitación coránica en árabe, un caso de uso de nicho con requisitos de privacidad y funcionamiento offline.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye model card extensa ni datos de evaluación propios más allá de la conversión y el hash SHA-256 del binario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper base (encoder-decoder transformer) |
| Parametros totales | ~74 millones (Whisper base estándar; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper base usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | q8_0 (GGML) |
| Idiomas soportados | árabe (orientado a recitación coránica); no se detallan otros |
| Licencia | Apache-2.0 |
| Formato de pesos | GGML (whisper.cpp), fichero `ggml-whisper-base-ar-quran-q8_0.bin` |

## Arquitectura y entrenamiento

El modelo subyacente es `tarteel-ai/whisper-base-ar-quran`, un Whisper base de OpenAI afinado por Tarteel AI sobre audio de recitación coránica en árabe. La arquitectura es la de Whisper: un encoder transformer que procesa espectrogramas log-Mel de 80 canales y un decoder transformer autorregresivo que genera tokens de texto, con atención encoder-decoder. Al ser la variante base, el encoder y el decoder tienen 6 capas cada uno con dimensión de modelo 512 y 8 cabezas de atención.

La conversión realizada por smabarathi consiste únicamente en transformar los pesos originales a formato GGML compatible con whisper.cpp y cuantizarlos a q8_0 (enteros de 8 bits con escala por bloque), sin reentrenamiento ni ajuste posterior. No se proporciona información sobre el dataset de afinado, número de tokens de audio, ni si hubo técnicas de regularización o aumentación de datos en el modelo base; esos detalles corresponderían a la model card de Tarteel AI, no incluida en la información disponible.

## Capacidades

- Reconocimiento automático de voz (ASR) en árabe, orientado específicamente a recitación coránica.
- Transcripción de audio a texto en formato whisper.cpp, ejecutable en CPU sin dependencias de GPU.
- Inferencia en dispositivo (on-device) gracias a la cuantización q8_0 y al tamaño reducido del binario (~0,2 GB).
- Integración con la aplicación Ahlussunnah Family (Qirthas) para comprobación de recitación.
- No se documentan capacidades de traducción, detección de idioma, tool calling, agentes, visión ni audio más allá de la transcripción ASR estándar de Whisper.

## Casos de uso

- Comprobación de recitación coránica en aplicación móvil: el modelo transcribe la recitación del usuario y la aplicación la compara con el texto esperado, funcionando offline gracias al binario GGML de 0,2 GB y a la inferencia en CPU.
- Transcripción de audio religioso en árabe: grabaciones de sermones o recitaciones pueden transcribirse localmente sin enviar audio a servicios en la nube, preservando la privacidad.
- Subtitulado automático de contenido coránico en vídeo: integración en pipelines de edición para generar subtítulos en árabe a partir de pistas de audio.
- Aplicaciones educativas de memorización (hifz): el modelo permite detectar errores o pausas en la recitación del estudiante y dar retroalimentación en tiempo real.
- Búsqueda sobre archivos de audio: indexación de grabaciones coránicas mediante transcripción previa para permitir búsquedas por texto.
- Despliegue en dispositivos con recursos limitados: Raspberry Pi, móviles Android/iOS o navegadores mediante whisper.cpp, sin necesidad de GPU ni conexión a internet.
- Evaluación comparativa de ASR en árabe clásico: uso como línea base ligera para experimentos de reconocimiento de voz en dominio religioso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en q8_0; el binario ocupa ~0,2 GB y Whisper base requiere poca memoria adicional para buffers de atención.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En caso de usar GPU, cualquier tarjeta con más de 1 GB de VRAM es suficiente (GTX 1050, RTX 3050, etc.).
- Cabe en cualquier GPU consumer y en dispositivos móviles o embebidos (Raspberry Pi 4/5, smartphones de gama media).
- Opciones de despliegue: whisper.cpp (formato nativo), bindings de whisper.cpp para Android/iOS, y conversión adicional a otros formatos si se requiere (no incluida en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; en CPU moderna, Whisper base q8_0 suele procesar audio más rápido que tiempo real, pero no hay mediciones publicadas para este artefacto concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| smabarathi/ahlussunnah-recite | ~74 M | ventana 30 s (Whisper base) | árabe (coránico) | Apache-2.0 | GGML q8_0 |
| tarteel-ai/whisper-base-ar-quran | ~74 M | ventana 30 s | árabe (coránico) | Apache-2.0 | safetensors / PyTorch |
| openai/whisper-base | ~74 M | ventana 30 s | multilingüe (99 idiomas) | MIT | PyTorch / GGML |
| tarteel-ai/whisper-small-ar-quran | ~244 M | ventana 30 s | árabe (coránico) | Apache-2.0 | PyTorch |

La diferencia principal frente al modelo base de Tarteel AI es el formato: este repositorio ofrece directamente el binario GGML q8_0 listo para whisper.cpp, mientras que el original requiere conversión. Frente a `openai/whisper-base`, el modelo de Tarteel está especializado en árabe coránico, lo que suele mejorar la precisión en ese dominio a costa de cobertura multilingüe. La variante small de Tarteel ofrece mayor capacidad a cambio de más memoria y cómputo.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en árabe coránico; su rendimiento fuera de ese dominio (árabe dialectal, otros idiomas, audio ruidoso) no está documentado y probablemente sea pobre.
- Riesgo de alucinación típico de Whisper en pasajes silenciosos o con ruido, donde puede generar texto inexistente.
- La cuantización q8_0 introduce una pérdida mínima pero no nula de precisión frente a los pesos originales en fp32/fp16; no se han publicado métricas comparativas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni validación externa del binario.
- Aunque la licencia es Apache-2.0 (permite uso comercial), el modelo base de Tarteel AI también es Apache-2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene verificar la licencia del modelo base en su repositorio original.
- El hash SHA-256 del binario está publicado, lo que permite verificar integridad, pero no hay firma ni proceso de release formal.
- No se documentan limitaciones de contexto más allá de la ventana estándar de 30 segundos de Whisper base; audios más largos requieren segmentación manual o mediante la herramienta de whisper.cpp.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/smabarathi/ahlussunnah-recite
- Modelo base: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- whisper.cpp (repositorio oficial): https://github.com/ggerganov/whisper.cpp
- OpenAI Whisper (arquitectura original): https://github.com/openai/whisper
