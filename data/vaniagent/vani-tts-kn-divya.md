# VaniAgent/vani-tts-kn-divya

## Resumen

Vani TTS — Kannada (Divya) es un modelo de síntesis de voz (text-to-speech) en kannada, con voz femenina, desarrollado por VaniAgent y publicado en Hugging Face como escaparate de muestras de audio. Está orientado a agentes de voz en tiempo real, centros de llamadas e integraciones de telefonía en India, con especial énfasis en despliegue sobre CPU sin GPU.

El modelo se describe como una arquitectura de streaming compacta de 6 capas y aproximadamente 240 MB, afinada a partir del modelo base Thanushttk/pocket-tts-multilingual. Genera audio a 24 kHz, PCM de 16 bits con signo y mono, y está pensado para funcionar a velocidad superior a la de tiempo real sobre 2 núcleos físicos de CPU.

Es relevante ahora porque cubre la brecha de TTS de baja latencia para lenguas regionales indias en entornos de telefonía y atención al cliente, donde el coste de GPU es un cuello de botella. No obstante, el repositorio de Hugging Face solo contiene muestras de audio y material de demostración: no se distribuyen pesos, tokenizadores ni código de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming TTS compacta de 6 capas (tipo no detallado) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible; las muestras se generaron en FP32 |
| Idiomas soportados | Kannada (kn) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (el repositorio no contiene pesos; solo muestras .wav y demo.html) |

## Arquitectura y entrenamiento

La model card describe un modelo de TTS de streaming compacto de 6 capas, con un tamaño aproximado de 240 MB y bajo consumo de RAM por proceso. Está diseñado para síntesis en CPU a velocidad superior a la de tiempo real sobre 2 núcleos físicos, con salida de audio a 24 kHz, PCM de 16 bits con signo y mono, apta para reducción posterior a 8 kHz en llamadas telefónicas e IVR.

El modelo es un ajuste fino del modelo base Thanushttk/pocket-tts-multilingual. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la arquitectura interna más allá del número de capas y el enfoque de streaming. La evaluación de fidelidad se realizó sobre 8 frases retenidas, comparando la grabación original de estudio con el modelo en CPU y FP32.

## Capacidades

- Síntesis de voz en kannada con voz femenina (Divya).
- Generación de audio en streaming con baja latencia, orientada a agentes de voz en tiempo real.
- Ejecución en CPU sin GPU, con un footprint aproximado de 240 MB.
- Salida de audio de 24 kHz, PCM de 16 bits con signo, mono, compatible con reducción a 8 kHz para telefonía e IVR.
- Elevada similitud de hablante: 0,9641 (96,4 %) frente a la grabación de estudio original en frases retenidas.
- Cadencia conversacional natural para soporte al cliente, avisos de OTP, recordatorios de pago y confirmaciones de citas.
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal, visión ni audio.

## Casos de uso

- Atención al cliente automatizada en kannada: el modelo puede gestionar respuestas de voz en conversaciones de soporte con cadencia conversacional y salida compatible con telefonía a 24 kHz, reducible a 8 kHz para líneas telefónicas.
- IVR y recordatorios automáticos: avisos de EMI, estado de pedidos y callbacks de entrega, con ejecución sobre CPU que reduce el coste por canal en comparación con despliegues con GPU.
- Flujos de verificación en fintech y banca: avisos claros de OTP y prompts de KYC, gracias a la salida de audio nítida y a la similitud de hablante de 0,9641 con la voz de estudio.
- Confirmaciones de citas y logística: generación de mensajes de confirmación de horarios y entregas en kannada para automatización de notificaciones.
- Despliegue de voz en edge o on-premise: instalaciones regionales con presupuesto limitado que necesitan TTS de baja latencia sin servidores GPU, usando un modelo de unos 240 MB y bajo consumo de RAM.
- Integración en plataformas de agentes de voz: el enfoque de streaming permite alimentar canales de voz en tiempo real con latencia inferior al tiempo real sobre 2 núcleos de CPU.

## Benchmarks y rendimiento

La model card incluye una evaluación de fidelidad frente a la grabación original de estudio en 8 frases retenidas, en CPU y FP32:

| Metrica | Grabacion original | Vani TTS (Divya) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0,9641 | 96,4 % de coincidencia |
| NISQA-TTS (MOS / 5,0) | 4,552 | 4,327 | -0,225 (95,1 % del original) |
| NISQAv2 Coloration (/ 5,0) | 4,504 | 4,300 | -0,204 frente al original |
| Ritmo (ratio de duracion) | 1,000x | 1,058x | Dentro del 6 % del ritmo humano |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para ejecutarse en CPU.
- Footprint aproximado: 240 MB, con bajo consumo de RAM por proceso de servidor.
- CPU recomendada: 2 núcleos físicos para síntesis a velocidad superior a la de tiempo real.
- GPU: no requerida; no se documentan requisitos ni recomendaciones de GPU.
- Opciones de despliegue: paquete autoalojado en CPU y API de streaming ofrecidos por VaniAgent; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras concretas; se indica únicamente que funciona a velocidad superior a la de tiempo real sobre 2 núcleos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vani TTS — Kannada (Divya) | No disponible (~240 MB) | No aplica (TTS) | NISQA-TTS 4,327; similitud de hablante 0,9641 | CC-BY-4.0 | Solo muestras en HF; pesos previa solicitud en vaniagent.com |
| Thanushttk/pocket-tts-multilingual (modelo base) | No disponible | No aplica (TTS) | No disponible | No disponible | Repositorio en Hugging Face |
| Otras voces de VaniAgent (hindi, tamil) | No disponible | No aplica (TTS) | No disponible | CC-BY-4.0 | Muestras en Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de TTS en kannada de otros proveedores.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos, tokenizadores ni código de inferencia: solo muestras de audio y una página de demostración. El uso real requiere solicitar acceso en vaniagent.com.
- La licencia declarada es CC-BY-4.0, pero la model card indica que el uso comercial de la voz requiere licenciamiento a través de VaniAgent; conviene verificar las condiciones antes de producción.
- Solo se admite kannada (kn); no hay soporte multilingüe documentado.
- La evaluación se basa en 8 frases retenidas, una muestra pequeña que no cubre todos los dominios ni estilos de habla.
- No se documentan sesgos, tasas de alucinación ni comportamiento ante texto fuera de dominio o caracteres no kannada.
- No se proporcionan datos de latencia, throughput ni consumo de memoria medidos en producción.
- El modelo está orientado a voz femenina única (Divya); no se documentan variantes de voz en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/VaniAgent/vani-tts-kn-divya
- Modelo base: https://huggingface.co/Thanushttk/pocket-tts-multilingual
- Plataforma VaniAgent: https://vaniagent.com
- Voz hindi Nivedita: https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
- Voz hindi Charvi: https://huggingface.co/VaniAgent/vani-tts-hi-charvi
- Voz hindi Ananya: https://huggingface.co/VaniAgent/vani-tts-hi-ananya
- Voz hindi Arjun: https://huggingface.co/VaniAgent/vani-tts-hi-arjun
- Voz hindi Kavya: https://huggingface.co/VaniAgent/vani-tts-hi-kavya
