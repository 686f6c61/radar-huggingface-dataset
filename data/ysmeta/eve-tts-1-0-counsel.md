# ysmeta/EVE-TTS-1.0-Counsel

## Resumen

EVE-TTS-1.0-Counsel es un modelo de síntesis de voz (text-to-speech) en coreano, afinado a partir de Qwen/Qwen3-TTS-12Hz-1.7B-Base y publicado por el usuario ysmeta en Hugging Face. Está diseñado como la voz de un callbot de atención telefónica: entrega del estilo de una conversación de asesoramiento (guía de pagos, verificación de identidad, explicación de cuentas) con un único hablante fijo, `kc_9894`, y sin necesidad de audio de referencia en inferencia.

El modelo resuelve un problema concreto: disponer de una voz estable y natural para entornos de atención al cliente en coreano, manteniendo una cadencia de habla controlada y una calidad de audio limpia a partir de texto. La revisión `main` corresponde a 10 épocas de entrenamiento y es la recomendada por el autor; existen además las revisiones `epoch-3`, `epoch-6` y `fast-utterances-e20`.

Con 1.916.676.352 parámetros (aproximadamente 1,9 mil millones), formato safetensors y un repositorio de 16 GB, se trata de un modelo de tamaño medio que puede servirse con vLLM-Omni y ofrece streaming de PCM a 24 kHz. Su relevancia actual radica en que combina un modelo base reciente de TTS con un ajuste fino orientado a producción telefónica, con métricas de latencia y velocidad de habla declaradas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_tts (modelo base Qwen3-TTS-12Hz-1.7B-Base) |
| Parámetros totales | 1.916.676.352 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | apache-2.0-with-aihub-data-terms |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-TTS-12Hz-1.7B-Base, un modelo de text-to-speech de Qwen con representación de audio a 12 Hz, y se ajusta con el script oficial de ajuste fino de un solo hablante de Qwen3-TTS (`sft_12hz.py`), usando el nombre de hablante `kc_9894`. El entrenamiento empleó una tasa de aprendizaje de 2e-6, batch de 32 con acumulación de gradiente de 4 (equivalente a 128), precisión bf16 y 10 épocas sobre una GPU H200, con aproximadamente 1,5 minutos por época. La pérdida media de entrenamiento evolucionó de 11,6 (época 1) a 8,4 (época 3), 7,8 (época 6) y 7,56 (época 10).

El autor documenta una lección técnica relevante: con una tasa de aprendizaje de 1e-5 (batch 8) el modelo se rompió, produciendo ráfagas de ruido, roturas en el audio y generaciones que no terminaban; el fallo se reprodujo incluso tras normalizar el volumen del audio. Solo la tasa oficial recomendada de 2e-6 resultó estable. El ajuste se realizó sobre el conjunto de datos 「상담 음성」 (voz de asesoramiento) del AI Hub coreano, financiado por el Ministerio de Ciencia y TIC de Corea a través de NIA.

## Capacidades

- Generación de voz a partir de texto en coreano con un hablante fijo (`kc_9894`), sin audio de referencia en inferencia.
- Entrega con estilo de asesoramiento telefónico, orientada a guiones de atención al cliente.
- Control de la velocidad de habla: 5,2–5,5 sílabas por segundo en el modelo ajustado.
- Streaming de audio PCM a 24 kHz mediante vLLM-Omni.
- Revisión alternativa `fast-utterances-e20` con entrega más rápida (experimental).
- Repositorio hermano EVE-TTS-1.0-Counsel-Ref que añade el codificador de hablante del modelo base para dirigir la entonación con un clip de referencia.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Guía de pagos en un callbot: el modelo reproduce guiones de importes y fechas de pago con una cadencia estable de 5,2–5,5 sílabas/s, adecuada para que el cliente comprenda la información sin repeticiones.
- Verificación de identidad telefónica: frases de confirmación de datos y protocolos de seguridad generadas con voz consistente entre llamadas, gracias al hablante fijo.
- Explicación de cuentas y movimientos: lectura de conceptos financieros con entrega de asesoramiento, pensada para llamadas de atención al cliente de banca o telecomunicaciones.
- Saludos y despedidas automatizados: el autor advierte que las frases empáticas pueden sonar poco naturales, por lo que se recomienda generar varias tomas y seleccionar la preferida por un oyente.
- Integración en centralita con vLLM-Omni: servir el repositorio con `vllm-omni serve <path> --omni` y llamar a `/v1/audio/speech` con task type `CustomVoice` y voz `kc_9894`, con streaming PCM a 24 kHz.
- Avisos y recordatorios salientes: generación por lotes de mensajes de voz para campañas de recordatorio, con la ventaja de no requerir audio de referencia por cada llamada.
- Pruebas A/B de locuciones: el repositorio permite comparar revisiones (`epoch-3`, `epoch-6`, `epoch-10`, `fast-utterances-e20`) para elegir la entrega más adecuada a cada flujo.

## Benchmarks y rendimiento

| Comprobación | Resultado |
|---|---|
| 18 frases de prueba en épocas 3 / 6 / 10 | audio limpio en todas; la retranscripción con Whisper coincidió con el texto (época 3: un error de palabra, 상환 → 상원) |
| Velocidad de habla | 5,2–5,5 sílabas/s; el clonado zero-shot del modelo base dio 6,31 |
| A/B ciego, 20 frases de callbot, 1 oyente | este modelo (reproducido a 1,15× de tempo) 12 frente a clonado zero-shot 8 |
| Rendimiento en H200 con vLLM-Omni 0.32 (PCM en streaming, 24 kHz) | un stream a 10,9× tiempo real, primer audio a los 45 ms; tres streams concurrentes a 9,3–9,5× tiempo real cada uno |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores son evaluaciones internas a pequeña escala del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,9 mil millones de parámetros en bf16 el peso ronda los 3,8 GB, aunque el repositorio ocupa 16 GB (incluye otros artefactos).
- GPU recomendadas: el autor midió el rendimiento en una NVIDIA H200 con vLLM-Omni 0.32.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de parámetros es plausible en GPUs de consumo con memoria suficiente, pero no se aportan datos.
- Opciones de despliegue: vLLM-Omni (`vllm-omni serve <path> --omni`) y la librería `qwen_tts` con `Qwen3TTSModel.from_pretrained` en CUDA con bf16 y atención SDPA.
- Latencia y throughput: primer audio a los 45 ms; 10,9× tiempo real con un stream y 9,3–9,5× con tres streams concurrentes en H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EVE-TTS-1.0-Counsel | 1.916.676.352 | no disponible | coreano | apache-2.0-with-aihub-data-terms | Hugging Face (ysmeta) |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | ~1,7B (según nombre) | no disponible | no disponible | no disponible | Hugging Face (Qwen) |
| EVE-TTS-1.0-Counsel-Ref | mismos pesos + codificador de hablante | no disponible | coreano | no disponible | Hugging Face (ysmeta) |

No se dispone de datos de benchmarks comparativos con otros modelos de TTS en la información proporcionada.

## Limitaciones y advertencias

- Las terminaciones de frase pueden sonar planas y guionizadas, y las frases emocionales o empáticas rara vez resultan naturales.
- El modelo habla con la voz de una persona real, colaboradora del AI Hub; deben revisarse los términos vigentes de AI Hub / NIA antes de usar esta voz en un servicio comercial.
- Los datos de AI Hub pueden usarse para entrenar modelos de IA, con o sin fines comerciales, con atribución a NIA; el repositorio solo contiene pesos, no grabaciones ni transcripciones, y los datos brutos no deben sacarse del país ni entregarse a terceros.
- Los llamantes deben ser informados de que hablan con una voz de IA (Ley Básica de IA de Corea, en vigor desde enero de 2026).
- Prohibido su uso para suplantar a una persona, para phishing de voz o para engañar a los llamantes.
- Solo soporta coreano; no se documentan otros idiomas.
- Riesgo de alucinación no aplicable al ser TTS, pero sí riesgo de errores de pronunciación o de retranscripción en frases concretas.
- No se documentan sesgos específicos ni datos de cuantización para despliegue en entornos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ysmeta/EVE-TTS-1.0-Counsel
- Repositorio hermano con referencia de hablante: https://huggingface.co/ysmeta/EVE-TTS-1.0-Counsel-Ref
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- AI Hub (datos de entrenamiento): https://aihub.or.kr
