# VaniAgent/vani-tts-te-ravi

## Resumen

Vani TTS — Telugu (Ravi) es un modelo de síntesis de voz (text-to-speech) en telugu (తెలుగు) con voz masculina, desarrollado por VaniAgent y orientado a agentes de voz en tiempo real, centros de llamadas con IA y telefonía. Deriva mediante ajuste fino del modelo base Thanushttk/pocket-tts-multilingual y se presenta como un modelo compacto de aproximadamente 240 MB con arquitectura de 6 capas y capacidad de streaming, diseñado para ejecutarse íntegramente en CPU sin GPU.

Su relevancia actual radica en la combinación de latencia baja sobre CPU (el autor afirma que funciona más rápido que el tiempo real con 2 núcleos físicos), salida de audio a 24 kHz en PCM de 16 bits firmado y mono, y una huella de memoria reducida por proceso, lo que abarata el despliegue de TTS regional en entornos de telefonía y atención al cliente. No obstante, el repositorio de Hugging Face únicamente aloja muestras de audio y material de demostración: no se publican pesos, tokenizadores ni código de inferencia descargables, y el acceso a los pesos se gestiona a través del sitio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en streaming de 6 capas (detalle del bloque no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (las muestras se generaron en FP32) |
| Idiomas soportados | telugu (te) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (el repositorio solo contiene muestras de audio; tamano del repo: 0.0 GB) |

Otras especificaciones indicadas por el autor: huella aproximada de 240 MB, salida de audio a 24 kHz, 16 bits PCM firmado, mono, compatible con remuestreo a 8 kHz para llamadas telefónicas e IVR, y ejecución en CPU con 2 núcleos físicos.

## Arquitectura y entrenamiento

El autor describe el modelo como un TTS de streaming de 6 capas y aproximadamente 240 MB, derivado por ajuste fino del modelo base Thanushttk/pocket-tts-multilingual. No se detalla en la información disponible el tipo exacto de bloque (transformer, convolucional o híbrido), el mecanismo de síntesis (acústico, vocoder o extremo a extremo), el número de parámetros, la composición del dataset de entrenamiento ni si se emplearon técnicas de alineamiento, RLHF o DPO.

La única evaluación publicada se centra en la fidelidad frente a la grabación original de estudio en 8 frases reservadas: similitud de hablante de 0,9737 con WavLM-SV, NISQA-TTS de 4,241 frente a 4,550 del original, NISQAv2 de coloración de 4,453 frente a 4,107 y una relación de duración de 0,980x respecto al ritmo humano. Estas métricas se obtuvieron en CPU y FP32.

## Capacidades

- Síntesis de voz en telugu con voz masculina, con cadencia conversacional orientada a atención al cliente.
- Generación de audio en streaming con latencia baja sobre CPU (el autor indica速度 superior al tiempo real con 2 núcleos físicos).
- Salida de audio a 24 kHz, 16 bits PCM firmado y mono, apta para remuestreo a 8 kHz en telefonía e IVR.
- Huella reducida (aproximadamente 240 MB) y bajo consumo de RAM por proceso de servidor.
- Escenarios de locución cubiertos en las muestras: saludos y recordatorios de pago, confirmaciones de pago, avisos de seguridad con códigos OTP, mensajes de línea de ayuda, confirmaciones de cita y respuestas breves de acuse.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni otros idiomas distintos del telugu.

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo genera respuestas habladas en telugu dentro de un agente de voz, con salida PCM mono a 24 kHz remuestreable a 8 kHz para la red telefónica y ejecución en CPU que evita el coste de GPU por canal.
- Recordatorios de pago y cuotas (EMI): locución de mensajes cortos con cifras y fechas, un escenario presente en las muestras del autor, adecuado para campañas salientes masivas donde el coste por minuto es determinante.
- Avisos de verificación y seguridad (OTP, KYC): lectura clara de códigos numéricos y advertencias de no compartirlos, con el ritmo controlado (0,980x respecto al humano) que facilita la comprensión en llamadas.
- IVR y líneas de ayuda: mensajes de menú, derivaciones y callbacks generados dinámicamente en lugar de locuciones pregrabadas, lo que permite personalizar nombres, importes y horarios.
- Confirmación de citas y logística: notificaciones de entregas, reprogramaciones y confirmaciones de cita con hora y lugar, integrables en flujos de CRM o mensajería con conversión a voz.
- Despliegue en edge o entornos sin GPU: instalaciones on-premise en servidores modestos o dispositivos con CPU de 2 núcleos para administraciones públicas o empresas regionales que necesitan TTS en telugu sin infraestructura acelerada.

## Benchmarks y rendimiento

Evaluación de fidelidad frente a la grabación original de estudio en 8 frases reservadas (CPU, FP32):

| Metrica | Grabacion original | Vani TTS (Ravi) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0,9737 | 97,4 % de coincidencia |
| NISQA-TTS (MOS / 5,0) | 4,550 | 4,241 | -0,309 (93,2 % del original) |
| NISQAv2 coloracion (/ 5,0) | 4,107 | 4,453 | +0,346 |
| Ritmo (ratio de duracion) | 1,000x | 0,980x | dentro del 2 % del ritmo humano |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con otros sistemas TTS en telugu.

## Requisitos de hardware

- Inferencia en CPU: el autor indica ejecución más rápida que el tiempo real con 2 núcleos físicos y sin GPU; la huella del modelo es de aproximadamente 240 MB.
- VRAM: no aplica en el modo documentado (CPU); no se indica requisito de GPU.
- GPU recomendadas: no disponibles; el modelo está diseñado explícitamente para funcionar sin GPU.
- Cabe en hardware consumer: sí, en CPU de propósito general; no se especifican modelos de GPU compatibles.
- Opciones de despliegue: el autor ofrece un paquete autocontenido para CPU y una API de streaming en vaniagent.com; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos descargables en Hugging Face.
- Latencia y throughput: no se publican cifras numéricas; solo la afirmación cualitativa de streaming más rápido que el tiempo real en 2 núcleos.

## Comparativa con modelos similares

| Modelo | Idioma | Tamano | Ejecucion | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| Vani TTS — Telugu (Ravi) | Telugu (te) | ~240 MB, 6 capas | CPU, streaming | CC-BY-4.0 | No en Hugging Face (via vaniagent.com) |
| Thanushttk/pocket-tts-multilingual (modelo base) | Multilingue | no disponible | no disponible | no disponible | No disponible en la informacion |
| Otras voces VaniAgent (hindi, tamil) | Hindi, tamil | ~240 MB (familia) | CPU, streaming | CC-BY-4.0 | No en Hugging Face (via vaniagent.com) |
| Alternativas TTS en telugu de otros autores | Telugu | no disponible | no disponible | no disponible | No disponible en la informacion |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face solo contiene muestras de audio y una pagina de demostracion; no hay pesos, tokenizador ni codigo de inferencia descargables. El uso real exige solicitar acceso en vaniagent.com, cuyas condiciones comerciales no se detallan.
- Aunque la licencia declarada es CC-BY-4.0, el autor remite a su sitio web para licenciar la voz comercialmente, lo que puede introducir restricciones adicionales no especificadas en la model card.
- Cobertura monolingue: solo telugu (te); no hay soporte documentado de otros idiomas ni de mezcla de idiomas.
- No se documentan parametros, contexto, tipos de cuantizacion ni formato de pesos, lo que dificulta la replicacion y la integracion en stacks existentes.
- Las metricas de calidad se basan en 8 frases reservadas y en comparacion con una unica voz de estudio; no hay evaluacion con oyentes humanos a gran escala ni en dominios ruidosos (telefonia real, 8 kHz).
- No hay informacion sobre sesgos de la voz, manejo de texto fuera de dominio (numeros, siglas, extranjeros) ni riesgo de alucinacion en la sintesis.
- Para produccion en telefonia sera necesario remuestrear de 24 kHz a 8 kHz y validar la inteligibilidad resultante, algo no medido en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-te-ravi
- Modelo base: https://huggingface.co/Thanushttk/pocket-tts-multilingual
- Sitio del autor y acceso a pesos/API: https://vaniagent.com
- Banner del modelo: https://huggingface.co/VaniAgent/vani-tts-te-ravi/resolve/main/banner.png
- Muestras de audio: https://huggingface.co/VaniAgent/vani-tts-te-ravi/resolve/main/samples/greeting_emi.wav, https://huggingface.co/VaniAgent/vani-tts-te-ravi/resolve/main/samples/payment_confirm.wav, https://huggingface.co/VaniAgent/vani-tts-te-ravi/resolve/main/samples/otp_security.wav, https://huggingface.co/VaniAgent/vani-tts-te-ravi/resolve/main/samples/helpline_callback.wav, https://huggingface.co/VaniAgent/vani-tts-te-ravi/resolve/main/samples/appointment_time.wav, https://huggingface.co/VaniAgent/vani-tts-te-ravi/resolve/main/samples/short_ack.wav
- Otras voces de la familia: https://huggingface.co/VaniAgent/vani-tts-hi-nivedita, https://huggingface.co/VaniAgent/vani-tts-hi-charvi, https://huggingface.co/VaniAgent/vani-tts-hi-ananya, https://huggingface.co/VaniAgent/vani-tts-hi-arjun, https://huggingface.co/VaniAgent/vani-tts-hi-kavya, https://huggingface.co/VaniAgent/vani-tts-ta-meera, https://huggingface.co/VaniAgent/vani-tts-ta-karthik
