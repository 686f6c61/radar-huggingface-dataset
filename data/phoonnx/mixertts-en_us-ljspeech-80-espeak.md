# Phoonnx/mixertts-en_us-ljspeech-80-espeak

## Resumen

MixerTTS en_us ljspeech 80 espeak es un modelo de síntesis de voz (text-to-speech) en inglés estadounidense, empaquetado por Phoonnx a partir de la implementación MixerTTS de nipponjo (repositorio `mixer-tts-pytorch`). El modelo transforma fonemas IPA procedentes de espeak-ng en un espectrograma mel, que posteriormente se convierte en audio mediante el vocoder BSC-LT/vocos-mel-22khz. Está pensado para su uso dentro de la librería ONNX de Phoonnx y su integración con el asistente OVOS.

El modelo se distribuye en formato ONNX y su pipeline declarado es `text-to-speech`. El identificador interno de la voz es `nipponjo/mixer-tts-ljspeech-80`, y el modelo se entrenó sobre el corpus LJSpeech, un conjunto de lectura de una única hablante femenina en inglés. El paquete incluye únicamente el modelo acústico; el vocoder se descarga por separado de forma automática.

Su relevancia es acotada: se trata de un empaquetado de conveniencia para el ecosistema Phoonnx/OVOS más que de un modelo nuevo. No hay métricas publicadas, el número de descargas es bajo (181) y la licencia no está registrada, por lo que su uso en producción requiere verificar primero la licencia del proyecto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixerTTS (modelo acústico generador de espectrograma mel) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Vocoder | BSC-LT/vocos-mel-22khz (Apache-2.0) |
| Frecuencia de muestreo de salida | 22 kHz (según el vocoder) |
| Dataset de entrenamiento | LJSpeech |
| Librería | phoonnx |
| Tamaño del repositorio | 0.0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

MixerTTS es una arquitectura de síntesis de voz basada en mezcla de expertos (mixer) aplicada a la generación de espectrogramas mel, según la implementación de referencia de nipponjo en PyTorch. El modelo aquí publicado es la conversión a ONNX de esa implementación, empaquetada para la librería Phoonnx. El modelo acústico no genera audio directamente: produce un espectrograma mel que el vocoder BSC-LT/vocos-mel-22khz (licencia Apache-2.0) convierte en forma de onda a 22 kHz.

El entrenamiento se realizó sobre LJSpeech, un corpus de lectura en inglés estadounidense con una única hablante. No se dispone de información sobre el número de tokens, la composición exacta del dataset, el uso de RLHF/DPO ni otras innovaciones técnicas. La entrada del modelo son fonemas IPA generados por espeak-ng (o por el port espyak, con posibles divergencias fonéticas), normalizados por la librería scriptconv de Phoonnx.

## Capacidades

- Síntesis de voz en inglés estadounidense a partir de texto escrito.
- Conversión de texto a fonemas IPA mediante espeak-ng (o espyak) y normalización con scriptconv.
- Generación de espectrogramas mel y conversión a audio WAV a 22 kHz mediante el vocoder Vocos.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Uso programático en Python mediante `TTSModelManager` de la librería phoonnx.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.
- Capacidad multilingüe: únicamente inglés estadounidense.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS en `mycroft.conf`, permitiendo sintetizar respuestas del asistente sin depender de servicios en la nube.
- Síntesis de voz offline en aplicaciones de escritorio: al ejecutarse en ONNX y no requerir GPU dedicada, puede incorporarse en aplicaciones Python que necesiten leer texto en inglés sin conexión.
- Lectura de notificaciones y avisos del sistema: la voz de una única hablante femenina es adecuada para mensajes cortos y repetitivos en inglés.
- Generación de audiolibros o contenido de lectura: el corpus LJSpeech (lectura de libros) hace que el modelo sea razonable para narración de texto en inglés estadounidense.
- Pruebas de accesibilidad: conversión de texto a voz para prototipos de lectores de pantalla o interfaces accesibles en inglés.
- Integración en pipelines de CI/CD de voz: al ser un paquete ONNX pequeño, se puede usar para generar audio de prueba en tests automatizados de sistemas de voz.
- Investigación y comparación de arquitecturas TTS: sirve como referencia reproducible de MixerTTS frente a otros modelos del mismo tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo TTS pequeño en ONNX, es probable que quepa en CPU y en GPUs de gama baja, pero no hay datos confirmados.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No hay datos confirmados; el tamaño del repositorio (0.0 GB) sugiere un modelo ligero.
- Opciones de despliegue: librería phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS y ejecución ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MixerTTS en_us ljspeech 80 espeak (este modelo) | MixerTTS + Vocos | en-US | ONNX | other (sin registrar) | Hugging Face, 181 descargas |
| Otros modelos MixerTTS de la colección Phoonnx | MixerTTS | según voz | ONNX | other | Colección MixerTTS en Hugging Face |
| Modelos TTS de referencia (p. ej. Piper, Coqui) | VITS / otros | multilingüe | ONNX / otros | variable | no disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explícitamente que no hay licencia registrada y recomienda comprobar la licencia del proyecto upstream antes de usarlo. Riesgo legal para uso comercial.
- Una única hablante: el modelo está entrenado sobre LJSpeech, por lo que solo reproduce una voz femenina concreta; no hay control de hablante.
- Solo inglés estadounidense: no soporta otros idiomas ni acentos.
- Dependencia de espeak-ng: sin espeak-ng instalado, se usa el port espyak, cuyos fonemas pueden diferir y provocar errores de pronunciación.
- Riesgo de alucinación acústica: como todo modelo TTS, puede producir pronunciaciones incorrectas o artefactos en palabras fuera del dominio de entrenamiento.
- Sin benchmarks publicados: no hay métricas objetivas de calidad (MOS, WER) que permitan evaluar su rendimiento.
- Ecosistema limitado: su uso está ligado a la librería phoonnx y a OVOS; fuera de ese ecosistema requiere trabajo adicional de integración.
- Fecha de creación futura en los metadatos (2026): conviene verificar la autenticidad y el mantenimiento del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/mixertts-en_us-ljspeech-80-espeak
- Repositorio upstream MixerTTS: https://github.com/nipponjo/mixer-tts-pytorch
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder BSC-LT/vocos-mel-22khz: https://huggingface.co/BSC-LT/vocos-mel-22khz
- Colección MixerTTS de Phoonnx: https://huggingface.co/collections/Phoonnx/mixertts-6af8ea927256661d4786e3a8
