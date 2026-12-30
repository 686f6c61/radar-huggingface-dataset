# VaniAgent/vani-tts-hi-ananya

## Resumen

Vani TTS — Hindi (Ananya) es un modelo de síntesis de voz (text-to-speech) en hindi e hinglish desarrollado por VaniAgent, afinado a partir de `Indus-Labs/indus-pocket-tts` y `saryps-labs/pocket-tts-hindi`. Su objetivo es dotar de voz femenina clara y ritmo rapido a agentes de voz en tiempo real que se ejecutan sobre CPU, sin necesidad de GPU, lo que lo hace adecuado para telefonia, call centers y flujos de atencion al cliente.

El modelo pesa unos 240 MB en FP32 (109,5 millones de parametros segun los metadatos del Hub), lo que permite desplegarlo en entornos con recursos muy limitados. Segun la model card, genera audio mas rapido que en tiempo real (RTF aproximado de 0,56 sobre dos nucleos de CPU) con un primer audio en 120-220 ms, y entrega PCM mono de 24 kHz y 16 bits, listo para remuestrear a 8 kHz en pipelines telefonicos.

Su relevancia actual radica en que demuestra que un TTS de calidad aceptable para produccion telefonica puede ejecutarse en CPU con memoria RAM modesta (unos 1,15 GB), reduciendo costes de infraestructura frente a soluciones dependientes de GPU. La licencia CC-BY-4.0 facilita el uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia pocket-tts; los metadatos no detallan la arquitectura interna) |
| Parametros totales | 109.502.146 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en safetensors; la model card reporta FP32) |
| Idiomas soportados | Hindi (hi) e ingles (en), con ejemplos en hinglish |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (libreria pocket-tts) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se trata de un afinamiento de `Indus-Labs/indus-pocket-tts` y `saryps-labs/pocket-tts-hindi`, ambos bajo licencia CC-BY-4.0, y se enmarca en la familia "pocket-tts", orientada a modelos TTS compactos para inferencia en CPU. El repositorio ocupa aproximadamente 0,2 GB y el modelo en FP32 pesa unos 240 MB.

Entre los datos de entrenamiento citados figura el corpus SYSPIN de hindi del SPIRE Lab del IISc Bangalore (CC-BY-4.0). La voz procede de grabaciones de estudio, segun describe el autor ("studio-sourced"). No se especifican en la informacion disponible el numero de horas de audio, el regimen de entrenamiento, ni si hubo etapas de RLHF o DPO (en el caso de TTS, tecnicas equivalentes de optimizacion perceptual),qii por lo que estos datos deben considerarse no disponibles. La model card reporta metricas de calidad perceptual (NISQA-TTS y NISQAv2) y de similitud de hablante (WavLM-SV) sobre un conjunto de 8 frases retenidas, lo que sugiere una evaluacion especifica de fidelidad respecto a la grabacion original.

## Capacidades

- Sintesis de voz femenina en hindi e hinglish con identidad de hablante estable (WavLM-SV de 0,9633 en la evaluacion del autor).
- Generacion en streaming con latencia de primer audio de 120-220 ms y RTF aproximado de 0,56 sobre dos nucleos de CPU.
- Lectura precisa de digitos: OTP de 4 y 6 cifras, numeros de helpline de 10 digitos (4,88 s en la linea de prueba), importes en rupias/lakh y horas.
- Salida de audio en PCM mono de 24 kHz y 16 bits, preparada para remuestreo a 8 kHz en telefonia.
- Ejecucion en CPU sin GPU, con requisitos de memoria RAM de aproximadamente 1,15 GB.
- Mezcla de hindi e ingles (hinglish) dentro de una misma frase, segun los ejemplos de la model card.
- No se documentan capacidades de clonacion de voz, control emocional, tool calling ni agentes; el modelo es exclusivamente un sistema TTS.

## Casos de uso

- Atencion al cliente telefonica en hindi: el modelo puede leer guiones de atencion, importes de EMI y confirmaciones en tiempo real sobre CPU, lo que permite desplegar agentes de voz en servidores sin GPU y con latencia de primer audio de 120-220 ms.
- Lectura de OTP y codigos de seguridad: la model card reporta buena diccion en cadenas de 4 y 6 digitos, adecuado para flujos de verificacion por telefono o SMS donde la inteligibilidad de los numeros es critica.
- Locuciones de helplines y numeros de 10 digitos: con 4,88 s para un numero completo, encaja en menus IVR y mensajes de espera donde se requiere una lectura rapida y clara.
- Notificaciones de pagos y recordatorios de EMI en hinglish: los ejemplos de la model card cubren frases mixtas hindi-ingles como "payment successful" o "WhatsApp", utiles en banca y fintech para clientes bilingues.
- Prompts de KYC y UPI en flujos automaticos: el modelo puede leer instrucciones sobre PIN, PAN y documentos en llamadas salientes o en asistentes de aplicacion movil.
- Recordatorios de citas y horarios: lectura de fechas y horas ("Appointment kal 10:30 baje hai") para sistemas de agenda y reservas por voz.
- Integracion en agentes conversacionales de bajo coste: al consumir unos 1,15 GB de RAM y funcionar en CPU, permite escalar instancias por servidor en despliegues de telefonia con muchos canales concurrentes.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (CPU, FP32):

| Metrica | Resultado |
|---|---|
| NISQA-TTS (MOS) | 3,470 / 5,0 |
| NISQAv2 Coloration | 3,979 / 5,0 |
| Consistencia de hablante (WavLM-SV) | 0,9633 (12/12 > 0,88) |
| Numero de helpline de 10 digitos | 4,88 s |
| Factor de tiempo real (2 nucleos CPU) | ~0,562 |
| Tamano del modelo | ~240 MB (FP32) |
| Formato de salida | 24 kHz, 16-bit PCM, mono |

Comparativa de fidelidad frente a la grabacion de estudio original, sobre 8 frases retenidas:

| Metrica | Grabacion original | Vani TTS (Ananya) | Diferencia |
|---|---:|---:|---:|
| Similitud de hablante (WavLM-SV) | — | 0,9692 (pico 0,9865) | Coincidencia casi identica |
| NISQA-TTS (MOS / 5,0) | 3,824 | 3,768 | -0,056 (98,5 % del original) |
| NISQAv2 Coloration (/ 5,0) | 4,296 | 3,990 | -0,306 |
| Ritmo (ratio de duracion) | 1,000x | 1,017x | Dentro del 1,7 % del ritmo humano |
| Tono mediano (F0) | 142,8 Hz | 142,2 Hz | Dentro de 0,6 Hz del tono humano |

No se han publicado resultados de benchmarks estandar (como MMLU, HumanEval o GSM8K) al no tratarse de un modelo de lenguaje, y no hay comparativas frente a otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta disenado para CPU. En FP32 ocupa unos 240 MB de pesos y requiere aproximadamente 1,15 GB de RAM en ejecucion.
- GPU recomendadas: no requerida. El autor indica explicitamente "zero GPU required"; no se reportan datos de rendimiento en GPU.
- Compatibilidad con GPU de consumo: no aplica como requisito; funciona en cualquier CPU moderna con al menos 1-2 GB de RAM disponible.
- Opciones de despliegue: libreria pocket-tts (indicada en los metadatos del Hub). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: primer audio en 120-220 ms; RTF aproximado de 0,562 sobre dos nucleos de CPU en FP32, lo que implica generar audio mas rapido que en tiempo real.
- Salida: PCM mono de 24 kHz y 16 bits, con remuestreo a 8 kHz documentado como apto para telefonia.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|
| VaniAgent/vani-tts-hi-ananya | 109,5 M | Hindi, ingles (hinglish) | CC-BY-4.0 | TTS CPU para agentes de voz y telefonia |
| VaniAgent/vani-tts-hi-nivedita | No disponible | Hindi, ingles | No disponible en la informacion | Voz femenina alternativa de la misma serie |
| VaniAgent/vani-tts-hi-charvi | No disponible | Hindi, ingles | No disponible en la informacion | Voz femenina alternativa de la misma serie |
| Indus-Labs/indus-pocket-tts | No disponible | No disponible | CC-BY-4.0 | Modelo base de la familia pocket-tts |
| saryps-labs/pocket-tts-hindi | No disponible | No disponible | CC-BY-4.0 | Modelo base TTS en hindi |

La comparacion con alternativas de otros proveedores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en el sentido de pronunciacion incorrecta de palabras poco frecuentes, nombres propios o mezclas hindi-ingles no vistas en entrenamiento; la model card no documenta tasas de error.
- La calidad perceptual reportada (NISQA-TTS de 3,470) es inferior a la de la grabacion original (3,824), con una caida de 0,306 en NISQAv2 Coloration.
- La evaluacion se realizo sobre solo 8 frases retenidas, una muestra pequena que limita la generalizacion de los resultados.
- Los benchmarks se midieron en CPU y FP32; no se reportan resultados en otras precisiones ni en GPU.
- Solo se soportan hindi e ingles (con mezcla hinglish); no hay datos sobre otros idiomas o acentos.
- No se documenta control de emociones, velocidad o estilo, ni clonacion de voz.
- La licencia CC-BY-4.0 exige atribucion a VaniAgent, Indus-Labs, saryps-labs y al corpus SYSPIN (IISc Bangalore SPIRE Lab) en usos derivados.
- No se especifican los datos de entrenamiento completos ni las condiciones de captura, lo que dificulta evaluar sesgos de hablante o dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recien publicado sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-hi-ananya
- Voces alternativas de la serie:
  - https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
  - https://huggingface.co/VaniAgent/vani-tts-hi-charvi
- Modelos base:
  - https://huggingface.co/Indus-Labs/indus-pocket-tts
  - https://huggingface.co/saryps-labs/pocket-tts-hindi
- Corpus citado: IISc Bangalore SPIRE Lab SYSPIN (CC-BY-4.0); no se proporciona URL directa en la informacion disponible.
- Demo HTML incluida en el repositorio: `demo.html` (archivo dentro del repo del modelo).
