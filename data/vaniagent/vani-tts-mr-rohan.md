# VaniAgent/vani-tts-mr-rohan

## Resumen

Vani TTS — Marathi (Rohan) es un modelo de síntesis de voz (text-to-speech) en maratí, una voz masculina orientada a agentes de voz indios, centros de llamadas y telefonía. Lo desarrolla VaniAgent y se presenta como un modelo compacto de unos 240 MB con 6 capas, diseñado para inferencia en streaming sobre CPU sin necesidad de GPU.

Su propuesta técnica se centra en el despliegue de baja latencia en entornos de telefonía e IVR, con salida PCM de 24 kHz, 16 bits y mono, que se puede remuestrear a 8 kHz para telefonía. Se presenta como un modelo ajustado a partir de Thanushttk/pocket-tts-multilingual, con una huella reducida y un consumo de RAM bajo por proceso.

Es relevante ahora porque cubre un nicho poco atendido: TTS expresivo en maratí con requisitos de hardware mínimos y enfoque en flujos de verificación, pagos y atención al cliente. Sin embargo, hay una advertencia importante: el repositorio de Hugging Face aloja únicamente muestras de audio y no publica pesos, tokenizadores ni código de inferencia; el acceso a los pesos se gestiona a través de vaniagent.com.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en streaming de 6 capas (detalle arquitectonico no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; las muestras se generaron en CPU, FP32 |
| Idiomas soportados | marati (mr) |
| Licencia | cc-by-4.0 (acceso a pesos sujeto a condiciones comerciales en vaniagent.com) |
| Formato de pesos | no disponible (el repositorio no incluye pesos; tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

La model card describe un modelo de TTS en streaming de 6 capas y aproximadamente 240 MB de huella, diseñado para funcionar en tiempo real sobre 2 núcleos físicos de CPU. La salida es PCM mono de 24 kHz y 16 bits, pensada para poder remuestrearse a 8 kHz en telefonía e IVR. Se presenta como un ajuste fino de Thanushttk/pocket-tts-multilingual, pero no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO u otras optimizaciones.

El aspecto diferencial es la eficiencia: latencia inferior al tiempo real en CPU y bajo consumo de RAM por proceso. La evaluación de fidelidad se realizó sobre 8 frases reservadas, comparando la grabación original de estudio con el modelo en CPU y FP32, con una similitud de hablante (WavLM-SV) de 0,9649 y una duración relativa de 1,018x respecto al ritmo humano.

## Capacidades

- Generación de voz en maratí con cadencia conversacional natural y voz masculina.
- Síntesis en streaming de baja latencia sobre CPU, sin GPU.
- Salida PCM mono de 24 kHz y 16 bits, apta para remuestreo a telefonía de 8 kHz.
- Lectura de números y textos funcionales de verificación: OTP, importes, fechas y recordatorios.
- Diseño orientado a flujos de cliente: saludos, recordatorios de pago, confirmaciones y advertencias de seguridad.
- Huella compacta (aproximadamente 240 MB) con bajo consumo de RAM por proceso.
- No se documentan capacidades de cambio de voz, clonación, emoción configurable, tool calling, agentes ni otros idiomas distintos del maratí.

## Casos de uso

- Atención al cliente telefónica en maratí: el modelo genera respuestas habladas en streaming sobre CPU, lo que permite atender llamadas entrantes y salientes con latencia inferior al tiempo real sin infraestructura GPU.
- IVR y recordatorios de pago: reproduce avisos de cuotas y vencimientos con números y fechas claros, con una salida PCM que se puede adaptar directamente a los canales de telefonía de 8 kHz.
- Flujos de verificación y fintech: lee códigos OTP, advertencias de seguridad y mensajes de KYC con una dicción controlada, útil en procesos donde la claridad de los dígitos es crítica.
- Confirmaciones de citas y logística: genera mensajes de confirmación de citas, estados de pedidos y avisos de entrega, integrados en sistemas de notificación automatizada.
- Despliegue en el borde o en local: al funcionar en CPU con unos 240 MB de huella, encaja en servidores modestos, sucursales o dispositivos locales sin servidores GPU.
- Pruebas de concepto de voz regional: permite evaluar calidad y naturalidad en maratí mediante las muestras publicadas antes de negociar acceso a los pesos o a la API de streaming.

## Benchmarks y rendimiento

Los únicos datos disponibles son métricas de fidelidad respecto a la grabación original de estudio, evaluadas sobre 8 frases reservadas en CPU y FP32:

| Metrica | Grabacion original | Vani TTS (Rohan) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0,9649 | 96,5 % de coincidencia |
| NISQA-TTS (MOS / 5,0) | 4,396 | 4,084 | -0,312 (92,9 % del original) |
| NISQAv2 Coloration (/ 5,0) | 4,151 | 3,964 | -0,187 |
| Ritmo (ratio de duracion) | 1,000x | 1,018x | Aproximadamente 2 % del ritmo humano |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se presenta para funcionar en tiempo real sobre 2 núcleos físicos, sin GPU y con bajo consumo de RAM por proceso.
- Huella de almacenamiento y memoria: aproximadamente 240 MB.
- GPU: no requiere GPU; no se documenta soporte ni requisitos para GPU.
- Opciones de despliegue: acceso mediante API de streaming en tiempo real o paquete autoalojado para CPU a través de vaniagent.com. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son aplicables a un modelo de TTS.
- Latencia y throughput: la model card afirma streaming más rápido que el tiempo real en CPU, pero no se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Enfoque | Hardware | Idiomas | Licencia / disponibilidad |
|---|---|---|---|---|
| Vani TTS — Marathi (Rohan) | TTS en streaming, unos 240 MB, 6 capas | CPU, sin GPU | Marati | CC-BY-4.0 para las muestras; pesos solo vía vaniagent.com |
| Thanushttk/pocket-tts-multilingual | Modelo base multilingüe del que deriva | No disponible | Multilingüe | No disponible; es el modelo base declarado |
| Otras voces VaniAgent (hindi, tamil) | TTS en streaming en CPU para distintas lenguas indias | CPU, sin GPU | Hindi, tamil, entre otras | Mismo esquema de acceso vía vaniagent.com |

No se dispone de datos públicos de rendimiento de alternativas comparables en maratí para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los pesos no están publicados en Hugging Face: el repositorio contiene solo muestras de audio y una página de demostración. El acceso a pesos, API y licencia comercial requiere contactar con vaniagent.com.
- Aunque la licencia de las muestras es CC-BY-4.0, el uso comercial de la voz y de los pesos está sujeto a las condiciones de VaniAgent.
- Solo se admite el idioma maratí; no hay soporte documentado para otros idiomas ni para code-switching.
- No se especifican arquitectura detallada, número de parámetros, datos de entrenamiento ni cuantizaciones disponibles.
- Las métricas de calidad se basan en 8 frases reservadas, una muestra muy pequeña que no garantiza el comportamiento en dominios, acentos o ruido de canal diversos.
- El rendimiento en telefonía real (pérdida de paquetes, códecs, ruido) no está evaluado en la información disponible.
- No se documentan sesgos de voz ni variantes dialectales del maratí.
- Riesgo de error en la lectura de números y entidades en contextos de verificación: conviene validar en producción los mensajes con OTP e importes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-mr-rohan
- Sitio y plataforma de voz: https://vaniagent.com
- Modelo base: https://huggingface.co/Thanushttk/pocket-tts-multilingual
