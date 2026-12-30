# VaniAgent/vani-tts-ta-meera

## Resumen

Vani TTS — Tamil (Meera) es un modelo de sintesis de voz (text-to-speech) en tamil desarrollado por VaniAgent, orientado a agentes de voz en tiempo real, centros de llamadas y telefonia en la India. Se presenta como un fine-tune del modelo base Thanushttk/pocket-tts-multilingual y se distribuye con una voz femenina expresiva y una huella declarada de aproximadamente 240 MB, disenada para ejecutarse en CPU sin GPU.

Su propuesta tecnica se centra en la baja latencia y el coste reducido: el autor afirma que el modelo puede generar audio a velocidad superior al tiempo real sobre dos nucleos fisicos de CPU y con salida de 24 kHz, PCM de 16 bits y mono, apta para reescalado a 8 kHz en flujos de telefonia e IVR. La publicacion en Hugging Face tiene caracter de escaparate comercial: el repositorio aloja unicamente muestras de audio, graficos y una pagina demo, y los pesos, tokenizadores y codigo de inferencia no son descargables desde esta ficha.

El modelo es relevante porque cubre un nicho concreto: sintesis de voz en tamil para automatizacion telefonica y atencion al cliente sin depender de GPUs. La licencia declarada es CC-BY-4.0, pero el acceso a los pesos y el uso comercial del modelo completo se gestionan a traves del sitio web del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en streaming de 6 capas (familia de modelo base: Thanushttk/pocket-tts-multilingual); detalles internos no disponibles |
| Parametros totales | No disponible (huella declarada de aproximadamente 240 MB) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No aplica (modelo text-to-speech); no disponible |
| Tipos de cuantizacion | No disponible (las muestras evaluadas se generaron en FP32) |
| Idiomas soportados | Tamil (ta) |
| Licencia | CC-BY-4.0 (acceso a pesos sujeto a condiciones comerciales del autor) |
| Formato de pesos | No disponible: el repositorio solo contiene muestras de audio, no pesos |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo TTS en streaming de 6 capas y 240 MB, derivado por fine-tuning de Thanushttk/pocket-tts-multilingual. La model card no detalla el tipo de backbone (transformer, convolucional, hibrído o basado en difusion), el numero exacto de parametros ni los datos de entrenamiento empleados en el fine-tuning.

En cuanto a evaluacion, el autor reporta metricas sobre 8 frases retenidas comparando su salida con la grabacion original de estudio: similitud de hablante WavLM-SV de 0.9547, NISQA-TTS de 4.456 frente a 4.324 del audio original y NISQAv2 Coloration de 4.171 frente a 4.099, ademas de una relacion de duracion de 1.026x. No se documentan tecnicas de decodificacion especulativa, atencion lineal ni otros mecanismos concretos.

## Capacidades

- Sintesis de voz en tamil (texto a audio) con voz femenina identificada como Meera.
- Generacion en streaming con baja latencia, pensada para conversaciones en tiempo real.
- Inferencia en CPU sin GPU, con huella de aproximadamente 240 MB y bajo uso de RAM por proceso.
- Salida de audio a 24 kHz, PCM de 16 bits con signo y mono, compatible con conversiones a 8 kHz para telefonia e IVR.
- Aplicaciones especificas declaradas: avisos de OTP, recordatorios de pago/EMI, confirmaciones de cita y respuestas de atencion al cliente.
- No se documentan capacidades de clonacion de voz, control de emociones, adaptacion por locutor ni otros idiomas distintos del tamil.
- No es un modelo generativo de texto: no ofrece tool calling, razonamiento ni modos de pensamiento.

## Casos de uso

- Atencion al cliente telefonica en tamil: el modelo puede leer respuestas del agente virtual en llamadas entrantes y salientes, con la ventaja de no requerir GPU en el servidor de voz.
- Recordatorios de cuotas y pagos (EMI, tarjetas, prestamos): las muestras publicadas cubren explicitamente cifras y fechas de pago, utiles para flujos de cobranza automatizada.
- Advertencias de seguridad OTP: la model card demuestra frases con digitos y avisos de no compartir codigos, adecuado para verificaciones en banca y fintech.
- Confirmaciones de cita y logistica: lectura de fecha y hora en llamadas de confirmacion, con cadencia conversacional declarada.
- Centralita virtual (IVR): generacion de menus y mensajes de espera con salida a 24 kHz reescalable a 8 kHz para troncales telefonicas.
- Despliegue en edge o en instalaciones locales: equipos con dos nucleos de CPU pueden ejecutar el modelo, lo que permite atender volumen moderado sin infraestructura GPU.
- Generacion de audio para contenidos en tamil: narracion de avisos, anuncios o mensajes corporativos sobre servidores baratos, siempre que se disponga de acceso a los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente metricas de calidad de voz frente a la grabacion original:

| Metrica | Grabacion original | Vani TTS (Meera) | Diferencia |
|---|---|---|---|
| Similitud de hablante (WavLM-SV) | — | 0.9547 | 95.5% de coincidencia |
| NISQA-TTS (MOS / 5.0) | 4.324 | 4.456 | +0.132 |
| NISQAv2 Coloration (/ 5.0) | 4.099 | 4.171 | +0.072 |
| Relacion de duracion (pacing) | 1.000x | 1.026x | Dentro del 3% |

## Requisitos de hardware

- Huella declarada de aproximadamente 240 MB; el autor indica inferencia sobre 2 nucleos fisicos de CPU y cero coste de GPU.
- VRAM estimada: no aplica (modelo orientado a CPU); el consumo de RAM no se detalla.
- GPU recomendadas: no disponible; la model card planteala ejecucion en CPU como ventaja principal.
- No hay informacion sobre ejecucion en GPUs de consumo (RTX 4090 u otras), aunque probablemente sea posible; no se confirma.
- Opciones de despliegue: API de streaming y paquete autoalojado para CPU ofrecidos por VaniAgent; no se listan integraciones con vLLM, llama.cpp, Ollama ni TGI, y los pesos no estan en el repositorio.
- Latencia y throughput: solo se afirma que es mas rapido que el tiempo real, pero sin cifras del tipo factor de tiempo real, ms por caracter o concurrencia por nucleo.

## Comparativa con modelos similares

No se han facilitado datos de modelos comparables en la informacion disponible. A modo de referencia generica, la comparativa con alternativas tamil TTS como Coqui XTTS-v2, IndicTTS o Amazon Polly (tamil) no puede establecerse sin datos verificados en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Vani TTS — Tamil (Meera) | No disponible (~240 MB) | No aplica (TTS) | CC-BY-4.0 (acceso comercial via autor) | Muestras publicas; pesos no descargables | CPU, streaming, tamil, voz femenina |
| Alternativas tamil TTS | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Los pesos no estan en Hugging Face: el repositorio contiene solo muestras de audio; hay que solicitar acceso en vaniagent.com para inferencia real.
- La licencia CC-BY-4.0 figura en los metadatos, pero la model card condiciona el uso comercial de la voz y los pesos a un proceso de licencia con el autor; conviene verificar terminos antes de produccion.
- Solo soporta tamil; cualquier otra lengua no esta cubierta.
- El tamil tiene variantes regionales y registros; no se documenta la cobertura dialectal del fine-tuning.
- Al ser un modelo TTS, la calidad depende de la normalizacion del texto de entrada (numeros, siglas, nombres propios en latin); no se describen reglas de normalizacion.
- Las metricas publicadas se obtuvieron sobre 8 frases retenidas en FP32 sobre CPU; no hay evaluaciones en produccion, con llamadas reales ni bajo concurrencia.
- No se publica informacion sobre sesgos de hablante, robustez ante ruido, comportamiento en codigo-mixto (tamil-ingles) ni alucinacion de contenido (en TTS se traduce en prosodia o pronunciacion erroneas).
- Faltan datos de seguridad, sesgos y limitaciones legales del dataset de grabacion de la voz original.
- Al tratarse de un modelo recien publicado (0 descargas y 0 me gusta en Hugging Face), no existe validacion independiente de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-ta-meera
- Modelo base: https://huggingface.co/Thanushttk/pocket-tts-multilingual
- Sitio web del autor: https://vaniagent.com
- Muestras de audio publicadas en el repositorio: https://huggingface.co/VaniAgent/vani-tts-ta-meera/resolve/main/samples/greeting_emi.wav , payment_confirm.wav, otp_security.wav, helpline_callback.wav, appointment_time.wav, short_ack.wav
- Otros modelos de la familia VaniAgent en Hugging Face: https://huggingface.co/VaniAgent (voces en hindi: Nivedita, Charvi, Ananya, Arjun, Kavya)
