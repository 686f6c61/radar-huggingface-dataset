# openbmb/MiniCPM-o-5_5-GPTQ

## Resumen
MiniCPM-o 5.5 es un modelo omni-modal de tipo *any-to-any* desarrollado por OpenBMB (grupo asociado a la Universidad de Tsinghua). Su rasgo diferencial es que se presenta como el primer agente omni-modal nativo de *full-duplex*: procesa simultáneamente flujos de vídeo y audio en directo mientras habla, razona y ejecuta acciones sobre una línea temporal unificada. La arquitectura declarada es un MoE de 35B de parámetros totales con 3B activos (35B-A3B).

Esta ficha corresponde a la versión cuantizada **GPTQ W4A16** (formato `compressed-tensors`, generada con `llm-compressor`) del modelo base `openbmb/MiniCPM-o-5_5`. La cuantización reduce la huella de pesos frente al checkpoint BF16 original, facilitando su despliegue en GPUs de menor VRAM y entornos de inferencia embebida. Bajo licencia Apache 2.0, es relevante para desarrolladores que necesitan un agente multimodal de tiempo real (visión, voz y herramientas) sin dependencias propietarias.

El modelo incorpora mecanismos específicos para interacción continua: multiplexación por división temporal (TDM) para entrelazar percepción y generación, y *Lookahead Expert Scheduling 2.0* para reducir latencia de prefill y decodificación en el MoE.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (35B-A3B) con módulos omni-modales (visión, audio, habla) y flujo full-duplex; plataforma MiniCPM-o |
| Parametros totales | 35B (según model card del modelo base) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ W4A16 (compressed-tensors, llm-compressor); pesos BF16 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ int4); exportación ONNX citada en tags |
| Pipeline | any-to-any |
| Librería | transformers (custom_code) |
| Tamaño del repo | 25,5 GB |
| Modelo base | openbmb/MiniCPM-o-5_5 |

## Arquitectura y entrenamiento
El modelo se basa en un transformer MoE con 35B de parámetros totales y 3B activos por token, extendido con encoders y decodificadores para vídeo, audio y habla. La característica arquitectónica principal es el soporte nativo de *full-duplex*: el modelo percibe vídeo y audio en streaming mientras genera habla, razonamiento de longitud variable y llamadas a herramientas, intercalados mediante multiplexación por división temporal (TDM) sobre una única línea temporal (paradigma OmniAgent-Flow).

Incorpora *Lookahead Expert Scheduling 2.0*, que extiende la planificación anticipada de expertos entre capas desde la decodificación al prefill, con el objetivo declarado de reducir latencia P95 en decisión por fotograma. La cuantización GPTQ W4A16 de este repositorio se generó con `llm-compressor` en formato `compressed-tensors`. No se han publicado en la información disponible datos concretos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO; la model card del modelo base no se incluye aquí.

## Capacidades
- Generación de texto, razonamiento, matemáticas y código (capacidades generales de VLM/LLM del modelo base).
- Comprensión de imagen y vídeo en streaming, además de audio (entrada omni-modal).
- Síntesis de habla (salida de voz) integrada en el bucle full-duplex.
- Llamada a herramientas (*tool calling*) nativa y ejecución dentro del flujo omni-modal (OmniAgent-Flow).
- Interacción full-duplex: percepción continua mientras habla, interrupción del usuario (*barge-in*) y cambio dinámico de intención.
- Ruptura de turnos y políticas de acción configurables mediante *harness* DuFlex (modo proactivo, modo silencioso o salida como UI estructurada).
- Ejecución paralela de agente en primer plano (interacción duplex) y en segundo plano (tareas asíncronas) mediante CPM-o Desktop, AgentBus y memoria compartida; integración con agentes externos como Codex y Claude Code.
- Etiquetas *think* para razonamiento de longitud variable (según la descripción de OmniAgent-Flow del modelo base).
- Soporte declarado de hardware diverso: Huawei Ascend, Intel, MetaX, Houmo AI y FlagOS.

## Casos de uso
- **Asistentes de atención al cliente en tiempo real:** el modelo gestiona conversaciones duplex con voz y vídeo, escucha al usuario mientras responde y permite interrupciones, lo cual encaja con soporte vía voz o videollamada sin turnos rígidos.
- **Agentes de visión por computador en directo:** monitorización de una escena de vídeo y generación simultánea de alertas o acciones (por ejemplo, detección de eventos y disparo de herramientas) gracias al flujo full-duplex y al *tool calling* nativo.
- **Automatización de agentes en escritorio:** combinando CPM-o Desktop, AgentBus y agentes externos (Codex, Claude Code), el modelo puede despachar tareas de codificación o navegación en segundo plano sin bloquear la conversación en primer plano.
- **Interfaces conversacionales configurables (DuFlex):** desarrollar un asistente que decida cuándo hablar, cuándo callar y cuándo actuar silenciosamente a partir de esquemas de herramientas y prompts de comportamiento, útil para domótica, quioscos o asistentes de sala.
- **Procesamiento multimodal en dispositivos (edge):** con el optimizado MoE y *Lookahead Expert Scheduling 2.0*, escenarios de interacción local en dispositivos tipo iPad M4, útil para aplicaciones de accesibilidad o traducción en vivo.
- **Pipelines de extracción y etiquetado multimodal:** el pipeline `any-to-any` y el tag `feature-extraction` permiten usarlo como backbone para representaciones de vídeo+audio+texto en tareas de clasificación o recuperación.
- **Entornos de desarrollo con código y ejecución de tareas:** con *tool calling* y razonamiento de longitud variable, se puede usar como asistente de agente de código que alterna razonamiento y ejecución de herramientas.

## Benchmarks y rendimiento
El modelo base reporta resultados en benchmarks de interacción full-duplex y capacidades fundacionales. Los datos disponibles en la información proporcionada son los siguientes:

| Benchmark | MiniCPM-o 5.5 | Referencia comparada (modelo, puntuación) |
|---|---|---|
| Omni-StreamingEval | 76,6 | Doubao-Seed-Realtime-1.0: 61,5 |
| FDB v1.5 | 86,4 | GPT-Live-1: 80,1 |
| FDB v3 | 60,0 | Gemini 4 Live: 59,0 |

La model card declara SOTA entre modelos omni-modales de menos de 100B en estos benchmarks. No se han publicado en la información disponible resultados numéricos de MMLU, HumanEval, GSM8K u otros benchmarks fundacionales (existen tablas en imágenes en la model card del modelo base no incluidas en el texto extraído).

## Requisitos de hardware
- VRAM estimada para inferencia: el repo GPTQ pesa 25,5 GB; una cuantización W4A16 permite ajustar los pesos en GPUs de ~24 GB (p. ej., RTX 4090 o A10G) con margen para caché KV, aunque la longitud de contexto real no está disponible.
- GPU recomendadas: A100/H100 para inferencia de alta concurrencia o contexto largo; RTX 4090 y GPUs workstation de 24 GB para uso individual con la versión cuantizada.
- En GPU de consumo: viable en RTX 4090 (24 GB) con la versión GPTQ; en GPUs de menor VRAM no hay garantía sin datos adicionales.
- Opciones de despliegue declaradas: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp, llama.cpp-omni, además de soporte hardware en Ascend, Intel, MetaX, Houmo y FlagOS.
- Latencia y throughput: la model card del modelo base reporta, con LES 2.0, una reducción de memoria del 82 % (42,4 → 7,58 GiB) y latencia P95 por fotograma de 2,28 s → 0,88 s en interacción local (M4 iPad). No se ofrecen cifras de throughput en GPU en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Benchmarks relevantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (este repo, GPTQ) | 35B totales / 3B activos (MoE) | no disponible | Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0 | Apache 2.0 | Hugging Face (openbmb) |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | Omni-StreamingEval 61,5 | propietaria (según disponibilidad pública) | servicio/API (no disponible en HF) |
| GPT-Live-1 | no disponible | no disponible | FDB v1.5 80,1 | propietaria | servicio/API |
| Gemini 4 Live | no disponible | no disponible | FDB v3 59,0 | propietaria | servicio/API |

Los tres comparables son modelos propietarios orientados a interacción en tiempo real. La ventaja clave de MiniCPM-o 5.5 es la disponibilidad de pesos abiertos (Apache 2.0) y soporte multi-hardware; los datos de parámetros y contexto de los comparables no estaban disponibles en la información proporcionada.

## Limitaciones y advertencias
- Los sesgos y limitaciones idiomáticas no están documentados en la información disponible; evaluar antes de usar en producción (el idioma soportado figura como no disponible).
- Riesgo de alucinación inherente a modelos generativos, agravado en tareas de razonamiento multimodal en tiempo real; validar salidas en aplicaciones críticas.
- La cuantización GPTQ W4A16 puede introducir degradación de precisión frente al modelo BF16 original; recomendable validar en el dominio de uso concreto.
- Licencia Apache 2.0: uso comercial permitido con obligaciones de atribución; revisar condiciones de los componentes del modelo base (model card original).
- Es necesario `trust_remote_code` en transformers al usar `custom_code`; esto implica ejecutar código del autor y conviene auditar los scripts antes de desplegar.
- La latencia y capacidad reales en producción dependen del hardware y del stack (vLLM frente a llama.cpp); las cifras publicadas (0,88 s P95) corresponden a un dispositivo concreto (M4 iPad) y no extrapolables directamente a GPU.
- La longitud de contexto real no está disponible en la información proporcionada; planificar pruebas de carga con flujos de vídeo/audio extensos.
- El repo pesa 25,5 GB; verificar espacio en disco y descargar desde el mirror adecuado.

## Enlaces
- Repositorio Hugging Face (GPTQ): https://huggingface.co/openbmb/MiniCPM-o-5_5-GPTQ
- Modelo base BF16: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM-o
- Blog: https://openbmb.cn/en/model/minicpm-o-5-5
- DuFlex (documentación): https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Playground (global): https://platform.modelbest.ai/playground/duplex
- Guía de API (global): https://platform.modelbest.ai/console/docs/api/o5_5
- Papers citados en tags: arxiv:2604.27393, arxiv:2509.18154, arxiv:2408.01800
