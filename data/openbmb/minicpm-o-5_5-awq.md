# openbmb/MiniCPM-o-5_5-AWQ

## Resumen

MiniCPM-o 5.5 es un modelo omni-modal y agente de código abierto desarrollado por OpenBMB, presentado como el primer agente omni-modal nativo en full-duplex: procesa de forma continua audio y vídeo en directo mientras habla, razona y ejecuta acciones sobre una misma línea temporal. Se construye sobre una arquitectura MoE de 35B de parámetros totales con 3B activos (35B-A3B) y combina percepción multimodal (visión, audio, voz) con generación de voz y tool calling en tiempo real.

Este repositorio concreto (`openbmb/MiniCPM-o-5_5-AWQ`) contiene la versión cuantizada en AWQ W4A16 del modelo base BF16, generada con `llm-compressor` y el formato `compressed-tensors`. La cuantización reduce el peso de memoria del modelo para facilitar su despliegue en GPU con menos VRAM, manteniendo la API de inferencia de la versión original.

Es relevante ahora porque extiende la interacción full-duplex desde la conversación hacia el uso autónomo de herramientas (OmniAgent-Flow mediante multiplexación por división temporal, TDM), y porque el autor publica optimizaciones de inferencia en dispositivo (Lookahead Expert Scheduling 2.0) que reducen la huella de memoria un 82 % (de 42,4 a 7,58 GiB) y la latencia P95 de decisión por fotograma de 2,28 s a 0,88 s, habilitando interacción local en tiempo real en hardware de consumo como un iPad M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (35B-A3B); el repo es la variante AWQ W4A16 con `compressed-tensors` |
| Parametros totales | 35B (según el autor, 35B-A3B); recuento de parámetros del repo no verificado |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ W4A16 (formato `compressed-tensors`, generada con `llm-compressor`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con `custom_code`), compatible con transformers; ONNX listado en tags |
| Pipeline | any-to-any (feature-extraction, multimodal) |
| Modelo base | openbmb/MiniCPM-o-5_5 |
| Tamano del repo | 49,6 GB |
| Descargas / me gusta | 940 / 13 (a 2027-01-01) |
| Fecha de creacion / actualizacion | 2026-12-28 / 2026-12-31 |

## Arquitectura y entrenamiento

El modelo base es un Transformer de mezcla de expertos (MoE) multimodal con 35B de parámetros totales y 3B activos, diseñado para interacción nativa full-duplex. Su rasgo técnico diferencial es la multiplexación por división temporal (TDM): percepción continua de vídeo y audio, generación de voz, razonamiento de longitud variable y ejecución de herramientas se intercalan sobre una única línea temporal, de modo que el modelo sigue percibiendo el entorno y conversando mientras las herramientas se ejecutan, reaccionando a interrupciones del usuario. Sobre esa base se define OmniAgent-Flow y el paradigma DuFlex, que permite configurar mediante prompts y esquemas de herramientas los flujos de contexto multimodal y las políticas de turno de palabra y de acción, sin necesidad de una máquina de estados externa.

En el apartado de inferencia destaca Lookahead Expert Scheduling 2.0 (LES 2.0), que amplía la planificación anticipada de expertos entre capas desde la decodificación también a la fase de prefill. Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

Distribución de pesos: este repositorio es una cuantización AWQ W4A16 (4 bits en pesos, 16 bits en activaciones) generada con `llm-compressor` en formato `compressed-tensors`; para los pesos BF16 originales y la model card completa debe consultarse `openbmb/MiniCPM-o_5_5`.

## Capacidades

- Percepción omni-modal continua: visión (vídeo en directo, imágenes) y audio de forma simultánea.
- Generación de voz y conversación hablada en full-duplex, con gestión de interrupciones (barge-in) y cambios de intención en tiempo real.
- Razonamiento de longitud variable intercalado con la percepción y la locución.
- Tool calling / function calling nativo en modo full-duplex: las herramientas se ejecutan mientras el modelo sigue percibiendo y conversando.
- Comportamiento de agente multi-paso: percepción, decisión, acción y actualización sobre una línea temporal unificada (OmniAgent-Flow).
- Ejecución paralela en primer plano (interacción en directo de baja latencia) y en segundo plano (tareas asíncronas de largo horizonte) mediante CPM-o Desktop, AgentBus y memoria compartida, con integración de agentes externos como Codex y Claude Code.
- Políticas de interacción configurables con DuFlex: qué monitorizar, cuándo hablar proactivamente o actuar en silencio y si la salida es voz o interfaz estructurada.
- Comprensión audio y omni-modal de referencia en la categoría de menos de 100B de parámetros, según el autor, sin sacrificar rendimiento vision-language y de razonamiento general.
- Arquitectura basada en modelos previos de la familia (MiniCPM-o, MiniCPM-V), con papers asociados en los tags (arXiv:2604.27393, arXiv:2509.18154, arXiv:2408.01800).
- Idiomas soportados: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de atención al cliente en voz en directo: el modelo mantiene conversaciones habladas full-duplex, escucha al usuario mientras habla y reacciona a interrupciones o cambios de intención, lo que lo hace adecuado para centralitas y agentes telefónicos conversacionales.
- Soporte técnico con vídeo en directo: el usuario muestra el problema por cámara y el modelo percibe el vídeo de forma continua mientras explica y ejecuta pasos, gracias a la percepción visual en streaming.
- Agentes de escritorio con tareas en segundo plano: mediante CPM-o Desktop y AgentBus, el modelo atiende la conversación en primer plano y delega tareas asíncronas largas (por ejemplo, ejecución de código o tareas de un agente de programación) sin bloquear la interacción.
- Automatización con herramientas (tool calling) en tiempo real: uso de function calling intercalado con la percepción para consultar sistemas, activar acciones o estructurar salidas mientras la conversación continúa.
- Interfaces de accesibilidad y asistentes embebidos con cámara y micrófono: la combinación de visión, audio y voz en un único modelo simplifica pipelinas de asistencia para personas con discapacidad visual o motriz.
- Robots e interacción físico-digital de baja latencia: la latencia P95 por fotograma de 0,88 s con LES 2.0 y el soporte de despliegue en vLLM-Omni, SGLang-Omni y llama.cpp-omni permiten bucles de percepción-acción en tiempo real.
- Evaluación y prototipado de agentes omni-modales: DuFlex permite definir políticas de turno y de acción con prompts y esquemas de herramientas, facilitando experimentación rápida sin infraestructura de máquina de estados.
- Despliegue en dispositivo (edge): la reducción de huella de memoria (de 42,4 a 7,58 GiB, −82 %) abre la puerta a interacción local full-duplex en hardware de consumo como una tablet.

## Benchmarks y rendimiento

Los datos publicados por el autor se centran en interacción full-duplex y agentes. Los benchmarks de capacidades fundamentales por modalidad están publicados como imágenes en el repositorio de GitHub y no se incluyen como cifras en la información disponible.

| Benchmark | MiniCPM-o 5.5 | Referencia indicada |
|---|---|---|
| Omni-StreamingEval | 76,6 | no disponible en la información |
| FDB v1.5 | 86,4 | GPT-Live-1: 80,1 |
| FDB v3 | 60,0 | Gemini 4 Live: 59,0; Doubao-Seed-Realtime-1.0: 61,5 |

Notas: el autor afirma SOTA en modelos omni-modales de menos de 100B de parámetros en Omni-StreamingEval. Los resultados de este repositorio AWQ no se han publicado de forma separada; corresponde a la cuantización del modelo base BF16. No hay más resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

## Requisitos de hardware

- El tamaño del repositorio es de 49,6 GB; la cuantización AWQ W4A16 reduce la memoria respecto a los pesos BF16, pero el footprint exacto de inferencia no está confirmado en la información.
- VRAM estimada para inferencia: no disponible con precisión. Como referencia de la cuantización AWQ W4A16 sobre un modelo de 35B totales y 3B activos, el peso en 4 bits ronda unos 18-20 GB antes de overhead de activaciones y KV cache; el autor cita, con LES 2.0 y optimizaciones de dispositivo, una huella de 7,58 GiB (frente a 42,4 GiB), aunque no especifica si ese dato corresponde a esta cuantización.
- GPUs recomendadas: no disponible una lista oficial; el repo está pensado para inferencia en GPU con soporte de AWQ / compressed-tensors. Por el tamaño, encaja en GPUs de 24 GB o más en configuraciones W4A16, y requiere multi-GPU o configuraciones de mayor memoria para pruebas con contexto o contexto multimodal extenso.
- Cabida en GPU de consumo: probable en tarjetas de 24 GB (por ejemplo, RTX 4090/RTX 5090) en W4A16, si bien la latencia y el contexto reales no están confirmados. En dispositivo, el autor cita interacción local en un M4 iPad con su stack optimizado.
- Opciones de despliegue: transformers (librería declarada) con `custom_code`; ecosistema de servicio citado por el autor: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp y llama.cpp-omni. Adaptaciones de hardware anunciadas: Huawei Ascend, Intel, MetaX y Houmo AI, más soporte multichip vía FlagOS (FlagRelease). ONNX aparece en las etiquetas del repo.
- Latencia y throughput: el autor cita latencia P95 de decisión por fotograma de 0,88 s (frente a 2,28 s) con LES 2.0; no se proporcionan cifras de throughput de tokens por segundo ni de latencia de extremo a extremo para esta versión AWQ.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (AWQ) | 35B totales / 3B activos (MoE) | no disponible | Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0 | apache-2.0 | Hugging Face y plataforma del autor |
| GPT-Live-1 | no disponible | no disponible | FDB v1.5 80,1 | propietaria (no confirmado en la información) | servicio propietario |
| Gemini 4 Live | no disponible | no disponible | FDB v3 59,0 | propietaria (no confirmado en la información) | servicio propietario |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | FDB v3 61,5 | propietaria (no confirmado en la información) | servicio propietario |

La comparación se limita a los tres modelos de referencia citados por el autor en los benchmarks full-duplex; no hay datos de parámetros, contexto ni licencia de esos modelos en la información proporcionada, y no se dispone de otros modelos open source comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la información proporcionada; cabe esperar los habituales de modelos entrenados con datos web, con especial atención en audio y visión.
- Riesgo de alucinación: no se publican tasas de alucinación ni evaluaciones de fidelidad para este modelo; en tool calling y agentes en tiempo real, las acciones erróneas pueden tener consecuencias directas, por lo que se recomienda validación y permisos mínimos.
- Idiomas soportados: no disponibles en la información; no se puede garantizar calidad multilingüe fuera de los idiomas del entrenamiento del modelo base.
- Licencia: Apache 2.0, que permite uso comercial con las obligaciones de atribución y aviso de cambios; debe revisarse si además aplica alguna licencia de componentes externos o del código `custom_code`.
- Cuantización: esta versión AWQ W4A16 puede sufrir degradación respecto a BF16 en tareas sensibles a precisión (razonamiento extenso, audio-voz, tool calling); no se han publicado resultados comparativos AWQ frente a BF16.
- Contexto: no disponible la longitud máxima de contexto; los escenarios full-duplex con vídeo y audio en streaming pueden consumir rápidamente la ventana.
- Hardware: el tamaño del repo (49,6 GB) y los requisitos de inferencia de un modelo de 35B totales puede exceder GPUs de consumo en configuraciones no cuantizadas; verificar la memoria real antes de desplegar.
- Dependencia de código personalizado: el repo requiere `custom_code` con transformers y el formato `compressed-tensors`; no todos los motores de inferencia aceptan directamente estos pesos (vLLM y llama.cpp se citan para el modelo original; la compatibilidad exacta con esta cuantización no está confirmada).
- Cifras de rendimiento: los resultados citados son del modelo base BF16 y están mayormente publicados como imágenes en el repositorio del autor, no como tablas verificables en la model card.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/openbmb/MiniCPM-o-5_5-AWQ
- Modelo base BF16: https://huggingface.co/openbmb/MiniCPM-o-5_5
- GitHub del proyecto: https://github.com/OpenBMB/MiniCPM-o
- Blog del modelo: https://openbmb.cn/en/model/minicpm-o-5-5
- Playground (global): https://platform.modelbest.ai/playground/duplex
- Playground (CN): https://platform.modelbest.cn/playground/duplex
- Documentación de API (global): https://platform.modelbest.ai/console/docs/api/o5_5
- Documentación de API (CN): https://platform.modelbest.cn/console/docs/api/o5_5
- Documentación DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Paper (arXiv:2604.27393): https://arxiv.org/abs/2604.27393
- Paper (arXiv:2509.18154): https://arxiv.org/abs/2509.18154
- Paper (arXiv:2408.01800): https://arxiv.org/abs/2408.01800
