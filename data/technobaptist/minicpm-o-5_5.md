# TechnoBaptist/MiniCPM-o-5_5

## Resumen

MiniCPM-o 5.5 es un modelo omni-modal de tipo any-to-any con arquitectura MoE de 35B parámetros totales y 3B activos (35B-A3B), desarrollado por OpenBMB y distribuido en este repositorio por el usuario TechnoBaptist bajo licencia Apache 2.0. Se presenta como el primer modelo agente omni-modal full-duplex nativo: procesa de forma continua streams de vídeo y audio en directo mientras habla, razona y ejecuta acciones sobre una línea temporal unificada.

El problema que resuelve es la interacción en tiempo real con capacidad de acción: frente a pipelines clásicos de ASR + LLM + TTS con máquinas de estados externas, MiniCPM-o 5.5 integra percepción, generación de voz, razonamiento de longitud variable y ejecución de herramientas mediante multiplexación por división de tiempo (TDM) en el flujo OmniAgent-Flow. Esto permite que el modelo siga percibiendo el entorno y conversando mientras las herramientas se ejecutan, adaptándose a interrupciones del usuario.

Es relevante por su rendimiento declarado en benchmarks de full-duplex (SOTA en modelos omni-modales de menos de 100B según el autor) y por sus optimizaciones de inferencia en dispositivo (Lookahead Expert Scheduling 2.0), que reducen la huella de memoria un 82% y la latencia P95 de decisión a nivel de fotograma de 2,28 s a 0,88 s, habilitando interacción local en un iPad M4. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y presenta pesos en formato safetensors y ONNX con un tamaño total de 73,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (35B-A3B), omni-modal con flujo full-duplex (OmniAgent-Flow, TDM) |
| Parametros totales | 35.944.829.138 (aproximadamente 35,9B) |
| Parametros activos | 3B (arquitectura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan optimizaciones de cuantizacion on-device sin detallar formatos) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

MiniCPM-o 5.5 emplea una arquitectura MoE (Mixture of Experts) de 35B parámetros totales con 3B activos por token, sobre la que se construye un sistema omni-modal que combina percepción de vídeo y audio, generación de voz y razonamiento. La innovación central es OmniAgent-Flow, una extensión de Omni-Flow que utiliza multiplexación por división de tiempo (TDM) para intercalar en una única línea temporal la percepción continua de vídeo y audio, la generación de habla, el razonamiento de longitud variable y la ejecución de herramientas.

El modelo incorpora además DuFlex, un paradigma de interacción full-duplex nativo que permite dirigir las políticas de percepción en tiempo real, toma de turno y acción mediante configuración de streams de contexto multimodal, prompts de comportamiento y esquemas de herramientas, sin necesidad de andamiaje de máquina de estados externa. En el plano de la eficiencia, Lookahead Expert Scheduling 2.0 (LES 2.0) extiende la planificación anticipada de expertos entre capas desde la decodificación hasta la fase de prefill. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y comprensión de lenguaje natural en inglés y chino.
- Comprensión vision-language: interpretación de imágenes y de vídeo en streaming continuo.
- Comprensión y generación de audio y habla (any-to-any), con interacción full-duplex nativa.
- Llamada a herramientas (tool calling) omni-modal nativa, integrada en la línea temporal de percepción y habla.
- Ejecución de agentes con razonamiento multi-paso y adaptación dinámica a interrupciones del usuario (barge-in) y cambios de intención.
- Interacción full-duplex simultánea: percepción, habla, razonamiento y acción en paralelo.
- Políticas de interacción configurables mediante DuFlex (qué monitoriza el modelo, cuándo habla de forma proactiva o actúa en silencio, si la salida es voz o interfaz estructurada).
- Ejecución paralela de agentes en primer plano y en segundo plano mediante CPM-o Desktop, con integración de agentes externos como Codex y Claude Code a través de AgentBus y memoria compartida.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo gestiona conversaciones full-duplex con detección de interrupciones del usuario y cambio de tema dinámico, generando voz de forma simultánea a la percepción del audio entrante, adecuado para atención telefónica o kioscos interactivos.
- Agentes que operan sobre vídeo en directo: monitorización de cámaras o retransmisiones donde el modelo describe, responde preguntas y ejecuta acciones mientras el flujo de vídeo continúa, gracias a la multiplexación TDM de percepción y acción.
- Automatización de escritorio con agentes paralelos: CPM-o Desktop despacha tareas largas en segundo plano (por ejemplo, tareas de codificación delegadas a Codex o Claude Code) sin bloquear la conversación en primer plano.
- Interacción local en dispositivo: la reducción de huella de memoria y latencia de LES 2.0 permite desplegar interacción full-duplex offline en hardware como un iPad M4, útil en entornos sin conectividad o con requisitos de privacidad.
- Atención al cliente multimodal: el modelo puede atender consultas combinando audio, vídeo e imágenes del cliente con llamadas a herramientas para consultar sistemas internos, manteniendo la conversación mientras se ejecutan las consultas.
- Interfaces conversacionales con salida estructurada: mediante DuFlex se puede configurar que las salidas se rendericen como UI estructurada en lugar de voz, habilitando asistentes que controlan paneles o formularios.
- Despliegue en infraestructura heterogénea china o mixta: con soporte day-0 para Huawei Ascend, Intel, MetaX y Houmo AI, además de vLLM, SGLang-Omni y llama.cpp, es adecuado para despliegues multi-chip mediante FlagOS.

## Benchmarks y rendimiento

| Benchmark | MiniCPM-o 5.5 | Doubao-Seed-Realtime-1.0 | GPT-Live-1 | Gemini 4 Live |
|---|---|---|---|---|
| Omni-StreamingEval | 76,6 | no disponible | no disponible | no disponible |
| FDB v1.5 | 86,4 | 61,5 | 80,1 | no disponible |
| FDB v3 | 60,0 | no disponible | no disponible | 59,0 |

Los datos anteriores proceden de la model card del autor, que sitúa a MiniCPM-o 5.5 como SOTA entre modelos omni-modales de menos de 100B parámetros en benchmarks de full-duplex. No se han publicado en la información disponible resultados numéricos de benchmarks de lenguaje general (MMLU, HumanEval, GSM8K) ni de vision-language, que en la model card aparecen únicamente como tablas en imagen sin valores extraíbles.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: el repositorio ocupa 73,2 GB entre safetensors y ONNX, por lo que la inferencia sin cuantizar requiere del orden de 72 GB o más de memoria (no disponible de forma explícita en la model card).
- El autor reporta una huella de memoria de 7,58 GiB (frente a 42,4 GiB) con LES 2.0 y optimizaciones on-device, lo que habilita despliegue local en un iPad M4.
- GPU de datacenter recomendadas: no disponibles explícitamente; por tamaño del modelo, se requieren varias GPU o GPU de gran capacidad de memoria para el modo sin cuantizar.
- Opciones de despliegue: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp y llama.cpp-omni; soporte day-0 para Huawei Ascend, Intel, MetaX y Houmo AI, con soporte multi-chip mediante FlagOS (FlagRelease).
- Latencia reportada: P95 de decisión a nivel de fotograma de 0,88 s con LES 2.0 (frente a 2,28 s).
- Throughput y latencia en GPU de datacenter: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 | 35,9B totales / 3B activos (MoE) | no disponible | Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0 | Apache 2.0 | Hugging Face (repositorio TechnoBaptist), código en OpenBMB/MiniCPM-o |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | FDB v1.5 61,5 | no disponible | no disponible |
| GPT-Live-1 | no disponible | no disponible | FDB v1.5 80,1 | no disponible | no disponible |
| Gemini 4 Live | no disponible | no disponible | FDB v3 59,0 | no disponible | no disponible |

Los modelos comparables citados en la model card son propietarios y apenas se dispone de sus parámetros, contexto o licencias en la información proporcionada; la comparación se limita a los valores de full-duplex publicados por el autor.

## Limitaciones y advertencias

- Idiomas soportados oficialmente solo inglés y chino (en, zh); el rendimiento en castellano u otros idiomas no está evaluado y no se debe asumir.
- No se han publicado datos sobre sesgos conocidos, composición del dataset de entrenamiento ni técnicas de alineación (RLHF/DPO), lo que impide auditar el riesgo de sesgo y de alucinación.
- Riesgo de alucinación habitual en modelos generativos: en tareas de agente con ejecución de herramientas, un error de razonamiento puede traducirse en acciones reales, por lo que se recomienda validación externa de las llamadas a herramientas.
- El repositorio de esta ficha (TechnoBaptist/MiniCPM-o-5_5) es una redistribución del modelo oficial de OpenBMB con 0 descargas y 0 likes; se recomienda verificar el repositorio oficial antes de usar los pesos en producción.
- La licencia Apache 2.0 permite uso comercial y modificación, pero los pesos se distribuyen con código personalizado (custom_code) que puede requerir instalar dependencias del repositorio oficial.
- El tamaño de 73,2 GB del repositorio implica un coste de almacenamiento y descarga considerable y complica el despliegue en entornos con ancho de banda limitado.
- No se especifica la longitud de contexto ni los formatos de cuantización soportados; estas lagunas complican la planificación de despliegues de largo horizonte.
- Los benchmarks de full-duplex proceden de una evaluación del propio autor; no se dispone de validación independiente en la información proporcionada.

## Enlaces

- Repositorio de Hugging Face (esta ficha): https://huggingface.co/TechnoBaptist/MiniCPM-o-5_5
- Repositorio oficial de MiniCPM-o en Hugging Face (según la model card): https://huggingface.co/openbmb/MiniCPM-o-5_5
- GitHub del proyecto: https://github.com/OpenBMB/MiniCPM-o
- Blog del modelo: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Documentación de DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Guía de API (Global): https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API (CN): https://platform.modelbest.cn/console/docs/api/o5_5
- Playground full-duplex (Global): https://platform.modelbest.ai/playground/duplex
- Playground full-duplex (CN): https://platform.modelbest.cn/playground/duplex
- README en chino: https://huggingface.co/openbmb/MiniCPM-o-5_5/blob/main/README_zh.md
- Artículos referenciados por arXiv: 2604.27393, 2509.18154, 2408.01800
