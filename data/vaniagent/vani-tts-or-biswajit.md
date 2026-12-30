# VaniAgent/vani-tts-or-biswajit

## Resumen

Vani TTS — Odia (Biswajit) es un modelo de síntesis de voz (text-to-speech) en odia (ଓଡ଼ିଆ) con voz masculina, desarrollado por VaniAgent y publicado como vista previa de investigación sobre el modelo base dheeyantra/pravega-pocket-tts. Está orientado a agentes de voz en tiempo real, centros de llamadas y telefonía, con la particularidad de ejecutarse íntegramente en CPU sin necesidad de GPU.

El modelo se describe como una arquitectura compacta de 6 capas y aproximadamente 240 MB de huella, capaz de generar audio en streaming a velocidad superior al tiempo real sobre 2 núcleos físicos de CPU. La salida es PCM mono de 16 bits a 24 kHz, pensada para su remuestreo posterior a 8 kHz en flujos de telefonía e IVR.

Es relevante ahora porque cubre un hueco poco atendido: TTS de baja latencia para una lengua india de bajos recursos como el odia, con un coste de infraestructura mínimo. Sin embargo, el repositorio de Hugging Face solo aloja muestras de audio: no contiene pesos, tokenizadores ni código de inferencia, y el acceso a los pesos se gestiona a través del sitio web del autor bajo un modelo base de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz en streaming, 6 capas (detalle interno no disponible) |
| Parametros totales | No disponible (huella del modelo ~240 MB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (las muestras del repositorio se generaron en CPU, FP32) |
| Idiomas soportados | Odia (código `or`) |
| Licencia | `other` (modelo base de solo investigación y uso no comercial) |
| Formato de pesos | No disponible: el repositorio no contiene pesos, tokenizadores ni código de inferencia |

## Arquitectura y entrenamiento

La model card describe un modelo de TTS en streaming de 6 capas y unos 240 MB, diseñado para inferencia en CPU con dos núcleos físicos. No se detallan el tipo de arquitectura interna (por ejemplo, si es un transformer, un modelo acústico con vocoder neurístico o una arquitectura híbrida), el número de parámetros exacto ni el proceso de entrenamiento.

Tampoco se especifican el volumen de datos de entrenamiento, la composición del dataset, si hubo ajuste con RLHF o DPO, ni las técnicas de decodificación empleadas. El único dato de proceso disponible es que se trata de un ajuste fino sobre dheeyantra/pravega-pocket-tts y que la salida es PCM mono de 16 bits a 24 kHz. La evaluación de fidelidad se realizó en FP32 sobre CPU con 8 frases reservadas.

## Capacidades

- Síntesis de voz en odia con voz masculina ("Biswajit"), con cadencia conversacional orientada a atención al cliente.
- Generación en streaming con latencia baja, pensada para agentes de voz en tiempo real.
- Ejecución en CPU sin GPU, con una huella aproximada de 240 MB y bajo consumo de RAM por proceso.
- Salida de audio a 24 kHz, 16 bits, PCM mono, apta para remuestreo a 8 kHz en telefonía e IVR.
- Fidelidad de locutor alta según el autor: similitud de voz de 0,9647 (96,5 %) frente a la grabación original de estudio en frases no vistas.
- Ritmo cercano al humano: ratio de duración de 1,016x respecto a la grabación original.
- No se documentan capacidades de clonación de voz, control de emociones, ni soporte multilingüe más allá del odia.

## Casos de uso

- Atención al cliente telefónica en odia: el modelo genera respuestas habladas en streaming sobre CPU, lo que permite integrarlo en agentes de voz que gestionan llamadas entrantes con latencia baja y sin coste de GPU.
- Recordatorios de EMI y avisos de pago: frases como las incluidas en las muestras del repositorio (recordatorio de cuota mensual, confirmación de pago) encajan con la cadencia conversacional del modelo y su salida a 24 kHz lista para telefonía.
- Flujos de verificación y OTP: la model card demuestra avisos de seguridad con códigos de verificación; el modelo es adecuado para leer dígitos con claridad en procesos de KYC y autenticación.
- IVR y actualizaciones de estado de pedidos: la salida PCM mono a 24 kHz se remuestrea a 8 kHz para flujos de telefonía, con despliegue en servidores CPU de bajo coste.
- Confirmaciones de citas y logística: mensajes cortos de confirmación de horario o entrega, como la muestra de cita del repositorio, se generan en tiempo real en entornos sin GPU.
- Despliegue en el borde o en instalaciones locales: al requerir solo 2 núcleos de CPU y unos 240 MB, es viable en servidores modestos o equipos locales para TTS regional sin infraestructura de GPU.
- Integración en pipelines de voz con streaming: la generación en streaming permite empezar a reproducir audio antes de completar la frase, algo útil en agentes conversacionales multi-turno.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a la grabación original de estudio, evaluadas sobre 8 frases reservadas en CPU y FP32:

| Metrica | Grabacion original | Vani TTS (Biswajit) | Diferencia |
|---|---:|---:|---|
| Similitud de locutor (WavLM-SV) | — | 0,9647 | 96,5 % de coincidencia |
| NISQA-TTS (MOS / 5,0) | 4,386 | 3,863 | -0,523 (88,1 % del original) |
| NISQAv2 Coloracion (/ 5,0) | 4,042 | 4,523 | +0,481 |
| Ritmo (ratio de duracion) | 1,000x | 1,016x | ~2 % del ritmo humano |

No se han publicado resultados de benchmarks estandar (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo de TTS) ni comparativas con otros sistemas de TTS en la informacion disponible. Tampoco se aportan cifras de latencia o throughput absolutas más allá de la afirmación de generación más rápida que el tiempo real en 2 núcleos de CPU.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse sin GPU sobre 2 núcleos físicos de CPU, con una huella de aproximadamente 240 MB y bajo consumo de RAM por proceso.
- VRAM: no aplica en el modo previsto (CPU); no se dispone de datos de requisitos en GPU.
- GPU recomendadas: no disponible; el autor no documenta despliegue en GPU.
- Compatibilidad con GPU de consumo: no se indica; el caso de uso declarado es CPU.
- Opciones de despliegue: el autor ofrece un paquete autoalojado en CPU y una API de streaming en tiempo real a través de vaniagent.com. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el repositorio no incluye código de inferencia.
- Latencia y throughput: se afirma generación en streaming más rápida que el tiempo real en 2 núcleos de CPU; no se publican cifras concretas de latencia por frase ni de factor de tiempo real.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card enlaza otras voces de VaniAgent (por ejemplo, voces en hindi como Nivedita, Charvi, Ananya, Arjun y Kavya), pero no incluye tabla comparativa de parámetros, contexto, rendimiento ni licencia frente a ellas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vani TTS — Odia (Biswajit) | No disponible (~240 MB) | No disponible | Similitud de locutor 0,9647; NISQA-TTS 3,863 | `other`, no comercial | Solo muestras en HF; pesos bajo solicitud |
| Otras voces VaniAgent (hindi) | No disponible | No disponible | No disponible | No disponible | Enlaces a repositorios de HF |
| Alternativas de TTS en odia | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio de Hugging Face solo contiene muestras de audio y una página de demostración: no hay pesos, tokenizadores ni código de inferencia descargables.
- La licencia es `other` y el modelo base (dheeyantra/pravega-pocket-tts) es de solo investigación y uso no comercial; cualquier uso comercial requiere contacto con VaniAgent.
- El modelo es una vista previa de investigación, por lo que su estabilidad y soporte en producción no están garantizados.
- Solo cubre odia (`or`); no se documenta soporte para otras lenguas ni para mezcla de idiomas.
- La evaluación de calidad se basa en 8 frases reservadas y en métricas automáticas (WavLM-SV, NISQA); no hay evaluación humana a gran escala ni pruebas en dominios diversos.
- El NISQA-TTS baja de 4,386 a 3,863 respecto a la grabación original, lo que indica una pérdida medible de calidad percibida pese a la alta similitud de locutor.
- No se documentan sesgos, riesgos de alucinación (poco aplicables en TTS, pero sí posibles errores de pronunciación) ni comportamiento del modelo ante texto fuera de dominio, como números, siglas o extranjeros.
- No se especifican requisitos de licencia para datos de entrada o para la integración en productos de terceros más allá de la restricción no comercial indicada.
- La ausencia de pesos públicos impide verificar de forma independiente las cifras declaradas por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-or-biswajit
- Modelo base: dheeyantra/pravega-pocket-tts (referenciado en la model card; sin enlace directo en la informacion proporcionada)
- Sitio web del autor: https://vaniagent.com
- Muestras de audio del repositorio:
  - https://huggingface.co/VaniAgent/vani-tts-or-biswajit/resolve/main/samples/greeting_emi.wav
  - https://huggingface.co/VaniAgent/vani-tts-or-biswajit/resolve/main/samples/payment_confirm.wav
  - https://huggingface.co/VaniAgent/vani-tts-or-biswajit/resolve/main/samples/otp_security.wav
  - https://huggingface.co/VaniAgent/vani-tts-or-biswajit/resolve/main/samples/helpline_callback.wav
  - https://huggingface.co/VaniAgent/vani-tts-or-biswajit/resolve/main/samples/appointment_time.wav
  - https://huggingface.co/VaniAgent/vani-tts-or-biswajit/resolve/main/samples/short_ack.wav
- Otras voces de VaniAgent en Hugging Face:
  - https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
  - https://huggingface.co/VaniAgent/vani-tts-hi-charvi
  - https://huggingface.co/VaniAgent/vani-tts-hi-ananya
  - https://huggingface.co/VaniAgent/vani-tts-hi-arjun
  - https://huggingface.co/VaniAgent/vani-tts-hi-kavya
