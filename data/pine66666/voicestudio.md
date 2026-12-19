# pine66666/voicestudio

## Resumen

VoiceStudio-Edge es un sistema de agente de voz autonomo y "air-gapped" (sin conexion a la nube) orientado a produccion de audio y doblaje (ADR) sobre GPU de consumo con 8 GB de VRAM. Lo desarrolla Xiaotian Huang como artefacto de investigacion de un MSc en Inteligencia Artificial en la London Metropolitan University, bajo el repositorio `pine66666/voicestudio` en Hugging Face y el codigo fuente en GitHub (`pinelocalai/LocalAI-V3`).

No es un unico modelo de pesos, sino una cascada de componentes: ASR con Faster-Whisper en CTranslate2 (INT8), un LLM de dialogo de 4B en GGUF `Q4_K_M` con KV cache `q8_0`, un adaptador QLoRA 4-bit NF4 para condicionamiento afectivo (menos del 0,2 % de parametros) y sintesis de voz zero-shot con XTTS-v2 en streaming. El pipeline se orquesta mediante el protocolo MCP (version 2024-11-05) y anade una capa de seguridad biometrica en CPU (puerta de consentimiento CVCG y detector anti-clonado).

Su relevancia radica en la combinacion de latencia baja en hardware modesto (2,12 s de latencia de streaming, RTF 0,384, 6,15 GB de pico de memoria en 500 turnos sin OOM) con salvaguardas legales y eticas (marcado de agua RIFF `AI50`, deteccion de deepfakes y cumplimiento declarado del Art. 50 del EU AI Act y Art. 9 del UK GDPR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de multiples componentes: CTranslate2 Faster-Whisper (ASR), LLM de 4B en GGUF (dialogo), adaptador QLoRA 4-bit NF4 (emocion), XTTS-v2 (TTS zero-shot) |
| Parametros totales | No disponible de forma agregada; el LLM de dialogo es de 4B y el adaptador QLoRA representa menos del 0,2 % de parametros |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (LLM), KV cache `q8_0`, INT8 (ASR), 4-bit NF4 (QLoRA) |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | MIT para el codigo de orquestacion; XTTS-v2 bajo CPML (solo investigacion no comercial) |
| Formato de pesos | GGUF, safetensors (adaptador QLoRA), `.npz` (sonda anti-clonado) |
| Tamano del repositorio | 2,0 GB |
| Pipeline | text-to-speech |
| Libreria | f5-tts |
| Plataforma | Windows 10/11, CUDA, 8 GB+ VRAM |
| Python | 3.10 a 3.12 |

## Arquitectura y entrenamiento

El sistema sigue una metodologia de Design Science Research (DSRM) con arquitectura productor-consumidor: un `SentenceBuffer` y una `TTSQueue` de doble worker desacoplan la sintesis en GPU de la reproduccion, permitiendo streaming por frases. La verificacion de consentimiento biometrico (CVCG), la forense de vocoder Layer-0 y el enrutado dinamico de MCP se ejecutan en CPU sin consumo de VRAM (0,00 MB).

La parte de sintesis se apoya en XTTS-v2 para clonacion zero-shot, mientras que el condicionamiento afectivo usa un adaptador QLoRA de 4 bits NF4 entrenado con un pico de 4,62 GB de memoria. El LLM de razonamiento y dialogo es un modelo de 4B en GGUF `Q4_K_M`. El orquestador MCP inyecta de forma determinista un subconjunto de 3 a 5 herramientas dinamicas con un presupuesto de 3,0 s por ciclo ReAct asincrono. La sonda anti-clonado combina una CNN 1D Layer-0 con 5 caracteristicas DSP y marcado de agua RIFF `AI50`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO para los componentes base.

## Capacidades

- Reconocimiento automatico del habla (ASR) con Faster-Whisper en CTranslate2 e INT8.
- Sintesis de voz zero-shot con XTTS-v2 y streaming por frases.
- Condicionamiento emocional del habla mediante adaptador QLoRA 4-bit NF4 (F1 de 94,2 ± 0,8 %).
- Razonamiento y dialogo multi-turno con un LLM de 4B en GGUF.
- Orquestacion de herramientas mediante MCP (2024-11-05) con ReAct asincrono y enrutado dinamico de 3 a 5 herramientas.
- Puerta de consentimiento biometrico (CVCG) con umbrales `Sim >= 0,80` y `S_bio >= 0,75`.
- Deteccion anti-clonado y forense de deepfakes (interceptacion del 100 %, tasa de falsos positivos del 0,0 %).
- Marcado de agua de audio en cabecera RIFF `AI50`.
- Operacion completamente offline ("air-gapped") en Windows 10/11.
- Soporte multilingue limitado a ingles y chino.

## Casos de uso

- Doblaje automatico (ADR) en postproduccion audiovisual: el sistema permite reemplazar dialogos en peliculas o series sin enviar material confidencial a servicios en la nube, manteniendo el cumplimiento de NDA y evitando la fuga de huellas de voz biometricas.
- Agente de voz para atencion al cliente en entornos regulados: la cascada ASR + LLM 4B + TTS en streaming con 2,12 s de latencia permite conversaciones multi-turno locales en banca, sanidad o administracion publica sin salida de datos.
- Asistentes de voz en kioscos o dispositivos edge sin conectividad: con 6,15 GB de pico de VRAM y 0 OOM en 500 turnos, el sistema cabe en portatiles con RTX 5060 o similar y funciona en redes aisladas.
- Produccion de audiolibros y locuciones con control emocional: el adaptador QLoRA permite ajustar la emocion de la voz sintetizada (MOS 4,49) sin reentrenar el modelo TTS base.
- Verificacion forense de audio y deteccion de deepfakes: el modulo anti-clonado en CPU (aproximadamente 250 ms, 0,00 MB de VRAM) puede integrarse en pipelines de moderacion de contenido o peritaje judicial.
- Automatizacion de tareas con agentes MCP: el orquestador ReAct puede invocar herramientas locales (calendario, ficheros, APIs internas) con un ahorro declarado del 60,1 % al 78,6 % en coste de orquestacion.
- Sistemas de accesibilidad para personas con discapacidad visual o motora: la sintesis local de baja latencia permite interfaces habladas en equipos sin conexion.

## Benchmarks y rendimiento

Los resultados declarados corresponden a una verificacion de hipotesis parametrica (`alpha = 0,01`, potencia estadistica superior al 99,4 %) ejecutada en una NVIDIA GeForce RTX 5060 Laptop GPU de 8 GB.

| Metrica | Resultado VoiceStudio-Edge |
|---|---|
| Pico de memoria (H1) | 6,15 ± 0,04 GB, 0 OOM en 500 turnos |
| Latencia de streaming (H2) | 2,12 ± 0,41 s; 18,2x de aceleracion; RTF 0,384 |
| Interceptacion anti-clonado (H3) | 100 %, 0,0 % de falsos positivos, 0,00 MB de VRAM |
| Control afectivo (H4) | F1 de 94,2 ± 0,8 %, MOS 4,49 |
| Orquestacion MCP (H5) | 60,1 % a 78,6 % de ahorro, 100 % de precision de enrutado |
| Latencia de la puerta de consentimiento | 0,041 ms en CPU |
| Latencia del detector anti-clonado | Aproximadamente 250 ms en CPU |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER, MOS comparativo con otros TTS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,15 GB de pico en el escenario de referencia con cuantizacion GGUF `Q4_K_M`, KV cache `q8_0`, ASR INT8 y adaptador QLoRA 4-bit NF4.
- GPU recomendadas: NVIDIA GeForce RTX 5060 Laptop (8 GB) como plataforma validada; cualquier GPU CUDA con 8 GB o mas deberia ser compatible, aunque no se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo con 8 GB de VRAM; no se ha verificado en GPU integradas ni en CPU pura.
- Opciones de despliegue: el sistema es una aplicacion Python (3.10 a 3.12) para Windows 10/11 con CUDA; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque el LLM usa formato GGUF.
- Latencia y throughput: 2,12 s de latencia de streaming y RTF 0,384 (18,2x de aceleracion frente a la linea base); el orquestador MCP tiene un presupuesto de 3,0 s por ciclo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| VoiceStudio-Edge | LLM 4B + XTTS-v2 + Whisper | No disponible | MIT (codigo) + CPML (XTTS-v2) | Agente de voz completo offline |
| XTTS-v2 (solo) | No disponible | No disponible | CPML no comercial | TTS zero-shot multilingue |
| F5-TTS | No disponible | No disponible | MIT (segun repositorio) | TTS por flow matching |
| Whisper large-v3 (solo) | 1,55B | 30 s de audio | MIT | ASR |

La comparativa directa no esta disponible porque VoiceStudio-Edge no es un modelo unico sino un sistema compuesto; los datos de parametros y contexto de los componentes individuales no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia MIT solo cubre el codigo de orquestacion; los pesos de XTTS-v2 estan bajo CPML, restringidos a investigacion no comercial. Cualquier uso comercial requiere revisar y sustituir esos pesos.
- El sistema esta validado unicamente en Windows 10/11 con CUDA y una RTX 5060 Laptop de 8 GB; no hay evidencia publicada en Linux, macOS ni GPU de datacenter.
- Los idiomas soportados son solo ingles y chino; no hay soporte declarado para castellano ni otras lenguas.
- Los benchmarks presentados son internos (hipotesis H1 a H5) y no comparan con metricas estandar de la comunidad (WER, MOS comparativo, MMLU), lo que limita la evaluacion independiente.
- No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO, por lo que no se puede evaluar el sesgo de los componentes base.
- El modelo puede alucinar en el modulo de dialogo (LLM 4B) y en la generacion de respuestas; la puerta de consentimiento y el detector anti-clonado son salvaguardas, no garantias absolutas.
- El repositorio tiene 0 descargas y 2 likes, por lo que no existe validacion externa de la comunidad.
- La clonacion de voz no consentida esta prohibida por la documentacion del proyecto; el uso en produccion debe cumplir el EU AI Act Art. 50 y el UK GDPR Art. 9 segun declara el autor.

## Enlaces

- Hugging Face: https://huggingface.co/pine66666/voicestudio
- Repositorio GitHub: https://github.com/pinelocalai/LocalAI-V3
- Paper IEEE (PDF): ./paper/VoiceStudio-Edge_IEEE_Paper.pdf (en el repositorio)
- Licencia: ./LICENSE
- Aviso de licencias de terceros: ./docs/NOTICE.md
- Seguridad: ./docs/SECURITY.md
