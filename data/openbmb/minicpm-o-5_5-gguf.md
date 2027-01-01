# openbmb/MiniCPM-o-5_5-gguf

## Resumen

MiniCPM-o 5.5 es un modelo omnicanal (any-to-any) desarrollado por OpenBMB, presentado como el primer agente omnicanal nativo en full-duplex. Se construye sobre una arquitectura MoE de 35B parametros totales con 3B activos (35B-A3B), lo que le permite procesar flujos de video y audio en directo mientras habla, razona y ejecuta acciones de forma concurrente. Esta ficha cubre la version GGUF (llama.cpp) de los pesos, publicada en el repositorio openbmb/MiniCPM-o-5_5-gguf.

La relevancia del modelo radica en la integracion de percepccion multimodal continua con tool calling nativo mediante multiplexacion por division temporal (TDM), que intercala percepcion, generacion de habla, razonamiento y ejecucion de herramientas en una linea temporal unificada. Ademas, introduce el paradigma DuFlex para hacer configurables las politicas de percepcion, toma de turno y accion, y propone la ejecucion paralela de agentes en primer y segundo plano a traves de CPM-o Desktop.

El repositorio GGUF facilita la inferencia cuantizada en llama.cpp y llama.cpp-omni, con un tamano de repo de 220,0 GB y un total de 405.111 descargas y 188 likes en el momento de la consulta. El modelo base en BF16 esta disponible en openbmb/MiniCPM-o-5_5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 35B-A3B segun la model card |
| Parametros totales | 16.288.936.576 (metadatos del Hub); la model card indica 35B-A3B |
| Parametros activos | 3B (segun la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones de llama.cpp); no se detallan niveles concretos en la informacion disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en BF16 esta en openbmb/MiniCPM-o-5_5 |

## Arquitectura y entrenamiento

MiniCPM-o 5.5 emplea una arquitectura MoE con 35B parametros totales y 3B activos (35B-A3B). El modelo es any-to-any: procesa y genera texto, audio y vision dentro de un mismo bucle de interaccion. La innovacion principal es la multiplexacion por division temporal (TDM), que permite intercalar en una unica linea temporal la percepcion continua de video y audio, la generacion de habla, el razonamiento de longitud variable y la ejecucion de herramientas. Sobre esta base, el modelo extiende Omni-Flow a OmniAgent-Flow para tool calling nativo en full-duplex.

En el plano de eficiencia, Lookahead Expert Scheduling 2.0 (LES 2.0) extiende la planificacion de expertos con lookahead entre capas desde la decodificacion hasta la fase de prefill. Combinado con optimizaciones de memoria y cuantizacion on-device, la model card reporta una reduccion del 82 % en huella de memoria (de 42,4 a 7,58 GiB) y una latencia P95 de decision a nivel de frame de 2,28 s a 0,88 s, habilitando interaccion full-duplex local en tiempo real en un M4 iPad.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto con razonamiento de longitud variable.
- Percepcion continua de video y audio en directo (full-duplex).
- Generacion de habla (text-to-speech) integrada en el bucle de interaccion.
- Tool calling / function calling nativo en modo full-duplex mediante OmniAgent-Flow.
- Ejecucion de agentes multi-paso con soporte de interrupcion del usuario (barge-in) y cambios de intencion en tiempo real.
- Paradigma DuFlex para configurar politicas de percepcion, toma de turno y accion mediante streams de contexto multimodal, prompts de comportamiento y esquemas de herramientas, sin maquinas de estado externas.
- Ejecucion paralela de agentes en primer y segundo plano mediante AgentBus y memoria compartida (CPM-o Desktop), con integracion de agentes externos como Codex y Claude Code.
- Comprension audio y omnicanal de primer nivel en la categoria sub-100B segun la model card.
- Capacidades de vision-lenguaje general y razonamiento preservadas.

## Casos de uso

- Asistente de voz en tiempo real con vision: el modelo procesa simultaneamente el flujo de camara y microfono mientras responde hablando, adecuado para soporte tecnico por videollamada donde el agente debe ver el dispositivo del usuario y conversar a la vez.
- Atencion al cliente con interrupcion natural: gracias al full-duplex y a la adaptacion a barge-in, el usuario puede interrumpir al agente en cualquier momento y el modelo reajusta el turno sin reiniciar la conversacion.
- Agente de escritorio con tareas en segundo plano: con CPM-o Desktop, el modelo atiende conversacion en primer plano mientras despacha tareas largas a agentes de codigo como Codex o Claude Code, actualizandolas o cancelandolas sin bloquear el dialogo.
- Automatizacion de call centers con tool calling: el modelo puede invocar APIs de gestion de tickets o CRM mientras mantiene la conversacion de voz, usando OmniAgent-Flow para intercalar percepcion, habla y ejecucion de herramientas.
- Asistencia en entornos accesibles o de campo: la inferencia local full-duplex en dispositivos como un M4 iPad, con 7,58 GiB de huella de memoria reportados con LES 2.0, permite asistencia visual y auditiva en tiempo real sin conexion a la nube.
- Analisis de video en directo con descripcion hablada: el modelo puede narrar y responder preguntas sobre un stream de video mientras resume y razona sobre lo observado, util para monitorizacion o retransmisiones asistidas.
- Interaccion multimodal configurable con DuFlex: desarrolladores pueden definir que monitorea el modelo, cuando habla de forma proactiva o actua en silencio, y si la salida se renderiza como voz o como interfaz estructurada.

## Benchmarks y rendimiento

Los datos disponibles en la model card se centran en evaluacion full-duplex. No se han publicado en la informacion disponible tablas numericas completas de benchmarks clasicos (MMLU, HumanEval, GSM8K); la model card remite a imagenes de tablas y graficos de radar no transcritos.

| Benchmark | MiniCPM-o 5.5 | Comparable citado | Comparable citado | Comparable citado |
|---|---|---|---|---|
| Omni-StreamingEval | 76,6 | Doubao-Seed-Realtime-1.0: 61,5 | GPT-Live-1: 80,1 | Gemini 4 Live: no disponible para esta metrica |
| FDB v1.5 | 86,4 | no disponible | no disponible | no disponible |
| FDB v3 | 60,0 | Doubao-Seed-Realtime-1.0: no disponible | GPT-Live-1: no disponible | Gemini 4 Live: 59,0 |

La model card afirma que el modelo alcanza SOTA entre modelos omnicanales por debajo de 100B parametros, con 76,6 en Omni-StreamingEval, 86,4 en FDB v1.5 y 60,0 en FDB v3, y cita comparaciones con Doubao-Seed-Realtime-1.0 (61,5), GPT-Live-1 (80,1) y Gemini 4 Live (59,0), cada una correspondiente a metricas distintas.

## Requisitos de hardware

- Huella de memoria reportada con LES 2.0 y optimizaciones on-device: 7,58 GiB (frente a 42,4 GiB sin dichas optimizaciones).
- Inferencia real-time local validada en M4 iPad segun la model card, con latencia P95 de decision de frame de 0,88 s.
- GPU recomendadas para el modelo base BF16: no disponibles en la informacion proporcionada.
- Cabida en GPU consumer: el modelo cuantizado en GGUF con las optimizaciones LES 2.0 cabe en dispositivos con 7,58 GiB de huella nominal; no se detallan modelos concretos de GPU ni niveles de cuantizacion especificos.
- Opciones de despliegue: llama.cpp, llama.cpp-omni, vLLM, vLLM-Omni, SGLang-Omni; adaptaciones day-0 a Huawei Ascend, Intel, MetaX y Houmo AI, con soporte multichip adicional via FlagOS (FlagRelease).
- Latencia y throughput: P95 de decision a nivel de frame de 0,88 s con LES 2.0; resto de metricas de latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 | 35B-A3B (16,29B en metadatos del Hub en la version GGUF) | No disponible | Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0 | Apache 2.0 | Pesos BF16 y GGUF en Hugging Face; playground y API via ModelBest |
| Doubao-Seed-Realtime-1.0 | No disponible | No disponible | Omni-StreamingEval 61,5 | No disponible | Servicio propietario |
| GPT-Live-1 | No disponible | No disponible | Omni-StreamingEval 80,1 | No disponible | Servicio propietario |
| Gemini 4 Live | No disponible | No disponible | FDB v3 59,0 | No disponible | Servicio propietario |

## Limitaciones y advertencias

- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y de las herramientas asociadas (DuFlex, CPM-o Desktop) para conocer condiciones adicionales.
- El repo GGUF no detalla los niveles de cuantizacion disponibles ni la degradacion de calidad esperable; conviene validar calidad por cuantizacion antes de usar en produccion.
- No se especifican los idiomas soportados en la informacion disponible, por lo que el rendimiento multilingue no esta garantizado.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- La discrepancia entre los 35B-A3B reportados en la model card y los 16.288.936.576 parametros de los metadatos del Hub debe verificarse antes de dimensionar despliegues.
- El modo full-duplex y el tool calling continuo requieren infraestructura de streaming y latencia controlada; en hardware sin las optimizaciones LES 2.0 la huella de memoria reportada sube de 7,58 a 42,4 GiB.
- El modelo esta disenado para interaccion en tiempo real; los benchmarks disponibles cubren sobre todo la dimension full-duplex y faltan datos numericos completos de capacidades pilares como texto o vision general.

## Enlaces

- Repositorio GGUF: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Modelo base BF16: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM-o
- Documentacion DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog OpenBMB: https://openbmb.cn/en/model/minicpm-o-5-5
- Playground global: https://platform.modelbest.ai/playground/duplex
- Playground CN: https://platform.modelbest.cn/playground/duplex
- Guia de API global: https://platform.modelbest.ai/console/docs/api/o5_5
- Guia de API CN: https://platform.modelbest.cn/console/docs/api/o5_5
- Paper arXiv 2604.27393: https://arxiv.org/abs/2604.27393
- Paper arXiv 2509.18154: https://arxiv.org/abs/2509.18154
- Paper arXiv 2408.01800: https://arxiv.org/abs/2408.01800
