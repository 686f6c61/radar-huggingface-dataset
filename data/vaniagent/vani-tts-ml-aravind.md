# VaniAgent/vani-tts-ml-aravind

## Resumen

Vani TTS — Malayalam (Aravind) es un modelo de síntesis de voz (text-to-speech) en malayalam, con voz masculina, desarrollado por VaniAgent. Se presenta como una alternativa de baja latencia orientada a agentes de voz indios, centros de llamadas automatizados y telefonía (IVR), con la particularidad de ejecutarse en CPU sin GPU. Según la model card, el modelo tiene un tamano aproximado de 240 MB y 6 capas, con una arquitectura de TTS en streaming.

El modelo se deriva por ajuste fino del checkpoint Thanushttk/pocket-tts-multilingual. La propuesta de valor es la combinacion de un tamano reducido, inferencia faster-than-real-time sobre 2 nucleos fisicos de CPU y salida de audio de 24 kHz, 16 bits, PCM mono, lista para remuestreo a 8 kHz en flujos telefonicos. Incluye ademas muestras de audio de demostracion y metricas de fidelidad frente a una grabacion de estudio original.

Es relevante ahora porque cubre un nicho poco atendido: TTS de calidad razonable para idiomas regionales indios (malayalam) en entornos sin GPU. Sin embargo, el repositorio de Hugging Face no distribuye pesos ni codigo de inferencia: solo contiene muestras de audio, y el acceso a los pesos, a la API en streaming y a las licencias comerciales se gestiona a traves del sitio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en streaming de 6 capas (no se detalla el tipo exacto de bloque) |
| Parametros totales | no disponible (tamano del modelo indicado como ~240 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (las muestras se generaron en CPU, FP32) |
| Idiomas soportados | malayalam (ml) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (el repositorio no publica pesos) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo TTS en streaming de 6 capas, con un tamano aproximado de 240 MB, derivado por ajuste fino (finetune) del modelo base Thanushttk/pocket-tts-multilingual. El modelo se describe como disenado para inferencia en tiempo real sobre CPU con 2 nucleos fisicos y sin coste de GPU (`zero GPU cost`). La salida de audio es de 24 kHz, PCM con signo de 16 bits y mono, adecuada para su posterior remuestreo a 8 kHz en telefonía.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del conjunto de datos, ni si se emplearon tecnicas como RLHF, DPO o similares. Tampoco se describe una innovacion arquitectonica concreta mas alla del enfoque de streaming en CPU. La fidelidad frente a la grabacion de estudio original se evalua con metricas de similitud de hablante (WavLM-SV) y calidad percibida (NISQA-TTS y NISQAv2), lo que sugiere un proceso de ajuste contra una voz de estudio concreta.

## Capacidades

- Síntesis de voz en malayalam con voz masculina, descrita como "expresiva" y de cadencia conversacional natural.
- Generacion de audio en streaming de baja latencia, pensada para agentes de voz en tiempo real.
- Inferencia en CPU sobre 2 nucleos fisicos, sin GPU, con un footprint de ~240 MB y bajo consumo de RAM por proceso.
- Salida de 24 kHz, 16 bits PCM mono, compatible con remuestreo a 8 kHz para telefonía e IVR.
- Metricas publicadas de fidelidad frente a la voz de estudio original (WavLM-SV 0.9675; NISQA-TTS 4.024 frente a 4.030).
- No se indica soporte de tool calling, vision, audio de entrada, ni modos de razonamiento especiales.

## Casos de uso

- Atencion al cliente automatizada en malayalam: el modelo puede generar respuestas habladas para agentes de voz, con baja latencia en CPU y salida de 24 kHz, integrándose en centralitas que remuestrean a 8 kHz.
- Recordatorios de pagos y cuotas (EMI): la cadencia conversacional y el soporte de idioma regional permiten emitir recordatorios automaticos de importes y fechas, como en las muestras del propio autor.
- Confirmaciones de pago y avisos de OTP: el modelo puede locutar numeros y advertencias de seguridad de forma clara, adecuado para flujos de verificacion y KYC.
- Confirmacion de citas y logistica: la sintesis en malayalam permite comunicar horarios, direcciones y estados de envio en centralitas y notificaciones.
- IVR y telefonía automatica: la salida en PCM mono de 16 bits y 24 kHz permite remuestrear a 8 kHz para integracion en flujos telefonicos y sistemas de respuesta interactiva.
- Despliegue en edge y on-premise: el bajo consumo (2 nucleos CPU, ~240 MB) lo hace viable en entornos sin GPU, como servidores economicos, sucursales o equipos locales.
- Prototipado de agentes de voz regionales: el modelo sirve como componente de sintesis para pruebas de agentes conversacionales en malayalam sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo TTS. La model card sí publica métricas de fidelidad automática frente a una grabación de estudio original:

| Metrica | Grabacion original | Vani TTS (Aravind) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0.9675 | ~96.8% de coincidencia |
| NISQA-TTS (MOS / 5.0) | 4.030 | 4.024 | -0.006 (99.9% del original) |
| NISQAv2 Coloration (/ 5.0) | 4.411 | 4.480 | +0.069 |
| Ritmo (ratio de duracion) | 1.000x | 1.159x | ~16% mas lento |

## Requisitos de hardware

- Inferencia en CPU: disenado para ejecutarse en 2 nucleos fisicos, sin GPU, con un footprint de ~240 MB y bajo consumo de RAM por proceso.
- GPU recomendadas: no aplica; el modelo no requiere GPU (la inferencia se describe como `zero GPU cost`).
- Cabida en consumer GPU: si, aunque esta optimizado para CPU; no se publican requisitos de VRAM.
- Opciones de despliegue: el repositorio no incluye pesos ni codigo de inferencia; el acceso a los pesos y a la API en streaming se gestiona a traves de vaniagent.com. No se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: se indica diseno para streaming faster-than-real-time en 2 nucleos CPU; no se publican cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base Thanushttk/pocket-tts-multilingual es el punto de partida del ajuste fino, pero no se incluyen cifras comparativas de rendimiento. Otras voces del mismo autor (por ejemplo, variantes en hindi como Nivedita, Charvi, Ananya, Arjun o Kavya) se listan en la model card como parte de la suite, pero sin datos que permitan una comparativa técnica.

## Limitaciones y advertencias

- El repositorio de Hugging Face solo contiene muestras de audio; no publica pesos, tokenizadores ni codigo de inferencia. El acceso a los pesos y al uso comercial se realiza a traves de vaniagent.com, por lo que la licencia CC-BY-4.0 del repositorio no implica disponibilidad directa de los pesos.
- El modelo esta limitado al idioma malayalam (ml); no se indica soporte multilingue.
- No se informa de sesgos del modelo ni de comportamiento en dominios fuera de los casos de uso previstos.
- Como todo sistema TTS, puede presentar errores de pronunciacion en nombres propios, numeros o abreviaturas no vistas durante el ajuste; no se documenta una evaluacion especifica de robustez.
- Las metricas de calidad publicadas (WavLM-SV, NISQA) provienen de 8 frases de evaluacion, una muestra pequena; no se especifican intervalos de confianza.
- No se documentan restricciones de licencia adicionales mas alla de CC-BY-4.0, pero el acceso comercial esta gestionado por el autor; conviene verificar las condiciones en vaniagent.com antes de producción.
- No se detalla la arquitectura interna (tipo de bloque, mecanismo de atencion, vocoder) ni el proceso de entrenamiento, lo que limita la evaluacion técnica en profundidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-ml-aravind
- Modelo base: https://huggingface.co/Thanushttk/pocket-tts-multilingual
- Sitio del autor: https://vaniagent.com
- Muestras de audio (greeting EMI): https://huggingface.co/VaniAgent/vani-tts-ml-aravind/resolve/main/samples/greeting_emi.wav
- Muestras de audio (confirmacion de pago): https://huggingface.co/VaniAgent/vani-tts-ml-aravind/resolve/main/samples/payment_confirm.wav
- Muestras de audio (advertencia OTP): https://huggingface.co/VaniAgent/vani-tts-ml-aravind/resolve/main/samples/otp_security.wav
- Muestras de audio (helpline): https://huggingface.co/VaniAgent/vani-tts-ml-aravind/resolve/main/samples/helpline_callback.wav
- Muestras de audio (cita): https://huggingface.co/VaniAgent/vani-tts-ml-aravind/resolve/main/samples/appointment_time.wav
- Muestras de audio (acuse breve): https://huggingface.co/VaniAgent/vani-tts-ml-aravind/resolve/main/samples/short_ack.wav
- Voces en hindi (Nivedita): https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
- Voces en hindi (Charvi): https://huggingface.co/VaniAgent/vani-tts-hi-charvi
- Voces en hindi (Ananya): https://huggingface.co/VaniAgent/vani-tts-hi-ananya
- Voces en hindi (Arjun): https://huggingface.co/VaniAgent/vani-tts-hi-arjun
- Voces en hindi (Kavya): la URL aparece truncada en la model card; no disponible
