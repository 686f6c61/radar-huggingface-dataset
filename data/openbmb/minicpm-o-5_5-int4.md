# openbmb/MiniCPM-o-5_5-int4

## Resumen

MiniCPM-o 5.5 int4 es la version cuantizada a INT4 del modelo omni-modal MiniCPM-o 5.5, desarrollado por OpenBMB. Se trata de un modelo de arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos (35B-A3B), disenado como agente omni-modal nativo full-duplex: procesa video y audio en directo mientras habla, razona y ejecuta herramientas sobre una misma linea temporal.

La version int4 aplica cuantizacion RTN W4A16 mediante compressed-tensors y llm-compressor, reduciendo el peso del repositorio a 25,5 GB y permitiendo inferencia local con menor huella de memoria. El modelo implementa decodificacion especulativa de expertos (Lookahead Expert Scheduling 2.0) que, segun la model card, reduce el uso de memoria un 82% (de 42,4 a 7,58 GiB) y la latencia P95 de decision a nivel de fotograma de 2,28 s a 0,88 s, habilitando interaccion full-duplex en tiempo real en un iPad M4.

Es relevante ahora porque combina capacidades omni-modales (vision, audio y voz) con tool calling nativo en modo full-duplex bajo licencia Apache 2.0, un nicho historicamente dominado por modelos propietarios como Gemini Live o Doubao-Seed-Realtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (35B-A3B) omni-modal full-duplex, con modulos de vision y audio (custom_code) |
| Parametros totales | 35.000 millones (segun model card: 35B-A3B) |
| Parametros activos | 3.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 RTN W4A16 (compressed-tensors, llm-compressor); pesos BF16 disponibles en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, compressed-tensors |

## Arquitectura y entrenamiento

MiniCPM-o 5.5 emplea una arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos, extendida con codificadores de vision y audio para conformar un modelo any-to-any. La innovacion central es OmniAgent-Flow: mediante multiplexacion por division temporal (TDM) intercala percepcion continua de video y audio, generacion de voz, razonamiento de longitud variable y ejecucion de herramientas en una unica linea temporal, permitiendo que el modelo siga percibiendo y conversando mientras las herramientas se ejecutan y reaccione a interrupciones del usuario (barge-in).

En el plano de la inferencia, Lookahead Expert Scheduling 2.0 (LES 2.0) extiende la planificacion anticipada de expertos entre capas desde la decodificacion hasta la fase de prefill, reduciendo la latencia de decision a nivel de fotograma. El modelo base se distribuye en BF16; esta variante int4 se ha generado con llm-compressor en formato compressed-tensors. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Comprension y generacion omni-modal: vision (imagen y video en directo), audio y voz.
- Interaccion full-duplex nativa: percepcion continua de video y audio mientras habla y razona.
- Generacion de voz y conversacion en tiempo real con gestion de turnos y barge-in.
- Tool calling / function calling nativo en modo full-duplex (OmniAgent-Flow).
- Ejecucion de agentes en primer y segundo plano en paralelo: CPM-o Desktop desacopla la interaccion full-duplex de baja latencia de la ejecucion asincrona en segundo plano, con integracion de agentes como Codex y Claude Code mediante AgentBus y memoria compartida.
- Razonamiento de longitud variable y modo de pensamiento (etiquetas think).
- Paradigma DuFlex: percepcion, turn-taking y politicas de accion configurables mediante prompts conductuales y esquemas de herramientas, sin maquinas de estados externas.
- Capacidades de vision-lenguaje y razonamiento general preservadas respecto al modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de atencion al cliente en tiempo real: el modelo mantiene conversacion de voz full-duplex, detecta interrupciones del usuario y, mientras habla, consulta sistemas internos mediante tool calling sin bloquear la conversacion.
- Agente de escritorio con vision: CPM-o Desktop permite al modelo observar la pantalla en directo, interpretar el contexto visual y despachar tareas a agentes de codigo en segundo plano (Codex, Claude Code) sin interrumpir la interaccion en primer plano.
- Analisis de video en directo con acciones: en videovigilancia o inspeccion industrial, el modelo percibe el stream de video, decide cuando actuar silenciosamente y emite alertas habladas o estructuradas segun el esquema de DuFlex.
- Automatizacion de tareas administrativas con audio y pantalla: el modelo transcribe y comprende una llamada o reunion mientras consulta y actualiza sistemas via function calling, adaptandose a cambios de intencion en tiempo real.
- Robotica y sistemas embebidos interactivos: con LES 2.0 y la huella reducida de la cuantizacion int4, puede ejecutarse en dispositivos como un iPad M4 para interaccion local de baja latencia (P95 de 0,88 s por fotograma).
- Evaluacion y prototipado de agentes omni-modales: DuFlex permite definir que monitoriza el modelo, cuando habla o actua y si la salida es voz o UI estructurada, util para prototipar productos conversacionales sin infraestructura de maquinas de estados.
- Accesibilidad: asistente que describe el entorno mediante vision en directo y responde por voz en full-duplex, con capacidad de ejecutar acciones (por ejemplo, abrir aplicaciones) mediante tool calling.

## Benchmarks y rendimiento

Datos publicados en la model card para MiniCPM-o 5.5 (modelo base; la variante int4 no reporta metricas propias):

| Benchmark | MiniCPM-o 5.5 | Doubao-Seed-Realtime-1.0 | GPT-Live-1 | Gemini 4 Live |
|---|---|---|---|---|
| Omni-StreamingEval | 76,6 | no disponible | no disponible | no disponible |
| FDB v1.5 | 86,4 | 61,5 | 80,1 | no disponible |
| FDB v3 | 60,0 | no disponible | no disponible | 59,0 |

La model card indica SOTA entre modelos omni-modales de menos de 100.000 millones de parametros. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad fundacional en formato numerico.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio int4 ocupa 25,5 GB en disco; la model card cita una huella de memoria de 7,58 GiB con LES 2.0 y optimizaciones on-device. La VRAM exacta de inferencia no esta disponible.
- GPU recomendadas: no disponibles de forma explicita; la model card menciona adaptaciones day-0 para Huawei Ascend, Intel, MetaX y Houmo AI, y soporte multi-chip via FlagOS (FlagRelease).
- Consumer GPU: cabe en un iPad M4 segun la model card; la viabilidad en GPUs de consumo (por ejemplo, RTX 4090 con 24 GB) no se confirma en la informacion disponible.
- Opciones de despliegue: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp y llama.cpp-omni; tambien transformers con custom_code.
- Latencia y throughput: P95 de decision a nivel de fotograma de 0,88 s en iPad M4 con LES 2.0 (frente a 2,28 s sin optimizar). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 int4 | 35B-A3B (MoE) | no disponible | Si, nativo | Apache 2.0 | Hugging Face (ONNX, safetensors, compressed-tensors) |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | Si (realtime) | propietaria | API |
| GPT-Live-1 | no disponible | no disponible | Si (live) | propietaria | API |
| Gemini 4 Live | no disponible | no disponible | Si (live) | propietaria | API |

En FDB v1.5, MiniCPM-o 5.5 obtiene 86,4 frente a 61,5 de Doubao-Seed-Realtime-1.0 y 80,1 de GPT-Live-1; en FDB v3 obtiene 60,0 frente a 59,0 de Gemini 4 Live. El resto de parametros de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; en un modelo MoE de 3.000 millones de parametros activos el riesgo existe y debe mitigarse con verificacion externa en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no asumir cobertura multilingue mas alla de lo que se valide.
- Licencia: Apache 2.0, permisiva para uso comercial; sin embargo, el modelo usa custom_code y dependencias propias (transformers custom), por lo que debe revisarse la compatibilidad del codigo de modelado en despliegues.
- Cuantizacion: esta variante es INT4 RTN W4A16 generada sin datos de calibracion de la model card; no se reportan degradaciones de calidad respecto al BF16, pero deben evaluarse en la propia tarea antes de produccion.
- El modelo base BF16 es la referencia para evaluacion y pesos completos; para casos de sensibilidad a precision usar el base.
- Datos incompletos en la ficha (contexto, idiomas, parametros no verificados): conviene consultar la model card del modelo base antes de decidir.
- La interaccion full-duplex en tiempo real exige latencias muy bajas y, segun la model card, el rendimiento citado se midio con LES 2.0; sin esa optimizacion la latencia P95 puede llegar a 2,28 s por fotograma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/openbmb/MiniCPM-o-5_5-int4
- Modelo base BF16: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Model card en chino: https://huggingface.co/openbmb/MiniCPM-o-5_5/blob/main/README_zh.md
- GitHub: https://github.com/OpenBMB/MiniCPM-o
- Documentacion de DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Playground global: https://platform.modelbest.ai/playground/duplex
- Playground China: https://platform.modelbest.cn/playground/duplex
- Guia de API global: https://platform.modelbest.ai/console/docs/api/o5_5
- Guia de API China: https://platform.modelbest.cn/console/docs/api/o5_5
- Paper relacionado: https://arxiv.org/abs/2604.27393
- Paper relacionado: https://arxiv.org/abs/2509.18154
- Paper relacionado: https://arxiv.org/abs/2408.01800
