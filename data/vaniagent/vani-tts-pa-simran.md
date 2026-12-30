# VaniAgent/vani-tts-pa-simran

## Resumen

Vani TTS — Punjabi (Simran) es un modelo de síntesis de voz (text-to-speech) en punjabi (ਪੰਜਾਬੀ) con voz femenina, desarrollado por VaniAgent y presentado como una vista previa de investigación. Deriva mediante ajuste fino del modelo base `dheeyantra/pravega-pocket-tts` y está orientado a agentes de voz en tiempo real, centros de llamadas con IA y telefonía en la India. Su propuesta de valor es un modelo compacto de unos 240 MB con 6 capas que ejecuta streaming de audio en CPU con solo dos núcleos físicos, sin necesidad de GPU.

El problema que aborda es el coste de despliegue de TTS de baja latencia para idiomas regionales indios en entornos de telefonía e IVR, donde la infraestructura con GPU encarece la operación a gran escala. El modelo genera audio a 24 kHz, PCM de 16 bits con signo y mono, pensado para reescalado posterior a los 8 kHz de la telefonía. Una advertencia clave: el repositorio de Hugging Face aloja únicamente muestras de audio y una página de demostración; no incluye pesos, tokenizadores ni código de inferencia descargable, y el acceso se gestiona a través del sitio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en streaming de 6 capas; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible (huella del modelo de ~240 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; las muestras se generan en FP32 sobre CPU |
| Idiomas soportados | Punjabi (pa) |
| Licencia | other (Research Preview, base no comercial) |
| Formato de pesos | no disponible (el repositorio solo contiene archivos de audio y `demo.html`) |

## Arquitectura y entrenamiento

El modelo es un sistema TTS en streaming de 6 capas con una huella aproximada de 240 MB, diseñado para inferencia en CPU en tiempo real. La model card no detalla la arquitectura interna (si es autoregresiva, no autoregresiva o híbrida), ni el número de parámetros exacto, ni la composición del conjunto de datos de entrenamiento. Se sabe que parte de `dheeyantra/pravega-pocket-tts` mediante ajuste fino y que la voz resultante se evalúa frente a la grabación original de estudio en 8 frases que no formaron parte del entrenamiento.

La model card no informa de número de tokens de audio, horas de datos, procesos de RLHF/DPO ni innovaciones técnicas concretas. Las métricas publicadas se centran en fidelidad de la voz y calidad percibida, y no en detalles de entrenamiento.

## Capacidades

- Síntesis de voz en punjabi (ਪੰਜਾਬੀ) con voz femenina y cadencia conversacional.
- Streaming en tiempo real con latencia inferior al tiempo real en 2 núcleos físicos de CPU.
- Salida de audio a 24 kHz, PCM de 16 bits con signo, mono, apta para reescalado a telefonía de 8 kHz.
- Fidelidad alta de hablante: similitud de 0.9650 frente a la voz de estudio original en frases no vistas.
- Soporte de frases cortas y largas orientadas a atención al cliente: saludos, recordatorios de pago (EMI), advertencias de OTP, confirmaciones de cita y avisos de privacidad.
- No se indica soporte de control de emoción, ajuste de velocidad, estilos, clonación zero-shot ni otros parámetros de control.

## Casos de uso

- Atención al cliente telefónica en punjabi: el modelo puede gestionar turnos de conversación en IVR e inbound, con salida de 24 kHz reescalable a 8 kHz, lo que lo hace directamente integrable en flujos de telefonía y centros de llamadas.
- Avisos automáticos de pago y recordatorios de EMI: la cadencia natural y la fidelidad del hablante permiten mensajes cortos y repetitivos que usuarios finales perciben como humanas, con la ventaja de ejecutarse en CPU.
- Flujos de verificación y KYC con avisos de OTP: el modelo está entrenado con frases de advertencia de seguridad («no compartas este código»), ideales para sistemas fintech donde la claridad importa.
- Confirmaciones de citas y logística: los escenarios de muestra incluyen confirmaciones de cita y callbacks de entrega, aplicable a sistemas de reserva y seguimiento de envíos en regionales de la India.
- Despliegue en borde y on-premise: al ejecutarse en CPU con unos 240 MB de huella, es adecuado para instalaciones sin GPU en sucursales, servidores modestos o dispositivos con RAM limitada.
- Integración en agentes de voz multi-paso: al combinarse con un LLM y un orquestador de telefonía, el modelo puede actuar como capa de síntesis en flujos de varios turnos siempre que el resto del sistema gestione estado y contexto.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a la grabación original de estudio en 8 frases retenidas, generando en CPU y FP32:

| Metrica | Grabacion original | Vani TTS (Simran) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0.9650 | 96.5 % de coincidencia |
| NISQA-TTS (MOS / 5.0) | 4.644 | 4.405 | -0.239 (94.9 % del original) |
| NISQAv2 Coloration (/ 5.0) | 4.386 | 4.582 | +0.196 |
| Ritmo (ratio de duracion) | 1.000x | 0.984x | ~2 % respecto al humano |

No se han publicado resultados de benchmarks estandar de TTS (por ejemplo WER en ASR de vuelta, CER ni comparaciones con otros sistemas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU, con huella de disco/RAM de aproximadamente 240 MB.
- GPU recomendadas: no se indica ninguna; el despliegue objetivo es CPU con dos núcleos físicos.
- Cabe en GPU consumer: sí, en principio con una huella tan pequeña, aunque el fabricante promueve el despliegue en CPU y no especifica requisitos de GPU.
- Opciones de despliegue: paquete autoalojado en CPU y API en streaming a través de vaniagent.com; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: se afirma streaming más rápido que el tiempo real en 2 núcleos físicos de CPU y salida de 24 kHz, sin cifras concretas de RTF, milisegundos hasta el primer audio ni throughput por servidor.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / salida | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vani TTS — Punjabi (Simran) | ~240 MB, 6 capas | 24 kHz, PCM 16-bit mono | pa | other (research preview, no comercial) | Muestras en HF; pesos bajo solicitud |
| dheeyantra/pravega-pocket-tts | no disponible en la informacion | no disponible | no disponible | no disponible | Modelo base citado, no detallado |
| Otras voces de VaniAgent (hindi, etc.) | ~240 MB, 6 capas (misma familia) | 24 kHz, PCM mono | hi y otras regionales | other | Repositorios de muestras en HF |

No se dispone de otros modelos comparables de TTS en punjabi con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio solo con muestras: no se publican pesos, tokenizadores ni código de inferencia; el acceso se obtiene a través del sitio del autor.
- Licencia no comercial: la base upstream es un research preview y el uso comercial requiere acuerdo con VaniAgent.
- Cubre únicamente punjabi; no hay evidencia de soporte para otros idiomas ni de mezcla de inglés y punjabi.
- La evaluación se basa en 8 frases de referencia y métricas de similitud y calidad percibida; no hay evaluación de inteligibilidad mediante ASR de vuelta ni de robustez en textos largos, números complejos o nombres propios.
- No se documentan controles de emociones, velocidad ni estilos, ni capacidad de clonación de voz; la voz está fijada a «Simran».
- Riesgo de comportamiento no probado en entornos de producción: sin datos de latencia en hardware concreto ni de estabilidad en sesiones prolongadas.
- Cuando se invoca como capa de voz de agentes, la corrección de contenido recae en el resto del sistema; conviene usar entradas cortas y monitorizar la salida por voz para detectar errores de pronunciación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-pa-simran
- Sitio del autor y acceso a pesos/API: https://vaniagent.com
- Modelo base: https://huggingface.co/dheeyantra/pravega-pocket-tts
- Otras voces de la familia hindi (enlaces citados en la model card): https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
- Muestras de audio y `demo.html`: disponibles en el propio repositorio de Hugging Face.
