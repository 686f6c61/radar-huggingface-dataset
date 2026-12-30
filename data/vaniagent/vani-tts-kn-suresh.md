# VaniAgent/vani-tts-kn-suresh

## Resumen
Vani TTS — Kannada (Suresh) es una voz sintética masculina de texto a voz (TTS) en canarés (kn), desarrollada por VaniAgent (vaniagent.com) y publicada en Hugging Face como escaparate de su plataforma de voces. Está orientada a agentes de voz indios en tiempo real, centros de llamadas telefónicas (telephony) y flujos de atención al cliente en canarés. Según el autor, el modelo es compacto (~240 MB) y de tipo streaming, diseñado para ejecutarse en CPU con cero GPU.

El modelo se presenta como un fine-tune del checkpoint Thanushttk/pocket-tts-multilingual, con una salida de audio de 24 kHz, PCM de 16 bits con signo y mono, apta para re-muestreo a 8 kHz en telefonía e IVR. El caso de uso declarado es la síntesis en tiempo real con latencia reducida sobre 2 núcleos físicos de CPU, sin coste de GPU. La ficha es relevante ahora por su licencia CC-BY-4.0 y la afirmación de uso comercial listo, aunque una parte importante de los pesos no está publicada de forma abierta.

Es importante señalar que el repositorio de Hugging Face aloja únicamente muestras de audio de reproducción (y una página demo.html); no contiene pesos, tokenizadores ni código de inferencia descargables. El propio autor indica que el acceso a los pesos, la API de streaming y el despliegue en CPU se solicita en vaniagent.com. Esta ficha documenta lo que está publicado en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor describe un modelo TTS de streaming de 6 capas; no detalla el tipo de arquitectura) |
| Parametros totales | No disponible (huella declarada de ~240 MB) |
| Parametros activos | No disponible (no es MoE según la información publicada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (las muestras se generan en CPU en FP32 según el autor) |
| Idiomas soportados | Canarés (kn) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible para descarga (el repo solo contiene muestras de audio; no hay safetensors ni GGUF publicados) |

Datos adicionales declarados por el autor: huella aproximada de ~240 MB, 6 capas, salida de audio 24 kHz, PCM 16-bit signed, mono, razones de streaming "más rápido que tiempo real" sobre 2 núcleos físicos de CPU, modelo base Thanushttk/pocket-tts-multilingual (fine-tune).

## Arquitectura y entrenamiento
La model card describe el modelo como un TTS de streaming compacto de unas 6 capas con una huella de ~240 MB, afinado a partir de Thanushttk/pocket-tts-multilingual. No se detalla la arquitectura interna (transformer, híbrida, flow-matching, codec acústico, etc.), ni la composición del dataset de entrenamiento, ni si hubo optimizaciones de RLHF/DPO o técnicas de decodificación especulativa similares, ni datos de duración de entrenamiento.

Sobre la evaluación, el autor aporta comparaciones en 8 frases held-out entre la grabación humana original en estudio y el modelo (CPU, FP32): similitud de hablante WavLM-SV 0.9610 (96,1 % de coincidencia), NISQA-TTS MOS 4,111 frente a 3,770 del original (+0,341), NISQAv2 Coloration 4,516 frente a 4,356 (+0,160) y una razón de duración (pacing) de 1,061x, dentro del ~6 % del ritmo humano. También se menciona una codificación de salida de 24 kHz, PCM 16-bit signed, mono, apta para re-muestreo a 8 kHz para llamadas telefónicas. El repositorio no incluye tokenizadores ni código de inferencia descargables.

## Capacidades
- Síntesis de voz (text-to-speech) en canarés con voz masculina (denominada Suresh).
- Salida de audio de 24 kHz, PCM de 16 bits con signo, mono, con tasa de muestreo adecuada para telefonía e IVR tras re-muestreo a 8 kHz.
- Streaming de audio en tiempo real declarado como "más rápido que tiempo real" sobre 2 núcleos físicos de CPU, sin GPU.
- Inferencia en CPU con huella de ~240 MB y bajo consumo de RAM por proceso del servidor, según el autor.
- Capacidades de voz para flujos conversacionales: avisos de OTP, recordatorios de pago/EMI, confirmaciones de citas y atención al cliente, tal como se ilustra en las muestras.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo solo sintetiza texto a voz).
- Capacidades multilingües: no, se declara únicamente canarés (kn).
- Capacidades especiales: no disponibles (no se declara clonación de voz, emoción, visión, audio a texto, ni modo thinking).

## Casos de uso
- Agentes de voz en canarés para atención al cliente: el modelo sintetiza respuestas en streaming con baja latencia sobre CPU, lo que permite mantener conversaciones de agente de voz realistas sin servidores con GPU. Adecuado porque declara streaming más rápido que tiempo real y salida telefónica de 24 kHz.
- Centros de llamadas e IVR: las muestras publicadas incluyen avisos de OTP, recordatorios de pago/EMI y confirmaciones de citas; la salida PCM 16-bit mono a 24 kHz puede re-muestrearse a 8 kHz para líneas telefónicas y sistemas IVR.
- Recordatorios automáticos de pagos y EMI en banca/fintech: el modelo produce avisos claros con cadencia conversacional en canarés, apto para recordatorios outbound y confirmaciones de transacciones.
- Flujos de verificación y KYC con avisos de OTP: la voz sintetiza números y advertencias de seguridad (grupo de muestras "OTP security") para pasos de verificación en canarés.
- Confirmaciones de cita y logística regional: se usaría para notificar horarios y estados de entrega por teléfono en canarés, con voz fija Suresh, manteniendo consistencia de marca.
- Despliegue on-premise/edge sin GPU: el modelo está pensado para ejecutarse en CPU con ~240 MB de huella y 2 núcleos, apto para entornos con restricciones de hardware o de presupuesto en regiones de la India.
- Prototipado de demos y evaluación de UX de voz: las muestras y demo.html permiten valorar la voz antes de contratar acceso a los pesos o la API de streaming.

## Benchmarks y rendimiento
El autor publica comparaciones sobre evaluación de voz (no hay MMLU, HumanEval, GSM8K ni benchmarks de texto, ya que es un modelo TTS):

| Metrica | Grabacion original en estudio | Vani TTS (Suresh) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0.9610 | 96,1 % de coincidencia |
| NISQA-TTS (MOS / 5.0) | 3.770 | 4.111 | +0.341 (109,0 % del original) |
| NISQAv2 Coloration (/ 5.0) | 4.356 | 4.516 | +0.160 |
| Pacing (razón de duración) | 1.000x | 1.061x | dentro de ~6 % del ritmo humano |

Evaluación realizada sobre 8 frases held-out, comparando la grabación original en estudio con el modelo sobre el mismo texto (CPU, FP32). No se han publicado resultados de benchmarks estandarizados adicionales en la información disponible. Cualquier cifra de latencia o throughput exacto (p. ej. RTF numérico) no aparece en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: 0 GB (diseñado para CPU sin GPU según el autor).
- Huella de modelo declarada: ~240 MB, con bajo consumo de RAM por proceso del servidor.
- CPU: el autor indica ejecución en 2 núcleos físicos de CPU con streaming más rápido que tiempo real; no se especifica modelo ni frecuencia.
- GPU recomendadas: no disponibles (no requiere GPU; no se publican recomendaciones).
- Cabida en GPU de consumo: no aplica/consume GPU según el autor, por lo que puede ejecutarse en cualquier máquina con 2 núcleos de CPU.
- Opciones de despliegue: paquete CPU autoalojado, API de streaming e integración de telefonía ofrecidos por vaniagent.com; no se publican detalles de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: streaming "más rápido que tiempo real" sobre 2 núcleos de CPU según el autor; sin cifras numéricas publicadas (p. ej. RTF exacto no disponible).

## Comparativa con modelos similares

| Modelo | Tipo | Huella | Idiomas | Licencia | Pesos públicos | Notas |
|---|---|---:|---|---|---|---|
| VaniAgent/vani-tts-kn-suresh | TTS streaming en CPU | ~240 MB, 6 capas | Canarés (kn) | CC-BY-4.0 | No (solo muestras) | Fine-tune de pocket-tts-multilingual; acceso vía vaniagent.com |
| Thanushttk/pocket-tts-multilingual | TTS modelo base | No disponible | Multilingüe (según nombre) | No disponible en la información dada | No verificado en la información disponible | Base del fine-tune; no se publican datos de rendimiento aquí |
| Otros VaniAgent (p. ej. vani-tts-hi-nivedita, vani-tts-hi-arjun, vani-tts-hi-charvi, vani-tts-hi-ananya, vani-tts-hi-kavya) | TTS streaming en CPU | No disponible | Hindi (hi) | No disponible en esta ficha | No (solo muestras, en principio) | Misma familia y enfoque de bajo coste en CPU; botón de comparativa directa no detallado |

No se dispone en la información proporcionada de modelos comparables de TTS en canarés con datos de parámetros, contexto o benchmarks equivalentes; por tanto, la comparación cuantitativa queda limitada a los datos anteriores.

## Limitaciones y advertencias
- Pesos no disponibles públicamente: el repositorio de Hugging Face aloja solo muestras de audio y demo.html; no hay safetensors, GGUF, tokenizadores ni código de inferencia descargables. El acceso real requiere contactar con vaniagent.com.
- Licencia CC-BY-4.0: aunque permite uso comercial con atribución, el autor indica que el acceso a los pesos, la licencia comercial de la voz y la integración con la API de streaming se gestionan en vaniagent.com; revise las condiciones efectivas del fabricante antes de producción.
- Solo canarés: el modelo declara únicamente kn; no hay evidencia de calidad en otros idiomas.
- Riesgo de artefactos de síntesis típicos de TTS: la model card no reporta tasas de error de pronunciación, problemas con números o nombres propios ni robustez con textos largos o fuera de dominio.
- Evaluación limitada: la comparación con la grabación humana se realizó sobre solo 8 frases held-out; las métricas son perceptuales (NISQA, WavLM-SV) y no cubren todas las condiciones de producción (ruido, latencia real, carga concurrente).
- Ausencia de especificaciones internas: no se publica arquitectura detallada, datos de entrenamiento, número de parámetros exacto ni longitud de contexto de entrada; la reproducibilidad técnica es baja.
- Voz de un único locutor ("Suresh"): no se documenta variabilidad de estilos, emociones ni control prosódico.
- Métricas de latencia y throughput sin cifras: "más rápido que tiempo real" sobre 2 núcleos de CPU no viene respaldado con un RTF numérico ni una prueba reproducible en el repositorio.
- Repositorio de 0.0 GB y sin descargas ni likes en el momento de la consulta: no hay señales de comunidad que permitan validar las afirmaciones del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-kn-suresh
- Sitio del autor / plataforma: https://vaniagent.com
- Modelo base: https://huggingface.co/Thanushttk/pocket-tts-multilingual
- Muestras de audio del repo: https://huggingface.co/VaniAgent/vani-tts-kn-suresh/resolve/main/samples/greeting_emi.wav (y las demás referenciadas en la model card: payment_confirm.wav, otp_security.wav, helpline_callback.wav, appointment_time.wav, short_ack.wav)
- Página de demo interactiva: https://huggingface.co/VaniAgent/vani-tts-kn-suresh/blob/main/demo.html
- Otras voces de la familia (referencias enlazadas en la model card): https://huggingface.co/VaniAgent/vani-tts-hi-nivedita, https://huggingface.co/VaniAgent/vani-tts-hi-charvi, https://huggingface.co/VaniAgent/vani-tts-hi-ananya, https://huggingface.co/VaniAgent/vani-tts-hi-arjun, https://huggingface.co/VaniAgent/vani-tts-hi-kavya
- Paper, repositorio de código y demos adicionales: no disponible en la información proporcionada.
