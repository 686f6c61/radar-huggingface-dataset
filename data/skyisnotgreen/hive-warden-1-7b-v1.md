# SkyIsNotGreen/hive-warden-1.7b-v1

## Resumen

Hive Warden 1.7B v1 es un ajuste fino (LoRA) del modelo base LiquidAI/LFM3-1.7B-Base, desarrollado por el usuario SkyIsNotGreen, que actúa como checkpoint unificado de ocho roles ("asientos") dentro del plano de control local denominado Hive. Los ocho roles son controller, planner, mechanics, RAG, placement, critic, dispatcher y agency, todos ellos orientados a tareas estructuradas de planificación, validación, extracción y asignación de recursos, no a conversación general.

El modelo se entrenó con SFT supervisado (TRL) y LoRA de rango 16 sobre 8.260 filas validadas por checkers deterministas, y se distribuye en BF16 y GGUF Q8_0 (el Q4_K_M se midió pero no se subió). Su relevancia radica en que un único adaptador de 1.7B iguala o supera a cinco especialistas v1 separados (368/384 con guard frente a 364/384), lo que simplifica el despliegue de un sistema multi-rol en hardware modesto. El modelo está pensado para ser servido por el propio framework Hive y no se recomienda como chatbot generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer LFM3 (modelo base LiquidAI/LFM3-1.7B-Base) con adaptador LoRA |
| Parámetros totales | clase 1.7B (según el nombre del checkpoint; no se detalla el recuento exacto) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | BF16 y GGUF Q8_0 (Q4_K_M medido pero no publicado) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (adaptador LoRA en `adapter/`) y GGUF (`gguf/`) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B-Base y se ajusta mediante TRL SFT con LoRA (r=16, alpha=32, dropout 0.05). El conjunto de datos consta de 8.260 filas validadas por checkers deterministas, repartidas por rol: controller 1.700, planner 1.700, placement 1.200, dispatcher 1.100, critic 1.000, mechanics 600, RAG 600 y agency 360. Los prompts de la suite de evaluación held-out se excluyeron explícitamente del entrenamiento.

El entrenamiento se realizó durante 2 épocas (1.034 pasos), con batch 4 × grad-accum 4, learning rate 1e-4 y longitud máxima 512, usando la plantilla de chat de LFM3 con `enable_thinking=false` y pérdida solo sobre las respuestas del asistente. Se ejecutó en una única tarjeta AMD de 20 GB con ROCm 7.2 en bf16, con un pico de VRAM de 16,95 GiB y una sola semilla. La innovación destacable no es arquitectónica sino de sistema: el asiento controller está "gated" por un verificador determinista (controller guard) que valida el plan propuesto, de modo que el modelo propone y un checker decide.

## Capacidades

- Generación de texto estructurado en JSON para tareas de control y planificación.
- Ocho roles especializados en un único adaptador: controller, planner, mechanics, RAG, placement, critic, dispatcher y agency.
- Asignación de trabajos a workers bajo restricciones de capacidad y validación de planes propuestos (controller).
- Planificación de migraciones, rollbacks, releases, ruta crítica y bin packing (planner).
- Aritmética de facturas y totales de línea, matemática de fechas y extracción estructurada (mechanics).
- Respuesta extractiva sobre un pasaje proporcionado, con conteos y diferencias (RAG).
- Ajuste de modelos y contextos a GPUs/VRAM (placement).
- Validación binaria (sí/no) de asignaciones, horarios u órdenes (critic).
- Asignación de jobs, planificación con dependencias, triaje por prioridad y validación de despacho (dispatcher).
- Selección y ordenación de herramientas para un trabajo (agency).
- Soporte de tool calling / function calling: no se menciona explícitamente en la información disponible.
- Modo thinking: la plantilla de chat se usa con `enable_thinking=false`.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Control de plano local (controller): el modelo recibe un conjunto de jobs y capacidades de workers y devuelve un plan JSON; el controller guard determinista valida el plan antes de ejecutarlo, lo que reduce errores de asignación en orquestadores locales.
- Planificación de releases y rollbacks (planner): genera planes de migración con dependencias y ruta crítica en formato JSON, adecuado para pipelines internos donde se requiere estructura fija y no texto libre.
- Extracción estructurada de facturas (mechanics): calcula totales de línea, aplica matemática de fechas y devuelve campos extraídos en JSON; su evaluación de 40/40 en este rol lo hace fiable para tareas contables acotadas.
- Respuesta sobre documentos (RAG): dado un pasaje y una pregunta, responde usando solo el pasaje proporcionado y calcula conteos y diferencias; útil en asistentes documentales con contexto inyectado.
- Planificación de despliegue de modelos (placement): asigna modelos y longitudes de contexto a GPUs y presupuestos de VRAM, con 43/46 en la suite held-out de placement.
- Validación de horarios y asignaciones (critic): emite respuestas binarias sí/no para validar planes, órdenes o asignaciones generadas por otros componentes del sistema.
- Despacho y triaje de trabajos (dispatcher): asigna jobs, ordena por prioridad y valida despachos con dependencias, con 39/40 en su suite.
- Selección de herramientas (agency): elige y ordena las herramientas necesarias para un trabajo dado, con 40/43 en la suite de agency.

## Benchmarks y rendimiento

Evaluación en suites held-out por asiento, decodificación greedy, BF16 y GGUF Q8_0:

| Asiento | Raw | + guard | n |
|---|---:|---:|---:|
| controller | 51/60 (0.850) | 59/60 (0.983) | 60 |
| planner | 70/77 (0.909) | 70/77 (0.909) | 77 |
| mechanics | 40/40 (1.000) | 40/40 (1.000) | 40 |
| RAG | 40/40 (1.000) | 40/40 (1.000) | 40 |
| placement | 43/46 (0.935) | 43/46 (0.935) | 46 |
| critic | 37/38 (0.974) | 37/38 (0.974) | 38 |
| dispatcher | 39/40 (0.975) | 39/40 (0.975) | 40 |
| agency | 40/43 (0.930) | 40/43 (0.930) | 43 |
| **Total** | **360/384 (0.938)** | **368/384 (0.958)** | **384** |

Datos adicionales: el roster v1 de cinco especialistas puntúa 364/384; el controller en BF16 de HF obtiene 52/60 (60/60 con guard); los GGUF BF16/Q8 desplegados obtienen 51/60 (59/60 con guard); BF16 y Q8_0 son idénticos; Q4_K_M se midió en 361/384 (0.940) pero no se publicó. No hay benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el entrenamiento consumió 16,95 GiB de pico en BF16 sobre una tarjeta AMD de 20 GB; para inferencia en BF16 se espera un rango similar (no se publica cifra exacta de inferencia).
- GPU recomendadas: cualquier GPU con al menos ~20 GB para BF16; para GGUF Q8_0 se puede reducir el requisito, aunque no se proporciona cifra concreta.
- Cabe en GPU de consumo: no se confirma; el pico de entrenamiento de 16,95 GiB sugiere que en BF16 no cabe en GPUs de 16 GB, pero en Q8_0 o Q4_K_M podría caber en GPUs de 24 GB (RTX 3090/4090) sin dato verificado.
- Opciones de despliegue: el modelo está pensado para ser servido por el framework Hive (https://github.com/sky-is-green/hive); se distribuye en safetensors (compatible con transformers) y GGUF (compatible con llama.cpp y derivados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en su suite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hive Warden 1.7B v1 | clase 1.7B | no disponible | 368/384 (0.958) con guard | lfm1.0 | Hugging Face (950 descargas) |
| Hive Assessor 1.7B v2 | clase 1.7B | no disponible | no disponible | no disponible | Hugging Face (compañero, roles judge/router/face/risk) |
| Hive Conductor 1.7B v1 | clase 1.7B | no disponible | no disponible | no disponible | Hugging Face (controller + planner) |
| Roster v1 de cinco especialistas | clase 1.7B | no disponible | 364/384 | no disponible | Hugging Face |

No se dispone de comparación con modelos generalistas de la misma categoría (por ejemplo, otros 1.7B) porque las suites de evaluación son específicas del sistema Hive y no son comparables con benchmarks estándar.

## Limitaciones y advertencias

- No es un modelo de chat generalista; su uso previsto es exclusivamente el de los ocho asientos del plano de control Hive.
- No cubre los roles judge, router, face ni risk; para esos roles debe usarse Hive Assessor 1.7B.
- No sustituye al checker ni al controller guard deterministas; el modelo propone y el guard decide.
- No está probado en instancias arbitrarias de scheduling o planificación; los resultados son sobre suites held-out acotadas.
- El rendimiento del asiento controller sin guard cae a 51/60 (0.850), por lo que el guard es imprescindible en producción.
- Riesgo de alucinación en tareas fuera de dominio: no se han publicado evaluaciones de robustez fuera de las suites de cada asiento.
- Idiomas soportados no disponibles; no hay garantía de comportamiento multilingüe.
- Licencia lfm1.0 (license: other): deben revisarse las restricciones de uso comercial en el enlace de licencia del modelo base antes de desplegar en producción.
- Entrenado con una sola semilla y con 8.260 filas; la varianza entre ejecuciones no está caracterizada.
- El Q4_K_M, aunque medido (361/384), no está publicado; quien necesite cuantizaciones más agresivas deberá generarlas por su cuenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkyIsNotGreen/hive-warden-1.7b-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
- Framework Hive: https://github.com/sky-is-green/hive
- Harness de evaluación de roles: https://github.com/sky-is-green/hive/tree/main/experiments/roles
- Hive Assessor 1.7B: https://huggingface.co/SkyIsNotGreen/hive-assessor-1.7b-v1
- Hive Conductor 1.7B: https://huggingface.co/SkyIsNotGreen/hive-conductor-1.7b-v1
- Hive Reader 1.7B: https://huggingface.co/SkyIsNotGreen/hive-reader-1.7b-v1
- Hive Auditor 1.7B: https://huggingface.co/SkyIsNotGreen/hive-auditor-1.7b-v1
- Hive Dispatcher 1.7B: https://huggingface.co/SkyIsNotGreen/hive-dispatcher-1.7b-v1
- Hive Tool Manager 1.7B: https://huggingface.co/SkyIsNotGreen/hive-tool-manager-1.7b-v1
