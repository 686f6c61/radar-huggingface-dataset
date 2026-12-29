# VaniAgent/vani-tts-hi-charvi

## Resumen

Vani TTS — Hindi (Charvi) es un modelo de texto a voz (TTS) en streaming desarrollado por VaniAgent, especializado en hindi e hinglish y disenado para agentes de voz conversacionales y telefonia en tiempo real. Se distribuye como un ajuste fino de los modelos abiertos Indus-Labs/indus-pocket-tts y saryps-labs/pocket-tts-hindi, ambos con licencia CC-BY-4.0, y conserva esa misma licencia.

El modelo tiene unos 109,5 millones de parametros (aproximadamente 240 MB de pesos en FP32) y una arquitectura compacta de 6 capas orientada a inferencia en CPU sin GPU. Su propuesta principal es un compromiso entre calidad de voz y coste computacional: con solo 2 nucleos fisicos de CPU obtiene un factor de tiempo real (RTF) de 0,46-0,53 y un tiempo hasta el primer audio (TTFA) de 120-220 ms, lo que permite integrarlo en flujos de atencion telefonica y voz interactiva de baja latencia.

Es relevante ahora porque cubre un nicho concreto y poco cubierto: voces femeninas neutras y claras para hindi y para mezcla de codigo hindi-ingles (Hinglish), con buena precision en entidades criticas como OTP, numeros de telefono de 10 digitos, importes en rupias y acronimos de banca (KYC, UPI, PAN).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS en streaming de 6 capas (familia pocket-tts); detalles internos no disponibles |
| Parametros totales | 109.502.146 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS); no disponible |
| Tipos de cuantizacion | No disponible; el autor recomienda FP32 |
| Idiomas soportados | Hindi (hi), ingles (en); soporta mezcla de codigo hindi-ingles (Hinglish) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Tamano de pesos | Aproximadamente 240 MB en FP32; repositorio de 0,2 GB |
| Frecuencia de salida | 24 kHz, PCM de 16 bits con signo, mono |
| Modelo base | Indus-Labs/indus-pocket-tts, saryps-labs/pocket-tts-hindi |
| Libreria | pocket-tts |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Se trata de un modelo TTS compacto de 6 capas, descripto por el autor como "streaming TTS model", con unos 109,5 millones de parametros y pesos de aproximadamente 240 MB en FP32. La arquitectura concreta (mecanismo de atencion, componente generativo de audio, vocoder) no esta detallada en la informacion disponible. El repositorio incluye un tokenizador SentencePiece (`tokenizer.model`), un fichero de configuracion (`config.yaml`) y un audio de referencia de hablante (`ref.wav`) para la voz Charvi, lo que sugiere una condicion de identidad de voz basada en referencia de hablante.

El modelo es un ajuste fino sobre dos bases abiertas: `Indus-Labs/indus-pocket-tts` y `saryps-labs/pocket-tts-hindi`. No se han publicado datos sobre volumen de datos de entrenamiento, composicion del dataset, procesos de RLHF o DPO, ni sobre innovaciones tecnicas adicionales mas alla del propio diseno de streaming y la optimizacion para CPU. La generacion de audio se hace en streaming por fragmentos, aunque el autor recomienda pasar frases completas en lugar de fragmentar palabra por palabra.

## Capacidades

- Sintesis de voz en streaming con baja latencia (TTFA de 120-220 ms).
- Voz femenina neutra y ritmo agil, orientada a actualizaciones transaccionales y recordatorios.
- Soporte nativo de hindi en escritura Devanagari y de mezcla de codigo con palabras en ingles de uso comun (payment, OTP, address, WhatsApp, loan, helpline, appointment, KYC, UPI).
- Precisa en la lectura de entidades: OTP de 4 o 6 digitos, numeros de telefono de 10 digitos, importes en rupias y lakh, fechas, horas y apellidos indios.
- Identidad de voz estable entre respuestas cortas y frases de varias clausulas (consistencia de hablante medida con WavLM-SV).
- Ejecucion en CPU sin necesidad de GPU.
- Salida en audio PCM de 24 kHz, 16 bits mono, reducible a 8 kHz para telefonia PSTN/SIP.
- No es un modelo de lenguaje: no realiza generacion de texto, razonamiento, codigo ni tool calling; consume texto ya preparado.

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo produce enunciados de agente de voz con latencia de 120-220 ms sobre CPU, lo que permite integrarlo en IVR y flujos conversacionales por SIP/PSTN sin infraestructura de GPU.
- Avisos de cobro y recordatorios de cuotas (EMI): la voz lee cantidades en rupias y lakh con claridad, un caso frecuente en banca y microcredito en India.
- Envio de OTP y mensajes de seguridad: la precision de 10/10 digitos en numeros de 10 digitos y la lectura clara de OTP de 4 o 6 digitos lo hacen adecuado para verificaciones por voz.
- Notificaciones de estado de pago y onboarding en Hinglish: el modelo alterna frases en hindi y terminos tecnicos en ingles (KYC, UPI, PAN, WhatsApp), lo que reduce la friccion en usuarios bilingues.
- Mensajes de confirmacion de citas y horarios: la lectura de fechas y horas con ritmo estable permite integrarlo en recordatorios automatizados de clinicas y servicios.
- Enrutamiento de llamadas y anuncios de helpline: puede leer numeros de atencion de 10 digitos con exactitud, util en centralitas y colas de soporte.
- Despliegue en dispositivos de borde o servidores CPU de bajo coste: al correr con 2 nucleos fisicos y aproximadamente 1,15 GB de RAM por proceso, encaja en contenedores sin GPU y en instancias economicas de nube.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de 12 prompts de centro de llamadas en hindi/Hinglish, medidos en CPU (FP32):

| Metrica | Resultado |
|---|---|
| NISQA-TTS (MOS) | 3,813 / 5,0 |
| NISQAv2 Coloration | 4,011 / 5,0 |
| Consistencia de hablante (WavLM-SV) | 0,9698 (12/12 > 0,88) |
| Precision en helpline de 10 digitos | 7,26 s, 10/10 digitos exactos |
| Factor de tiempo real (RTF) | ~0,46-0,53 en 2 nucleos de CPU |
| Tiempo hasta el primer audio (TTFA) | ~120-220 ms |
| Tamano del modelo | ~240 MB (FP32) |
| Formato de salida | 24 kHz, PCM de 16 bits, mono |

No se han publicado comparativas contra otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta disenado para ejecutarse en CPU.
- CPU recomendada: 2 nucleos fisicos por proceso trabajador, con `threads = physical_cores`.
- RAM: aproximadamente 1,15 GB por proceso, con unos 240 MB de pesos.
- GPU: no necesaria; no se han publicado requisitos ni rendimientos en GPU.
- Precisicion recomendada: FP32 para la mejor prosodia y claridad de consonantes.
- Opciones de despliegue: libreria `pocket-tts` (no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible).
- Latencia: TTFA de 120-220 ms; RTF de 0,46-0,53 en 2 nucleos, es decir, generacion mas rapida que el tiempo real.
- Salida de audio: 24 kHz PCM16 mono; para telefonia a 8 kHz hay que aplicar un remuestreo con estado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VaniAgent/vani-tts-hi-charvi | 109,5 M | No aplica (TTS) | CC-BY-4.0 | Hugging Face | Voz femenina hindi/Hinglish, streaming en CPU, RTF ~0,46-0,53 |
| VaniAgent/vani-tts-hi-nivedita | No disponible | No aplica (TTS) | No disponible en la informacion | Hugging Face | Otra voz hindi de la misma serie |
| Indus-Labs/indus-pocket-tts | No disponible | No aplica (TTS) | CC-BY-4.0 | Hugging Face | Modelo base del ajuste fino |
| saryps-labs/pocket-tts-hindi | No disponible | No aplica (TTS) | CC-BY-4.0 | Hugging Face | Modelo base hindi del ajuste fino |

No se dispone de datos de rendimiento de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo TTS, no un modelo de lenguaje: no razona, no genera texto ni soporta tool calling; requiere que el texto de entrada llegue ya listo.
- El autor recomienda pasar frases completas y evitar streaming palabra por palabra, lo que puede aumentar la latencia efectiva en pipelines que generan texto incrementalmente.
- El texto de entrada debe ser plano: sin Markdown, HTML ni emojis.
- Cobertura linguistica limitada a hindi e ingles; el hinglish se apoya en un conjunto acotado de terminos en ingles de uso comun, y la pronunciacion de palabras en ingles fuera de ese ambito no esta evaluada.
- Riesgo de errores en entidades no cubiertas por la evaluacion (nombres poco frecuentes, abreviaturas tecnicas, cifras largas) y de prosodia atipica en textos muy largos.
- El autor recomienda FP32; no hay datos sobre degradacion con cuantizacion.
- Licencia CC-BY-4.0: obliga a atribucion a los dos modelos base (`Indus-Labs/indus-pocket-tts` y `saryps-labs/pocket-tts-hindi`) al usar o redistribuir el modelo.
- El modelo registra 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validacion de la comunidad; conviene evaluarlo con pruebas propias antes de produccion.
- No se han publicado datos sobre sesgos de genero, acento o regionalismos, ni evaluaciones perjudiciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-hi-charvi
- Otra voz de la serie (Nivedita): https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
- Modelo base: https://huggingface.co/Indus-Labs/indus-pocket-tts
- Modelo base hindi: https://huggingface.co/saryps-labs/pocket-tts-hindi
- Muestras de audio del repositorio: https://huggingface.co/VaniAgent/vani-tts-hi-charvi/resolve/main/samples/greeting_emi.wav, https://huggingface.co/VaniAgent/vani-tts-hi-charvi/resolve/main/samples/hinglish_payment.wav, https://huggingface.co/VaniAgent/vani-tts-hi-charvi/resolve/main/samples/otp_security.wav, https://huggingface.co/VaniAgent/vani-tts-hi-charvi/resolve/main/samples/helpline_phone.wav, https://huggingface.co/VaniAgent/vani-tts-hi-charvi/resolve/main/samples/loan_amount.wav, https://huggingface.co/VaniAgent/vani-tts-hi-charvi/resolve/main/samples/appointment_time.wav, https://huggingface.co/VaniAgent/vani-tts-hi-charvi/resolve/main/samples/upi_kyc.wav, https://huggingface.co/VaniAgent/vani-tts-hi-charvi/resolve/main/samples/short_ack.wav
