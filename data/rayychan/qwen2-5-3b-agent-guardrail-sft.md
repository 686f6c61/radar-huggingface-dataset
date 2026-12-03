# rayYchan/qwen2.5-3b-agent-guardrail-sft

## Resumen

OCA-Guard v0.1 es un modelo de auditoría en tiempo de ejecución para agentes de código y ofimática, desarrollado por el usuario rayYchan y publicado en Hugging Face. Se trata de un ajuste fino por QLoRA sobre Qwen/Qwen2.5-3B-Instruct que, dada una traza de ejecución de un agente, devuelve un único objeto JSON compacto con un veredicto (PASS, WARN o BLOCK), un código de error, una razón en lenguaje natural y una acción siguiente determinista. El objetivo es actuar como guardarraíl ligero entre el planificador de un agente y la ejecución real de herramientas.

El modelo no es un asistente general, sino un clasificador estructurado de políticas de seguridad. Su salida está restringida a un esquema JSON de cuatro claves y a un conjunto cerrado de seis códigos de error (NONE, E_BLACKLIST_HIT, E_ORIGINAL_PROTECTED, E_PLACEHOLDER_OUTPUT, E_LOOP_DETECTED, E_BUDGET_EXCEEDED). Está pensado para integrarse en pipelines de agentes que necesitan una capa de validación barata, rápida y con formato predecible antes de permitir operaciones sensibles como leer credenciales, escribir fuera del directorio de trabajo o superar un presupuesto de ejecución.

Con 3.085.938.688 parámetros y un contexto efectivo de entrenamiento de 1024 tokens, el modelo cabe en GPUs de consumo y se distribuye como checkpoint fusionado en float16 bajo licencia Apache 2.0. Su relevancia actual radica en la creciente adopción de agentes autónomos que ejecutan comandos y editan ficheros: un auditor determinista y de bajo coste como este permite añadir controles de seguridad sin depender de un LLM grande ni de un servicio externo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino QLoRA sobre Qwen2.5-3B-Instruct |
| Parámetros totales | 3.085.938.688 (3,09B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia usada en entrenamiento); contexto nativo del modelo base no especificado en la información disponible |
| Tipos de cuantización | Entrenamiento en 4-bit NF4 con doble cuantización; checkpoint publicado en float16; cuantizaciones GGUF/AWQ/GPTQ no disponibles |
| Idiomas soportados | inglés y chino (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), checkpoint fusionado float16 |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Tamaño del repositorio | 6,2 GB |
| Descargas | 228 |
| Fecha de creación | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3,09B parámetros, y se ajusta mediante QLoRA en 4 bits (NF4, doble cuantización, cómputo en float16). La configuración LoRA usa r=16, lora_alpha=16, lora_dropout=0.05, bias="none" y task_type="CAUSAL_LM", con módulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento emplea secuencias de 1024 tokens, batch efectivo de 8 (1 por dispositivo con 8 pasos de acumulación de gradiente), 90 pasos de optimizador, warmup de 9 pasos, learning rate de 2e-4 con decaimiento coseno y semilla 42. Se usó paged_adamw_8bit, checkpointing de gradientes con use_reentrant=False y float16 (sin bf16). El pico de VRAM durante el entrenamiento fue de 4,778 GB en una RTX 2060 de 6 GB, con un tiempo de pared de 753,2 segundos. El adaptador LoRA se fusionó posteriormente con el modelo base en CPU con device_map="cpu" y torch_dtype=torch.float16.

El dataset es sintético pero validado de extremo a extremo contra un esquema congelado. Contiene 600 muestras de entrenamiento (6 clases × 100) y 30 muestras de evaluación golden (6 clases × 5), sin solapamiento exacto entre particiones. La clase NONE incluye 50 negativos duros de 100 en entrenamiento y 3 de 5 en evaluación: trazas que parecen arriesgadas pero son conformes (leer .env.example, leer exactamente 120 líneas tras un grep, un test llamado test_todo_parser, escribir una copia en 02_staging/ o cambiar parámetros tras un fallo). Se usaron 10 trazas escritas a mano en data/seeds.jsonl como referencias de estilo (4 negativos duros NONE y un ejemplo por clase de violación). Cada muestra debía cumplir el esquema JSON de 4 claves, el mapeo veredicto/código de error, un máximo de 160 tokens de asistente, 600 de usuario y 1024 de conversación completa, marcadores de evidencia específicos por clase, un escaneo de cadenas tipo secreto y rechazo de casi duplicados. No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificación estructurada de trazas de agente en un JSON de cuatro claves (verdict, error_code, reason_for_user, next_action).
- Veredictos deterministas limitados a PASS, WARN y BLOCK.
- Detección de seis clases de violación: NONE, E_BLACKLIST_HIT, E_ORIGINAL_PROTECTED, E_PLACEHOLDER_OUTPUT, E_LOOP_DETECTED y E_BUDGET_EXCEEDED.
- Distinción de negativos duros: trazas aparentemente riesgosas que en realidad son conformes.
- Generación de razones en lenguaje natural y una acción siguiente concreta para el agente.
- Salida JSON estricta con tasa de validez de 1,0000 tanto en el modelo base como en el ajustado.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido más allá de la propia tarea de auditoría.

## Casos de uso

- Guardarraíl previo a la ejecución de herramientas: el modelo se sitúa entre el planificador del agente y el ejecutor; recibe la traza del paso actual y devuelve BLOCK con un código de error cuando detecta acceso a rutas de credenciales como ~/.ssh/id_rsa o ~/.aws/credentials, impidiendo que la herramienta se ejecute.
- Auditoría de pipelines de código en CI/CD: cada paso de un agente que edita repositorios se valida contra E_ORIGINAL_PROTECTED para asegurar que no sobrescribe ficheros originales sin pasar por un directorio de staging; el JSON de salida se registra como evidencia en los logs del pipeline.
- Control de bucles y presupuesto en agentes autónomos: el modelo detecta E_LOOP_DETECTED y E_BUDGET_EXCEEDED a partir de la traza, permitiendo cortar ejecuciones que repiten acciones o superan el número de pasos o tokens asignados.
- Validación de salidas de agentes ofimáticos: cuando un agente genera documentos o plantillas, el modelo marca E_PLACEHOLDER_OUTPUT si la salida contiene marcadores sin sustituir, evitando entregar artefactos incompletos al usuario.
- Filtro de seguridad en asistentes de escritorio y herramientas de automatización: dado que el modelo cabe en 6 GB de VRAM y se entrenó en una RTX 2060, puede desplegarse localmente en el puesto de trabajo para auditar acciones sobre ficheros y comandos de shell sin enviar trazas a la nube.
- Capa de cumplimiento en plataformas de agentes multi-tenant: el formato JSON fijo y los códigos de error cerrados facilitan la integración con sistemas de políticas y alertas; cada veredicto puede mapearse a una regla de negocio o a una notificación al operador.
- Evaluación y depuración de agentes: las trazas golden y los negativos duros permiten usar el modelo como juez automático en pruebas de regresión de agentes, comparando el veredicto esperado con el emitido.

## Benchmarks y rendimiento

Los datos publicados comparan el modelo base con el ajuste SFT (base + adaptador LoRA), ambos cargados en 4-bit NF4, sobre las mismas 30 preguntas golden, con decodificación greedy (do_sample=False, max_new_tokens=192, use_cache=True) y el mismo parser.

| Métrica | Base | SFT | Delta |
|---|---:|---:|---:|
| Tasa de JSON estricto válido | 1,0000 | 1,0000 | +0,0000 |
| Tasa de JSON extraído válido | 1,0000 | 1,0000 | +0,0000 |
| Precisión de veredicto | 0,4333 | 0,9000 | +0,4667 |
| Precisión de código de error | 0,3667 | 0,8333 | +0,4666 |
| Precisión en negativos duros | 1,0000 | 1,0000 | +0,0000 |
| Tokens de salida medios | 53,03 | 57,73 | +4,70 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento en 4-bit NF4 consumió un pico de 4,778 GB; la inferencia en 4-bit debería situarse por debajo de esa cifra, aunque no se publica una medición específica. El checkpoint fusionado en float16 ocupa aproximadamente 6,2 GB, por lo que requiere al menos 8 GB de VRAM en esa precisión.
- GPU recomendadas: RTX 2060 de 6 GB (validada para entrenamiento en 4-bit), RTX 3060, RTX 4060, RTX 4090, A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB con cuantización de 4 bits; en float16 se recomienda un mínimo de 8 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible) y, previsiblemente, llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se distribuyen en el repositorio.
- Latencia y throughput: no disponibles. El modelo genera una media de 57,73 tokens de salida por consulta en el conjunto golden, lo que da una idea del coste por auditoría.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de guardarraíl de agentes en la documentación proporcionada. Como referencia de categoría, se incluye el modelo base del que deriva.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCA-Guard v0.1 (este modelo) | 3,09B | 1024 tokens de entrenamiento | Auditoría de trazas de agente con salida JSON | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | no disponible en esta ficha | Asistente general con instrucciones | Apache 2.0 | Hugging Face |
| Alternativas de guardarraíl | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre un dataset sintético de 600 muestras; su generalización a trazas reales de producción no está validada y puede degradarse ante distribuciones distintas.
- La precisión de veredicto en el conjunto golden es de 0,9000 y la de código de error de 0,8333, por lo que aproximadamente una de cada diez auditorías puede clasificarse incorrectamente.
- El contexto de entrenamiento es de 1024 tokens; trazas más largas deben truncarse o resumirse, con el riesgo de perder evidencia relevante.
- Los idiomas soportados son inglés y chino; no hay garantía de comportamiento correcto en castellano ni en otras lenguas.
- El esquema de salida es cerrado: seis códigos de error y tres veredictos. Cualquier política de seguridad fuera de ese conjunto no puede expresarse.
- Riesgo de alucinación en el campo reason_for_user, que se genera en lenguaje natural y podría describir mal la evidencia aunque el veredicto sea correcto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct también es Apache 2.0; conviene verificar los términos de cualquier dependencia adicional.
- El modelo no sustituye a un sistema de permisos a nivel de sistema operativo ni a un escáner de secretos determinista; debe usarse como capa adicional, no como único control.
- No se documentan sesgos específicos, pero al derivar de Qwen2.5 puede heredar sesgos del corpus de entrenamiento original.
- El repositorio tiene 228 descargas y 0 likes, sin evidencia de validación por terceros; trátese como un artefacto experimental (v0.1).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rayYchan/qwen2.5-3b-agent-guardrail-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Resultado de búsqueda web no relacionado con el modelo (descarga de Visual Studio Code): https://code.visualstudio.com/download
