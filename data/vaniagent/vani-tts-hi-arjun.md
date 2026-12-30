# VaniAgent/vani-tts-hi-arjun

## Resumen

Vani TTS — Hindi (Arjun) es un modelo de sintesis de voz (text-to-speech) en hindi, con voz masculina, desarrollado por VaniAgent como ajuste fino sobre Indus-Labs/indus-pocket-tts y saryps-labs/pocket-tts-hindi. Su objetivo es ofrecer una voz de calidad de estudio que pueda ejecutarse en tiempo real sobre CPU, sin necesidad de GPU, para integrarse en agentes de voz y sistemas de telefonia automatizada.

El modelo es compacto: sus pesos suman aproximadamente 240 MB (109.502.146 parametros segun los metadatos del Hub) y el repositorio ocupa unos 0,2 GB. La model card lo describe como una arquitectura de 6 capas con capacidad de streaming, capaz de generar audio a 24 kHz, 16 bits PCM con signo y mono, listo para un reescalado con estado a 8 kHz en entornos de telefonia.

Es relevante para desarrolladores que construyen agentes conversacionales en hindi o hinglish (por ejemplo, atencion al cliente, cobros, verificacion KYC o lectura de OTP) y necesitan una voz masculina natural con baja huella de memoria: la model card indica unos 1,15 GB de RAM por proceso y generacion mas rapida que tiempo real con 2 nucleos fisicos de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card indica 6 capas y capacidad de streaming; no detalla el tipo de red) |
| Parametros totales | 109.502.146 (~109,5 M; la model card indica ~240 MB de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la evaluacion publicada usa FP32 en CPU) |
| Idiomas soportados | Hindi (codigo `hi`); los ejemplos incluyen texto en hinglish con prestamos del ingles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de describirla como un modelo TTS de streaming de 6 capas y tamano compacto (~240 MB), disenado para ejecutarse en CPU sin GPU. No se especifica si es un transformer, un modelo hibrido ni la composicion exacta de sus componentes.

El modelo es un ajuste fino (finetune) de dos modelos base: Indus-Labs/indus-pocket-tts y saryps-labs/pocket-tts-hindi, ambos bajo licencia CC-BY-4.0. En la atribucion tambien se cita el dataset ai4bharat/Rasa (CC-BY-4.0). No se indica el numero de tokens ni las horas de audio empleadas en el entrenamiento, ni si se usaron tecnicas de RLHF o DPO. La evaluacion publicada sobre 8 frases reservadas (no usadas en entrenamiento) reporta una similitud de hablante (WavLM-SV) de 0,9749, un NISQA-TTS de 3,685 frente a 3,873 de la grabacion humana original, y una coloracion (NISQAv2) de 4,303 frente a 4,033 del original. La duracion relativa es 1,071x la del habla humana y la frecuencia fundamental mediana es de 171,9 Hz frente a 158,0 Hz del original.

## Capacidades

- Sintesis de voz en hindi con voz masculina ("Arjun") y calidad de estudio segun las metricas NISQA publicadas.
- Generacion en streaming, apta para agentes de voz en tiempo real sobre CPU.
- Salida de audio a 24 kHz, 16 bits PCM con signo y mono; la model card menciona compatibilidad con reescalado con estado a 8 kHz para telefonia.
- Manejo de texto mixto hindi e ingles (hinglish), segun los ejemplos de la model card (por ejemplo, "payment successful", "WhatsApp", "OTP").
- Lectura de cifras y codigos: montos en rupias, anos, numeros de telefono de 10 digitos, horas y codigos OTP (ejemplos incluidos en la demo).
- Los ejemplos de la model card cubren saludos y avisos de cuotas (EMI), confirmaciones de pago, lectura de OTP, numeros de helpline, aprobacion de prestamos, citas y avisos de KYC/UPI.
- No se reportan capacidades de vision, audio de entrada, tool calling ni razonamiento; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Telefonia automatizada de atencion al cliente: el modelo genera audio en streaming a 8 kHz (tras reescalado) sobre CPU, por lo que puede integrarse en centralitas y flujos de IVR con 2 nucleos y ~1,15 GB de RAM por proceso, sin dependencia de GPU.
- Cobros y recordatorios de cuotas (EMI): la demo de la model card incluye frases con montos en rupias y fechas; el modelo mantiene la entonacion natural en numeros y cantidades, adecuado para avisos de pago outbound.
- Verificacion de identidad y lectura de OTP: los ejemplos de la model card muestran la lectura de codigos de un solo uso y advertencias de seguridad; la voz masculina clara ayuda en mensajes cortos de alto impacto.
- Campanas en hinglish: los ejemplos mezclan hindi con terminos en ingles ("payment successful", "KYC", "UPI PIN", "WhatsApp"), lo que permite avisos en habla cotidiana sin traducir los terminos tecnicos.
- Asistentes de voz locales y en dispositivos de borde: con ~240 MB de pesos y ejecucion en CPU FP32, puede desplegarse en mini-PC, servidores de bajo coste o contenedores sin GPU.
- Locuciones para aplicaciones de banca y fintech: lectura de importes, fechas de citas y pasos de KYC con una voz consistente; la similitud de hablante reportada (0,9749) respalda la coherencia entre sesiones.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la grabacion humana original sobre 8 frases reservadas, en CPU y FP32:

| Metrica | Grabacion original | Vani TTS (Arjun) | Diferencia / coincidencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0,9749 (pico 0,9824) | ~97,5 % |
| NISQA-TTS (MOS / 5,0) | 3,873 | 3,685 | -0,188 (95,1 % del original) |
| NISQAv2 coloracion (/ 5,0) | 4,033 | 4,303 | +0,270 |
| Ritmo (ratio de duracion) | 1,000x | 1,071x | ~7 % del ritmo humano |
| Frecuencia fundamental mediana (F0) | 158,0 Hz | 171,9 Hz | +13,9 Hz |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a un modelo de voz) en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB; el modelo esta disenado para CPU.
- RAM: ~1,15 GB por proceso segun la model card.
- CPU: generacion mas rapida que tiempo real con 2 nucleos fisicos.
- GPU: no requerida; no se publican requisitos ni aceleracion con GPU.
- Almacenamiento: ~0,2 GB para el repositorio (pesos ~240 MB).
- Opciones de despliegue: libreria `pocket-tts` (la indicada en el Hub); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo TTS de este formato.
- Latencia y throughput: no se dan cifras numericas de latencia; solo la afirmacion de generacion mas rapida que tiempo real en 2 nucleos fisicos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VaniAgent/vani-tts-hi-arjun | TTS hindi, masculino, streaming CPU | ~109,5 M (~240 MB) | no disponible | Similitud de hablante 0,9749; NISQA-TTS 3,685 | CC-BY-4.0 | Hugging Face |
| VaniAgent/vani-tts-hi-nivedita | TTS hindi, femenino (misma serie) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| VaniAgent/vani-tts-hi-charvi | TTS hindi, femenino (misma serie) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| VaniAgent/vani-tts-hi-ananya | TTS hindi, femenino (misma serie) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica limitada al hindi; aunque la model card muestra ejemplos en hinglish, no se garantiza la pronunciacion correcta de terminos en ingles mas alla de los casos documentados.
- No se detallan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto; al ser un modelo TTS, el riesgo principal es la pronunciacion incorrecta de nombres propios, siglas o cifras atipicas.
- La evaluacion se basa en solo 8 frases reservadas, por lo que las metricas de fidelidad tienen una base limitada.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es obligatorio acreditar a VaniAgent y a los modelos base Indus-Labs/indus-pocket-tts y saryps-labs/pocket-tts-hindi, asi como el dataset ai4bharat/Rasa.
- Los modelos base imponen sus propios terminos CC-BY-4.0; conviene revisar la cadena de atribucion antes de distribuir derivados.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en produccion por terceros.
- No se documentan cuantizaciones alternativas ni soporte en frameworks distintos de `pocket-tts`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-hi-arjun
- Modelo base: https://huggingface.co/Indus-Labs/indus-pocket-tts
- Modelo base: https://huggingface.co/saryps-labs/pocket-tts-hindi
- Dataset citado: https://huggingface.co/datasets/ai4bharat/Rasa
- Voces relacionadas: https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
- Voces relacionadas: https://huggingface.co/VaniAgent/vani-tts-hi-charvi
- Voces relacionadas: https://huggingface.co/VaniAgent/vani-tts-hi-ananya
- Muestras de audio: https://huggingface.co/VaniAgent/vani-tts-hi-arjun/resolve/main/samples/greeting_emi.wav
- Pagina de demostracion incluida en el repositorio: `demo.html`
