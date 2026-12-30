# VaniAgent/vani-tts-gu-diya

## Resumen

Vani TTS — Gujarati (Diya) es un modelo de síntesis de voz (text-to-speech) en guyaratí desarrollado por VaniAgent, orientado a agentes de voz en tiempo real, centros de llamadas e integración telefónica (IVR). Se trata de una variante ajustada (fine-tune) del modelo base `dheeyantra/pravega-pocket-tts` con una voz femenina concreta, "Diya", entrenada para mantener una cadencia conversacional natural en guyaratí.

El modelo destaca por su reducido tamaño (aproximadamente 240 MB) y por estar diseñado para inferencia en streaming sobre CPU sin necesidad de GPU, lo que lo hace apto para despliegues de bajo coste en entornos on-premise o de borde. Genera audio a 24 kHz, PCM de 16 bits en mono, listo para downsampleo a 8 kHz en flujos telefónicos.

Es relevante ahora porque cubre un hueco poco poblado: TTS de calidad para una lengua india regional (guyaratí) ejecutable en hardware modesto (dos núcleos de CPU) y pensado para flujos de atención al cliente. No obstante, el repositorio de Hugging Face solo aloja muestras de audio y no los pesos, y la licencia del modelo base es de investigación y uso no comercial, lo que condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 capas en streaming (según model card; detalles internos no disponibles) |
| Parametros totales | No disponible (tamaño del artefacto: ~240 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; las muestras se generaron en FP32 |
| Idiomas soportados | Guyaratí (gu) |
| Licencia | other (research preview, uso no comercial del modelo base) |
| Formato de pesos | No disponible (el repositorio no contiene pesos descargables, solo muestras de audio) |

## Arquitectura y entrenamiento

La model card describe un modelo TTS en streaming de 6 capas y aproximadamente 240 MB, pensado para generar voz más rápido que en tiempo real sobre dos núcleos físicos de CPU. Se presenta como un fine-tune del modelo base `dheeyantra/pravega-pocket-tts`, especializado en una voz femenina concreta ("Diya") para guyaratí.

No se proporcionan en la información disponible datos sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas más allá del enfoque de streaming sobre CPU y la salida a 24 kHz PCM mono de 16 bits. La evaluación publicada se centra en la fidelidad respecto a una grabación humana de estudio en 8 frases retenidas (held-out).

## Capacidades

- Síntesis de voz (text-to-speech) en guyaratí con voz femenina ("Diya").
- Generación en streaming con latencia baja y enfoque "faster-than-real-time" sobre CPU.
- Salida de audio a 24 kHz, PCM firmado de 16 bits, mono, apta para downsampleo a 8 kHz en telefonía.
- Diseñada para cadencia conversacional: saludos, recordatorios de pago, avisos de OTP, confirmaciones de citas.
- Ejecución sin GPU, orientada a agentes de voz, centros de llamadas e IVR.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada; es un modelo puramente TTS.

## Casos de uso

- Atención al cliente automatizada en guyaratí: el modelo puede generar respuestas habladas en conversaciones de soporte con cadencia natural, adecuado por su foco en agente de voz y su ejecución en CPU.
- Recordatorios de EMI y pagos: la model card incluye muestras específicas de avisos de cuota mensual, por lo que encaja en flujos de cobro y notificaciones financieras.
- Confirmaciones de pago y solicitud de datos: puede leer mensajes de confirmación de transacción y pedir dirección o datos adicionales con entonación conversacional.
- Avisos de seguridad y OTP: lecturas claras de códigos de verificación con advertencia de no compartirlos, útil en flujos de KYC y banca.
- IVR y telefonía: la salida a 24 kHz PCM mono permite downsampleo a 8 kHz para integración en centralitas y flujos telefónicos.
- Confirmación de citas y logística: mensajes de cita y actualizaciones de estado de pedidos en lengua regional.
- Despliegue on-premise o en el borde: al ejecutarse en CPU con ~240 MB, permite TTS regional sin servidores con GPU.

## Benchmarks y rendimiento

La model card publica una comparación frente a una grabación humana de estudio en 8 frases retenidas (CPU, FP32):

| Metrica | Grabacion original | Vani TTS (Diya) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0.9731 | 97,3 % de coincidencia |
| NISQA-TTS (MOS / 5,0) | 4.556 | 4.399 | -0.157 (96,6 % del original) |
| NISQAv2 Coloration (/ 5,0) | 3.921 | 4.264 | +0.343 |
| Pacing (ratio de duración) | 1.000x | 1.043x | ~4 % del ritmo humano |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que es un modelo TTS.

## Requisitos de hardware

- VRAM: 0 (diseñado para CPU; no requiere GPU).
- CPU: la model card indica inferencia más rápida que en tiempo real sobre dos núcleos físicos de CPU.
- RAM: huella aproximada de ~240 MB por proceso, con bajo consumo adicional.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en hardware consumer: sí, en CPU de consumo sin GPU dedicada.
- Opciones de despliegue: la model card menciona paquete self-hosted en CPU, API en streaming y acceso a pesos bajo solicitud en vaniagent.com; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: se declara streaming en tiempo real o más rápido sobre 2 núcleos de CPU; no se ofrecen cifras concretas de latencia o throughput en la información disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables de la misma categoría (TTS en guyaratí en CPU) en la información disponible, por lo que la comparativa se limita al modelo base.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vani TTS — Gujarati (Diya) | TTS streaming, guyaratí, voz femenina | No disponible (~240 MB) | No disponible | other (research, no comercial) | Solo muestras en HF; pesos bajo solicitud |
| dheeyantra/pravega-pocket-tts | Modelo base (TTS) | No disponible | No disponible | Research only (según model card) | No disponible en esta ficha |

## Limitaciones y advertencias

- El repositorio de Hugging Face solo aloja muestras de audio; no incluye pesos, tokenizadores ni código de inferencia descargables.
- Licencia "other" con carácter de investigación y uso no comercial (base `dheeyantra/pravega-pocket-tts`): el uso comercial requiere acuerdo con VaniAgent.
- Soporte exclusivo de guyaratí; no se documenta multilingüismo en este modelo concreto.
- Evaluación limitada a 8 frases retenidas; no hay benchmarks amplios ni pruebas de robustez en dominios diversos.
- No se documentan sesgos, riesgo de alucinación acústica ni comportamiento con texto fuera de dominio; se recomienda validación en producción.
- No hay datos sobre cuantización ni formatos de pesos, lo que dificulta estimar opciones de despliegue alternativas.
- Es una "research preview"; el autor no garantiza soporte ni estabilidad para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-gu-diya
- Sitio del autor (acceso a pesos y API): https://vaniagent.com
- Modelo base: dheeyantra/pravega-pocket-tts (referenciado en la model card; sin URL directa proporcionada)
- Otras voces del autor (enlaces en la model card): https://huggingface.co/VaniAgent/vani-tts-hi-nivedita, https://huggingface.co/VaniAgent/vani-tts-hi-charvi, https://huggingface.co/VaniAgent/vani-tts-hi-ananya, https://huggingface.co/VaniAgent/vani-tts-hi-arjun, https://huggingface.co/VaniAgent/vani-tts-hi-kavya
