# VaniAgent/vani-tts-hi-kavya

## Resumen
Vani TTS — Hindi (Kavya) es un modelo de sintesis de voz (text-to-speech) en hindi, con voz femenina, desarrollado por VaniAgent y publicado en Hugging Face bajo el identificador `VaniAgent/vani-tts-hi-kavya`. Se presenta como un finetune de los modelos base Indus-Labs/indus-pocket-tts y saryps-labs/pocket-tts-hindi, orientado a agentes de voz en tiempo real, centros de llamadas e infraestructura de telefonia en la India.

El modelo destaca por su huella compacta (aproximadamente 240 MB y 6 capas) y por estar disenado para inferencia en streaming directamente sobre CPU, sin GPU, lo que reduce el coste de despliegue en produccion. La salida es PCM mono de 24 kHz y 16 bits, pensada para su reescalado a 8 kHz en flujos telefonico e IVR.

Es relevante porque cubre un nicho con poca oferta abierta: TTS en hindi con baja latencia, licencia CC-BY-4.0 y orientacion comercial. No obstante, el repositorio de Hugging Face solo aloja muestras de audio: los pesos, tokenizadores y codigo de inferencia no son descargables desde esa pagina y requieren acceso a traves de vaniagent.com.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en streaming de 6 capas (no se detalla el tipo concreto de red) |
| Parametros totales | No disponible (huella indicada de ~240 MB) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (las muestras se generaron en FP32 sobre CPU) |
| Idiomas soportados | Hindi (hi) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (el repositorio solo contiene muestras de audio; pesos no descargables) |

## Arquitectura y entrenamiento
El modelo se describe como un TTS en streaming de 6 capas y unos 240 MB, derivado mediante finetune de Indus-Labs/indus-pocket-tts y saryps-labs/pocket-tts-hindi. No se especifica en la informacion disponible si la arquitectura subyacente es un transformer autoregresivo, un modelo acustico no autoregresivo, un modelo basado en difusion o una combinacion con vocoder neuronal. Tampoco se detallan datos de entrenamiento (numero de horas de audio, composicion del corpus, hablantes ni proceso de anotacion).

La innovacion tecnica mas destacada es la optimizacion para streaming en CPU: el autor afirma que el modelo funciona mas rapido que el tiempo real con 2 nucleos fisicos de CPU y sin GPU, con una salida de 24 kHz, 16 bits PCM mono. El modelo apunta a una voz femenina concreta ("Kavya") entrenada para mantener la identidad de una locutora de estudio original. No se menciona uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades
- Sintesis de voz en hindi con voz femenina ("Kavya") orientada a un registro conversacional.
- Inferencia en streaming de baja latencia sobre CPU, sin necesidad de GPU.
- Salida de audio PCM mono a 24 kHz y 16 bits, compatible con reescalado a 8 kHz para telefonia e IVR.
- Huella reducida (~240 MB) y bajo consumo de RAM por proceso, adecuada para despliegues multi-instancia.
- Generacion de frases tipicas de atencion al cliente: recordatorios de pago, avisos de OTP, confirmaciones de cita, saludos y respuestas breves.
- No se indica soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento (es un modelo exclusivamente text-to-speech).
- No se indica capacidad multilingue: solo hindi.

## Casos de uso
- Atencion al cliente telefonica automatizada: el modelo puede generar respuestas habladas en hindi dentro de un agente de voz, con salida PCM de 24 kHz reescalable a 8 kHz para integrarse en centralitas y flujos IVR.
- Recordatorios de pago y alertas de EMI: la voz esta entrenada para frases de cobro y avisos financieros, con ejemplos publicados en la model card (recordatorio de cuota, confirmacion de pago).
- Verificacion de identidad y avisos de OTP: el modelo sintetiza advertencias de seguridad en hindi de forma clara, util en flujos de KYC y autenticacion telefonica.
- Confirmacion de citas y logistica: generacion de mensajes de confirmacion de hora y fecha para servicios de salud, reparaciones o entregas.
- Despliegue on-premise o en edge sin GPU: al ejecutarse en CPU con 2 nucleos fisicos, permite instalar el TTS en servidores modestos o dispositivos locales de bajo coste.
- IVR y callbacks automaticos: el bajo consumo de RAM por proceso facilita levantar varias instancias concurrentes para gestionar picos de llamadas.
- Prototipado de productos de voz en hindi: util para equipos que necesitan una voz comercialmente usable sin depender de APIs de terceros, siempre que gestionen el acceso a los pesos via vaniagent.com.

## Benchmarks y rendimiento
La model card publica una evaluacion de fidelidad frente a una grabacion humana de estudio sobre 8 frases no vistas (`held-out`), en CPU y FP32:

| Metrica | Grabacion original | Vani TTS (Kavya) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0.9565 | 95,7 % de coincidencia |
| NISQA-TTS (MOS / 5,0) | 4,431 | 4,546 | +0,115 (102,6 % del original) |
| NISQAv2 Coloracion (/ 5,0) | 4,123 | 4,473 | +0,350 |
| Ritmo (ratio de duracion) | 1,000x | 1,025x | ~2 % respecto al humano |

No se han publicado resultados de benchmarks estandar (como MMLU, HumanEval o GSM8K) en la informacion disponible; estos no aplican a un modelo TTS. Tampoco se publican metricas de WER/CER en reconocimiento ni latencia por token de audio.

## Requisitos de hardware
- VRAM: no aplica; el modelo esta disenado para ejecutarse en CPU sin GPU.
- CPU: el autor indica que funciona mas rapido que el tiempo real con 2 nucleos fisicos.
- RAM: no se indica la cifra exacta, pero la huella del modelo es de unos 240 MB, con bajo consumo extra por proceso.
- GPU: no requerida. No se documenta si se obtiene aceleracion en GPU.
- Opciones de despliegue: no se listan frameworks concretos (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible; el autor ofrece un paquete self-hosted para CPU y una API en streaming a traves de vaniagent.com.
- Latencia y throughput: no se publican cifras numericas de latencia por frase ni de factor de tiempo real; solo la afirmacion cualitativa de "faster-than-real-time" en 2 nucleos fisicos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|---|
| Vani TTS — Hindi (Kavya) | TTS en streaming para CPU | ~240 MB, 6 capas | Hindi | No disponible | CC-BY-4.0 | No descargables en Hugging Face; acceso via vaniagent.com |
| Indus-Labs/indus-pocket-tts | TTS (modelo base) | No disponible | No disponible | No disponible | No disponible | Modelo base en Hugging Face |
| saryps-labs/pocket-tts-hindi | TTS en hindi (modelo base) | No disponible | Hindi | No disponible | No disponible | Modelo base en Hugging Face |
| Otras voces VaniAgent (p. ej. Nivedita, Charvi, Ananya, Arjun) | TTS en streaming para CPU | ~240 MB (misma familia) | Hindi | No disponible | CC-BY-4.0 | No descargables en Hugging Face; acceso via vaniagent.com |

Las alternativas de la misma categoria y con datos publicos de rendimiento comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Los pesos, tokenizadores y codigo de inferencia no estan disponibles en el repositorio de Hugging Face: solo contiene muestras de audio. Para uso real hay que obtener acceso a traves de vaniagent.com, cuya condiciones comerciales no se detallan.
- La licencia declarada es CC-BY-4.0, pero el propio autor indica que el uso comercial de la voz requiere gestionar una licencia aparte en su plataforma; conviene revisar los terminos antes de desplegar.
- Voz unica y especifica (Kavya, femenina) y en un solo idioma (hindi). No hay soporte documentado de otros idiomas ni de cambio de hablante.
- El modelo esta orientado a dominios concretos (call centers, banca, IVR). La naturalidad fuera de ese registro (narracion larga, lectura expresiva, emociones) no esta evaluada.
- Las metricas publicadas (WavLM-SV, NISQA-TTS, NISQAv2) se calcularon sobre solo 8 frases, lo que limita la generalizacion de las cifras.
- No se documentan riesgos de alucinacion ni de sesgo para TTS, pero al ser un modelo de sintesis puede producir pronunciaciones incorrectas de nombres propios, cifras o terminos tecnicos no vistos en el entrenamiento.
- No se especifica la latencia real ni el throughput concurrente en produccion, por lo que los requisitos de escalado deben validarse con pruebas propias.
- No se especifica soporte para SSML, control de prosodia ni marcas de enfasis.

## Enlaces
- Hugging Face: https://huggingface.co/VaniAgent/vani-tts-hi-kavya
- Plataforma y acceso a pesos: https://vaniagent.com
- Modelo base 1: https://huggingface.co/Indus-Labs/indus-pocket-tts
- Modelo base 2: https://huggingface.co/saryps-labs/pocket-tts-hindi
- Banner: https://huggingface.co/VaniAgent/vani-tts-hi-kavya/resolve/main/banner.png
- Otras voces Hindi de VaniAgent: https://huggingface.co/VaniAgent/vani-tts-hi-nivedita · https://huggingface.co/VaniAgent/vani-tts-hi-charvi · https://huggingface.co/VaniAgent/vani-tts-hi-ananya · https://huggingface.co/VaniAgent/vani-tts-hi-arjun
- Voz Tamil (Meera): https://huggingface.co/VaniAgent/vani-tts-ta-meera
- Muestras de audio (ejemplos):
  - https://huggingface.co/VaniAgent/vani-tts-hi-kavya/resolve/main/samples/greeting_emi.wav
  - https://huggingface.co/VaniAgent/vani-tts-hi-kavya/resolve/main/samples/payment_confirm.wav
  - https://huggingface.co/VaniAgent/vani-tts-hi-kavya/resolve/main/samples/otp_security.wav
  - https://huggingface.co/VaniAgent/vani-tts-hi-kavya/resolve/main/samples/helpline_callback.wav
  - https://huggingface.co/VaniAgent/vani-tts-hi-kavya/resolve/main/samples/appointment_time.wav
  - https://huggingface.co/VaniAgent/vani-tts-hi-kavya/resolve/main/samples/short_ack.wav
