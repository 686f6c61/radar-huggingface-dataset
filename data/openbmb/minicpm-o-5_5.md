# openbmb/MiniCPM-o-5_5

## Resumen

MiniCPM-o 5.5 es un modelo omnicanal (any-to-any) desarrollado por OpenBMB, presentado como el primer agente omnicanal nativo en full-duplex. Se construye sobre una arquitectura MoE de 35B de parámetros totales con 3B activos (35B-A3B), lo que permite procesar y generar simultáneamente vídeo, audio y texto mientras razona y ejecuta herramientas. Su propuesta principal es extender la interacción full-duplex de la conversación al uso autónomo de herramientas: el modelo percibe flujos continuos de vídeo y audio mientras habla, razona y actúa en una línea temporal unificada.

El modelo destaca por su soporte de OmniAgent-Flow, un esquema de multiplexación por división temporal (TDM) que intercala percepción continua, generación de voz, razonamiento de longitud variable y ejecución de herramientas, adaptándose en tiempo real a interrupciones del usuario y cambios de intención. Incluye además DuFlex, un paradigma de interacción full-duplex configurable mediante prompts de comportamiento y esquemas de herramientas, y CPM-o Desktop, que desacopla la interacción en primer plano de la ejecución asíncrona en segundo plano.

Es relevante ahora porque combina rendimiento SOTA en modelos omnicanal por debajo de 100B parámetros con inferencia local de baja latencia gracias a optimizaciones de programación de expertos (LES 2.0), que reducen la huella de memoria un 82% y la latencia P95 de decisión a nivel de fotograma de 2,28 s a 0,88 s, permitiendo interacción full-duplex en un iPad con chip M4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (35B-A3B), multimodal omnicanal full-duplex |
| Parámetros totales | 35.944.829.138 (~35,9B) |
| Parámetros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se mencionan optimizaciones de cuantización on-device, sin detallar tipos) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

MiniCPM-o 5.5 utiliza una arquitectura Mixture of Experts (MoE) con 35,9B de parámetros totales y aproximadamente 3B activos por token (35B-A3B). El modelo es omnicanal y full-duplex nativo: procesa vídeo, audio y texto de forma continua y genera simultáneamente voz y texto, integrando razonamiento y ejecución de herramientas en una única línea temporal mediante multiplexación por división temporal (TDM). Esta arquitectura permite que el modelo siga percibiendo la escena y conversando mientras las herramientas se ejecutan, adaptándose dinámicamente a interrupciones del usuario.

El entrenamiento combina capacidades de visión-lenguaje, audio y razonamiento, aunque la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Como innovaciones técnicas destacables, incorpora Lookahead Expert Scheduling 2.0 (LES 2.0), que extiende la programación anticipada de expertos entre capas desde la decodificación hasta la fase de prefill, reduciendo la memoria de 42,4 a 7,58 GiB y la latencia P95 de 2,28 s a 0,88 s. También introduce DuFlex para controlar la percepción en tiempo real, el turn-taking y las políticas de acción mediante configuración ligera, y AgentBus junto con memoria compartida para la ejecución paralela de agentes en primer y segundo plano.

## Capacidades

- Generación de texto y razonamiento multimodal (visión-lenguaje y audio-lenguaje).
- Comprensión de vídeo y audio en streaming continuo.
- Generación de voz (speech) y texto de forma simultánea (full-duplex).
- Tool calling / function calling nativo en modo full-duplex, con ejecución intercalada en la línea temporal.
- Soporte de agentes autónomos y razonamiento multi-paso (OmniAgent-Flow).
- Interacción full-duplex configurable mediante DuFlex (percepción, turn-taking y políticas de acción dirigibles).
- Ejecución paralela de agentes en primer plano y segundo plano (CPM-o Desktop con AgentBus y memoria compartida).
- Capacidades multilingües limitadas a inglés y chino.
- Modo de razonamiento de longitud variable (variable-length reasoning).
- Adaptación dinámica a interrupciones del usuario (barge-in) y cambios de intención.

## Casos de uso

- Asistentes de voz en tiempo real con vídeo: el modelo puede gestionar conversaciones full-duplex mientras analiza un flujo de vídeo en directo, respondiendo por voz sin bloquear la percepción de la escena, lo que lo hace adecuado para atención en videollamadas o soporte remoto.
- Agentes autónomos con herramientas en streaming: gracias a OmniAgent-Flow y al tool calling full-duplex, el modelo puede ejecutar herramientas (búsquedas, APIs, acciones en UI) mientras sigue conversando y percibiendo el entorno, útil en asistentes operativos que no pueden pausar la interacción.
- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con percepción continua de audio y vídeo, adaptándose a interrupciones del usuario y cambios de intención en tiempo real.
- Automatización de escritorio con agentes en segundo plano: mediante CPM-o Desktop, integra agentes como Codex o Claude Code para despachar tareas de larga duración sin bloquear la conversación en primer plano, adecuado para flujos de trabajo de desarrollo asistido.
- Interfaces de accesibilidad en dispositivo: con inferencia local de baja latencia (P95 de 0,88 s en iPad M4), el modelo puede ofrecer interacción por voz y vídeo en tiempo real para personas con discapacidad visual o auditiva.
- Análisis de reuniones y videollamadas: procesa audio y vídeo en streaming para transcribir, resumir y ejecutar acciones (crear tareas, enviar correos) mientras la reunión continúa.
- Robótica y agentes físicos de baja latencia: su capacidad de percepción continua y acción intercalada permite controlar dispositivos o robots que requieren reacción en tiempo real ante eventos visuales y auditivos.
- Generación de contenido multimodal interactivo: creación de experiencias where el usuario habla, muestra objetos por cámara y recibe respuestas habladas y visuales estructuradas (UI) en tiempo real.

## Benchmarks y rendimiento

| Benchmark | MiniCPM-o 5.5 | Doubao-Seed-Realtime-1.0 | GPT-Live-1 | Gemini 4 Live |
|---|---|---|---|---|
| Omni-StreamingEval | 76,6 | 61,5 | no disponible | no disponible |
| FDB v1.5 | 86,4 | no disponible | 80,1 | no disponible |
| FDB v3 | 60,0 | no disponible | no disponible | 59,0 |

La model card indica que MiniCPM-o 5.5 alcanza SOTA entre modelos omnicanal por debajo de 100B parámetros, con las puntuaciones anteriores en Omni-StreamingEval, FDB v1.5 y FDB v3. No se han publicado en la información disponible resultados numéricos de benchmarks de visión-lenguaje, lenguaje o audio aparte de las tablas en imagen referenciadas (simplex_table_1 y simplex_table_2), cuyos valores no se detallan en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene ~35,9B parámetros totales y ~3B activos, y la model card menciona una reducción de huella de memoria de 42,4 a 7,58 GiB mediante LES 2.0 y optimizaciones on-device.
- GPU recomendadas: no disponible de forma explícita; se menciona ejecución en iPad con chip M4 y adaptaciones day-0 para Huawei Ascend, Intel, MetaX y Houmo AI, con soporte multi-chip vía FlagOS (FlagRelease).
- Compatibilidad con GPU de consumo: no disponible de forma explícita; la reducción a 7,58 GiB sugiere viabilidad en hardware de gama alta de consumo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp y llama.cpp-omni; también transformers y ONNX según los tags del repositorio.
- Latencia y throughput: latencia P95 de decisión a nivel de fotograma de 0,88 s (frente a 2,28 s antes de LES 2.0); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Omni-StreamingEval / FDB v1.5 / FDB v3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 | 35B-A3B (MoE) | no disponible | 76,6 / 86,4 / 60,0 | Apache 2.0 | Hugging Face, GitHub |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | 61,5 / no disponible / no disponible | no disponible | Propietario |
| GPT-Live-1 | no disponible | no disponible | no disponible / 80,1 / no disponible | no disponible | Propietario |
| Gemini 4 Live | no disponible | no disponible | no disponible / no disponible / 59,0 | no disponible | Propietario |

La comparativa se limita a los datos publicados en la model card; no se dispone de especificaciones de parámetros, contexto ni licencia de los modelos propietarios comparados.

## Limitaciones y advertencias

- Idiomas soportados limitados a inglés y chino; no se garantiza un rendimiento equivalente en castellano ni en otros idiomas.
- Longitud de contexto no disponible; no se puede evaluar su idoneidad para tareas de contexto muy largo.
- Riesgo de alucinación inherente a los modelos generativos multimodales, especialmente en percepción de vídeo y audio en streaming.
- Sesgos conocidos no documentados en la información proporcionada.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar los términos de los componentes de terceros y de los modelos de voz/visión integrados.
- El modo full-duplex y la ejecución de agentes en segundo plano requieren infraestructura adicional (DuFlex, CPM-o Desktop, AgentBus) para un despliegue completo.
- Los benchmarks publicados se centran en interacción full-duplex y omnicanal; no se detallan resultados numéricos de lenguaje, visión o audio en el texto disponible, por lo que la evaluación de capacidades fundamentales es parcial.
- La latencia de 0,88 s P95 corresponde a condiciones específicas de hardware (iPad M4) y optimizaciones on-device; no se garantiza en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM-o-5_5
- GitHub: https://github.com/OpenBMB/MiniCPM-o
- Blog: https://openbmb.cn/en/model/minicpm-o-5-5
- Documentación DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Playground global: https://platform.modelbest.ai/playground/duplex
- Playground CN: https://platform.modelbest.cn/playground/duplex
- Guía de API global: https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API CN: https://platform.modelbest.cn/console/docs/api/o5_5
- Paper 1: https://arxiv.org/abs/2604.27393
- Paper 2: https://arxiv.org/abs/2509.18154
- Paper 3: https://arxiv.org/abs/2408.01800
