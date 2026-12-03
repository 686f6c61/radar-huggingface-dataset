# opencsg/Agentic-27B-V2-FP8

## Resumen

OpenCSG Agentic-27B-V2-FP8 es la versión cuantizada en FP8 del modelo Agentic-27B-V2, desarrollado por OpenCSG (开放传神), una iniciativa china de código abierto fundada en 2023 centrada en el ecosistema de modelos de lenguaje. El modelo base está construido sobre la familia Qwen3.5 (etiquetado como `qwen3_5` en los metadatos y `qwen3.8` en los tags) y está específicamente entrenado y afinado para tareas de agente: uso de herramientas, function calling y razonamiento multi-paso. Esta variante FP8 reduce el peso de los pesos de aproximadamente 62 GB en BF16 a 31,3 GB, permitiendo su despliegue en GPUs de 48 GB o menos.

El modelo totaliza 27.781.427.952 parámetros (unos 27,8 mil millones) y sigue una arquitectura transformer con soporte multimodal de entrada image-text-to-text, según declara el pipeline tag. La cuantización FP8 utiliza escalado por bloques de 128 en los pesos con activaciones dinámicas, y está optimizada para hardware NVIDIA Hopper, Blackwell y Ada (H100, H200, H20, B200, L40S). Según la model card, mantiene una consistencia top-1 del 97,5% respecto al modelo BF16 original.

La relevancia de esta ficha radica en que los modelos de agente leen datos privados (archivos locales, correos, respuestas de API internas) y requieren despliegue local o privado; la cuantización FP8 hace viable ejecutar un modelo de 27B con contexto largo en infraestructura empresarial común (A100, H20, L40S) sin sacrificar de forma significativa la fidelidad de las decisiones encadenadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8), multimodal image-text-to-text |
| Parametros totales | 27.781.427.952 (aprox. 27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens (configurable en vLLM con `--max-model-len 262144`); 32K y 128K soportados de forma documentada |
| Tipos de cuantizacion | FP8 block (pesos con escala por bloques de 128, activaciones dinamicas); la familia incluye ademas INT8, NVFP4, W4A16, W4AFP8, EXL3 (2.5/3.0 bpw) y GGUF (Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | OpenCSG Model and Dataset License (`opencsg-model-and-dataset-license`), con opcion de licencia comercial previa solicitud |
| Formato de pesos | safetensors (compatible con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5/Qwen3.8, un transformer denso de aproximadamente 27,8 mil millones de parametros con capacidad multimodal de entrada (image-text-to-text). Esta variante FP8 es una cuantizacion post-entrenamiento del modelo base `opencsg/Agentic-27B-V2`, realizada con la libreria compressed-tensors: los pesos se agrupan en bloques de 128 elementos con una escala compartida y las activaciones se cuantizan de forma dinamica. El resultado es un checkpoint de 31,3 GB que preserva, segun el autor, el 97,5% de las decisiones top-1 del modelo BF16.

El entrenamiento del modelo base no se detalla en la informacion disponible (no se especifica el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO). La model card si documenta el proposito del afinado: tareas de agente con cadenas de decenas o cientos de llamadas a herramientas, donde el error se acumula. Como innovacion tecnica destacable, la configuracion de despliegue recomendada para vLLM incluye decodificacion especulativa con el metodo MTP (`{"method":"mtp","num_speculative_tokens":3}`), parser de razonamiento `qwen3` y parser de tool calls `qwen3_xml`, lo que sugiere soporte nativo de modo de razonamiento y de llamadas a herramientas en formato XML.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas de agente.
- Uso de herramientas y function calling nativo (parser `qwen3_xml` en vLLM, `--enable-auto-tool-choice`).
- Razonamiento agentico con cadenas largas de llamadas: la model card cita aproximadamente 40 llamadas a herramientas y 400.000 tokens leidos por tarea en AutomationBench, y unos 35.000 tokens generados por tarea en SWE-bench Pro.
- Modo de razonamiento explicito, con parser dedicado (`--reasoning-parser qwen3`).
- Capacidad multimodal de entrada image-text-to-text (segun pipeline tag y soporte `--mmproj` en llama.cpp para los GGUF).
- Soporte de contexto largo: hasta 262.144 tokens en configuracion vLLM.
- Capacidades multilingues limitadas a chino e ingles.
- Decodificacion especulativa MTP para acelerar la inferencia.
- Compatibilidad con despliegue en NVIDIA (Ampere, Hopper, Blackwell, RTX 30/40/50), Huawei Ascend (Atlas A2/A3, 910B/910C), Apple Silicon (M1-M5) y CPU via llama.cpp.

## Casos de uso

- Agentes de automatizacion de flujos de trabajo: el modelo puede ejecutar tareas de decenas de pasos con tool calling nativo; su entrenamiento especifico en AutomationBench (aprox. 40 llamadas por tarea) lo hace adecuado para orquestar APIs internas y sistemas empresariales.
- Asistente de ingenieria de software: con un rendimiento declarado en SWE-bench Pro y generacion de unos 35.000 tokens por tarea, puede emplearse en pipelines de resolucion de issues, refactorizacion y generacion de parches sobre repositorios reales.
- Agente de atencion al cliente con acceso a datos privados: al poder desplegarse on-premise en una GPU de 48 GB con FP8, permite procesar conversaciones multi-turno y consultas a bases de datos internas sin que los datos salgan de la red corporativa.
- Automatizacion de back-office con documentos: su capacidad image-text-to-text permite procesar capturas, formularios escaneados o diagramas junto con texto, extrayendo datos y ejecutando acciones sobre sistemas internos.
- Copiloto de operaciones sobre infraestructura: function calling para consultar metricas, lanzar comandos controlados o abrir tickets, con cadenas de decision largas donde la consistencia top-1 del 97,5% frente a BF16 reduce la probabilidad de error acumulado.
- Despliegue en hardware de gama media: la version FP8 cabe en GPUs de 48 GB (32K de contexto requiere unos 37 GB; 128K, unos 44 GB), lo que permite servir agentes en estaciones de trabajo con L40S o RTX 6000 Ada en lugar de exigir un nodo de 80 GB.
- Evaluacion y experimentation local en Apple Silicon o CPU: las variantes GGUF (desde IQ2_M de 10,8 GB) permiten probar el comportamiento agentico en portatiles Mac o equipos sin GPU dedicada antes de escalar a produccion.

## Benchmarks y rendimiento

La informacion disponible no incluye resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K). La model card menciona evaluaciones en AutomationBench y SWE-bench Pro, pero sin cifras concretas en el extracto proporcionado.

| Metrica | Valor |
|---|---|
| Consistencia top-1 FP8 vs BF16 | 97,5% |
| Consistencia top-1 Q8_0 vs BF16 | 99,3% |
| Consistencia top-1 EXL3-3.0bpw | 95,9% |
| Consistencia top-1 GGUF Q5_K_M | 98,4% |
| Consistencia top-1 GGUF Q4_K_M | 97,3% |
| Consistencia top-1 GGUF IQ2_M | 90,3% |
| W4A16 en AutomationBench / SWE-bench Pro | aproximadamente equivalente a BF16 (segun el autor) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para FP8: 37 GB con contexto de 32K; 44 GB con contexto de 128K.
- Pesos en disco: 31,3 GB.
- GPUs recomendadas: NVIDIA H100, H200, H20, B200, L40S (Hopper, Blackwell y Ada). El modelo BF16 original requiere al menos una GPU de 80 GB.
- Cabe en GPU de consumo: no en el formato FP8 (requiere 37-44 GB). Para RTX 4090 (24 GB) se recomienda EXL3-3.0bpw (15,6 GB de VRAM, 95,9% top-1) o GGUF Q4_K_M (19,1 GB de VRAM, 97,3% top-1). Para equipos de 16 GB, IQ2_M ocupa 13,1 GB de VRAM con 90,3% de consistencia.
- Opciones de despliegue: vLLM y SGLang para FP8/INT8/NVFP4/W4A16; vLLM-Ascend para Huawei 910B/910C; llama.cpp, Ollama y LM Studio para GGUF; ExLlamaV3/TabbyAPI para EXL3.
- Aceleracion: decodificacion especulativa MTP con 3 tokens especulativos configurable en vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenCSG Agentic-27B-V2-FP8 | 27,8B | hasta 262.144 tokens | OpenCSG Model and Dataset License (comercial bajo solicitud) | Hugging Face, ModelScope, OpenCSG | Afinado para agentes y tool calling; multimodal de entrada; FP8 |
| OpenCSG Agentic-27B-V2 (BF16) | 27,8B | hasta 262.144 tokens | OpenCSG Model and Dataset License | Hugging Face | Modelo base sin cuantizar; requiere 80 GB de VRAM |
| Qwen3 (familia, referencia arquitectonica) | variable | variable | Apache 2.0 (segun version) | Hugging Face | Arquitectura base sobre la que se construye; no disponible el detalle de la version 3.5/3.8 en la informacion |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles de forma declarada; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Licencia: la OpenCSG Model and Dataset License no es una licencia de codigo abierto estandar; el uso comercial requiere solicitud explicita de licencia comercial al correo indicado por el autor.
- Alucinacion: no se documentan tasas de alucinacion; en tareas de agente, un error en una llamada a herramienta puede invalidar toda la cadena, y la model card advierte de la acumulacion de errores en cadenas de 20 a 100 pasos.
- Cuantizacion FP8: aunque la consistencia top-1 es del 97,5%, existe una degradacion medible frente a BF16 que puede ser relevante en tareas de agente con muchas decisiones encadenadas; en entornos criticos conviene evaluar el impacto con datos propios.
- Hardware: FP8 requiere GPUs Hopper, Blackwell o Ada; no es compatible con GPUs Ampere (A100) en este formato, que necesitarian otras variantes (INT8, W4A16).
- Contexto: aunque se anuncia hasta 262.144 tokens, el uso de contextos muy largos incrementa la VRAM (44 GB a 128K) y puede degradar la calidad en tareas de recuperacion de informacion.
- Datos de entrenamiento: no se detalla la composicion del dataset ni los procesos de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos conocidos.
- Advertencia de seguridad: el modelo esta disenado para ejecutar herramientas y leer datos privados; su despliegue debe acompanarse de sandboxing y control de permisos en las herramientas expuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencsg/Agentic-27B-V2-FP8
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos OpenCSG en Hugging Face: https://huggingface.co/opencsg
- Coleccion Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Coleccion ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Coleccion OpenCSG: https://opencsg.com/collections/599
- Licencia: https://huggingface.co/opencsg/Agentic-27B-V2-FP8/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Contacto para licencia comercial: lorraineg@opencsg.com
- Sitio web de OpenCSG: https://opencsg.com/
- GitHub de OpenCSG: https://github.com/OpenCSGs
- Paper de referencia: arXiv:2609.04098 (citado en los metadatos del modelo)
