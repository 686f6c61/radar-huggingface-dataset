# VaniAgent/vani-tts-bn-souvik

## Resumen
Vani TTS — Bengali (Souvik) es un modelo de síntesis de voz (text-to-speech) en bengalí con voz masculina, desarrollado por VaniAgent como una vista previa de investigación orientada a agentes de voz, centros de llamadas automatizados y telefonía en India. Se presenta como un fine-tune de `dheeyantra/pravega-pocket-tts`, con una arquitectura de streaming de 6 capas y un tamaño aproximado de 240 MB, diseñada para ejecutarse en CPU sin necesidad de GPU.

Su relevancia radica en la combinación de baja latencia y un consumo reducido de recursos: según la model card, es capaz de sintetizar voz en tiempo real en 2 núcleos físicos de CPU, con una salida de 24 kHz, 16 bits PCM mono, compatible con el downsampling a 8 kHz propio de la telefonía y los sistemas IVR. El modelo prioriza la similitud con una voz de estudio original, reportada en 0,9666 con WavLM-SV sobre oraciones no vistas.

El repositorio de Hugging Face únicamente aloja muestras de audio y una página de demostración; no incluye pesos, tokenizadores ni código de inferencia descargable. El acceso a los pesos requiere solicitud a través del sitio del desarrollador, y la licencia del modelo base es de solo investigación y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de streaming con 6 capas (detalles internos no disponibles) |
| Parametros totales | No disponible; huella de ~240 MB |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la demo se genero en CPU con FP32 |
| Idiomas soportados | Bengalí (bn) |
| Licencia | Other (base de solo investigacion, no comercial: `dheeyantra/pravega-pocket-tts`) |
| Formato de pesos | No disponible (el repositorio no aloja pesos) |

## Arquitectura y entrenamiento
El modelo es un fine-tune del modelo base `dheeyantra/pravega-pocket-tts`, descrito como un modelo de TTS de streaming de 6 capas y aproximadamente 240 MB. La model card no detalla la arquitectura interna (tipo de encoder/decoder, mecanismo de atención o modelo acústico), el número de tokens de entrenamiento ni la composición del dataset.

Tampoco se documenta si el entrenamiento incluyó técnicas de optimización como RLHF o DPO, ni qué datos concretos de voz bengalí se emplearon. La única información cuantitativa de evaluación disponible es una comparación frente a grabaciones de estudio originales sobre 8 oraciones retenidas, con métricas de similitud de hablante (WavLM-SV), calidad percibida (NISQA-TTS y NISQAv2) y ratio de duración (pacing). El modelo se distribuye como vista previa de investigación y no se publican los pesos.

## Capacidades
- Síntesis de voz en bengalí con voz masculina, con marcado carácter conversacional.
- Streaming de audio en tiempo real con salida de 24 kHz, 16 bits PCM mono; compatible con remuestreo a 8 kHz para telefonía e IVR.
- Inferencia en CPU sin GPU, con un coste de memoria reducido (huella de ~240 MB).
- Similitud de hablante elevada frente a la grabación de estudio original (0,9666 con WavLM-SV sobre oraciones no vistas).
- Idonea para locuciones cortas y transaccionales: saludos, recordatorios de pago, advertencias de OTP, confirmaciones de citas y respuestas de reconocimiento breve.
- Soporte de integración mediante API de streaming y despliegue autohospedado en CPU (según el desarrollador).
- No se documentan capacidades de clonación de voz, control de emociones, ni soporte multilingüe mas allá del bengalí.

## Casos de uso
- Centro de llamadas automatizado en bengalí: el modelo sintetiza respuestas en tiempo real en CPU, lo que permite gestionar llamadas entrantes y salientes sin infraestructura de GPU. Su latencia y su salida de 24 kHz pensada para telefonía lo hacen adecuado para flujos de soporte al cliente.
- Avisos de vencimiento de EMI y recordatorios de pago: la voz puede generar mensajes transaccionales breves (importe, fecha de vencimiento) con una cadencia natural, como muestran los ejemplos de la model card.
- Flujos de verificación y seguridad en fintech: lectura de códigos OTP y advertencias de no compartirlos, con una articulación clara de dígitos y frases de seguridad.
- IVR y confirmación de citas o pedidos: síntesis de confirmaciones de hora, fecha y estado de entregas, integrable en sistemas de telefonía y mensajería de voz.
- Despliegue en el borde (edge) y en servidores de bajo coste: al ejecutarse en 2 núcleos de CPU, permite instalar TTS regional en entornos con recursos limitados o sin GPU.
- Integración con agentes de voz y asistentes conversacionales: la salida en streaming y el tamaño reducido facilitan la incorporación del modelo en pipelines de agentes que combinan reconocimiento de voz, un LLM y síntesis de voz.

## Benchmarks y rendimiento
La model card incluye una comparación frente a la grabación de estudio original sobre 8 oraciones retenidas, en CPU y FP32:

| Metrica | Grabacion original | Vani TTS (Souvik) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0,9666 | 96,7 % de coincidencia |
| NISQA-TTS (MOS / 5,0) | 4,295 | 3,701 | -0,594 (86,2 % del original) |
| NISQAv2 Coloracion (/ 5,0) | 4,322 | 4,133 | -0,189 vs. original |
| Pacing (ratio de duracion) | 1,000x | 1,072x | Dentro de ~7 % del ritmo humano |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- Inferencia en CPU sin GPU: el modelo está diseñado para funcionar en 2 núcleos físicos de CPU con un consumo de memoria reducido (huella de ~240 MB).
- No requiere VRAM, por lo que cabe en cualquier máquina de escritorio o servidor sin aceleración gráfica.
- Opciones de despliegue: API de streaming y paquete autohospedado en CPU ofrecidos por el desarrollador; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (el modelo no publica pesos en el repositorio).
- Latencia y throughput: la model card afirma streaming en tiempo real (faster-than-real-time) en 2 núcleos de CPU, pero no se proporcionan cifras exactas de latencia o throughput.
- Salida de audio: 24 kHz, 16 bits PCM mono, con remuestreo a 8 kHz para telefonía e IVR.

## Comparativa con modelos similares
No se dispone de datos sobre modelos comparables en la información proporcionada. El propio desarrollador lista otras voces de su familia (por ejemplo, `vani-tts-hi-nivedita`, `vani-tts-hi-charvi`, `vani-tts-hi-ananya`, `vani-tts-hi-arjun` y `vani-tts-hi-kavya`), pero corresponden a hindi y no se ofrecen métricas comparativas con este modelo.

## Limitaciones y advertencias
- El repositorio de Hugging Face no contiene pesos, tokenizadores ni código de inferencia; solo muestras de audio y una página de demostración. El acceso a los pesos y a la API debe solicitarse al desarrollador.
- La licencia del modelo base (`dheeyantra/pravega-pocket-tts`) es de solo investigación y no comercial; no se permite uso comercial sin acuerdo con VaniAgent.
- El modelo está etiquetado como "research preview", por lo que puede cambiar o retirarse.
- Solo se evalúa en bengalí y con voz masculina; no se documenta soporte para otros idiomas ni otras voces.
- Las métricas de calidad se basan en 8 oraciones retenidas; el tamaño de la evaluación es reducido y no se aportan pruebas de robustez en dominios o acentos diversos.
- No se detallan sesgos, riesgos de alucinación (en TTS, errores de pronunciación o entonación) ni limitaciones de contexto, porque no se documentan en la información disponible.
- La comparación con la grabación original muestra una caída de 0,594 puntos en NISQA-TTS frente al original; la calidad percibida es inferior a la de la voz de estudio.
- No se especifican requisitos de licencia para producción ni garantías de disponibilidad del servicio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-bn-souvik
- Modelo base: https://huggingface.co/dheeyantra/pravega-pocket-tts
- Sitio del desarrollador: https://vaniagent.com
- Otras voces en hindi: https://huggingface.co/VaniAgent/vani-tts-hi-nivedita, https://huggingface.co/VaniAgent/vani-tts-hi-charvi, https://huggingface.co/VaniAgent/vani-tts-hi-ananya, https://huggingface.co/VaniAgent/vani-tts-hi-arjun, https://huggingface.co/VaniAgent/vani-tts-hi-kavya
- Demos de audio (en el repositorio): https://huggingface.co/VaniAgent/vani-tts-bn-souvik/resolve/main/samples/greeting_emi.wav, https://huggingface.co/VaniAgent/vani-tts-bn-souvik/resolve/main/samples/payment_confirm.wav, https://huggingface.co/VaniAgent/vani-tts-bn-souvik/resolve/main/samples/otp_security.wav, https://huggingface.co/VaniAgent/vani-tts-bn-souvik/resolve/main/samples/helpline_callback.wav, https://huggingface.co/VaniAgent/vani-tts-bn-souvik/resolve/main/samples/appointment_time.wav, https://huggingface.co/VaniAgent/vani-tts-bn-souvik/resolve/main/samples/short_ack.wav
