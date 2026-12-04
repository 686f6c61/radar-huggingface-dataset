# sublayerAI/sublayer-orchestrator-4b

## Resumen

`sublayer-orchestrator-4b` es un ajuste fino de 4.205.751.296 parámetros desarrollado por Sublayer AI sobre el modelo base `Qwen/Qwen3.5-4B` (clase `Qwen3_5ForCausalLM`). Está entrenado específicamente para orquestación multi-paso, planificación de uso de herramientas (tool-use) y manejo estructurado de rechazos y errores. Su propósito no es ser un modelo generalista, sino un componente especializado dentro de arquitecturas de agentes: el módulo que decide qué herramienta invocar, con qué argumentos y en qué orden.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y está disponible en formato safetensors con un tamaño de repositorio de 8,4 GB (lo que corresponde a pesos en bf16/fp16 para los ~4,2 mil millones de parámetros). La librería de referencia es `transformers` y el pipeline declarado es `text-generation`.

La relevancia actual del modelo radica en su enfoque en evaluación controlada: el autor publica un protocolo de evaluación con conjuntos de test congelados y disjuntos en nombres de herramientas, y una métrica primaria estricta (`strict_task_pass`) que exige parseo, validación de esquema, secuencia exacta de herramientas y argumentos exactos, o bien un rechazo correcto. Sin embargo, la tabla de resultados del model card aparece sin valores numéricos publicados, por lo que el rendimiento real no puede verificarse con la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), ajuste fino del base Qwen/Qwen3.5-4B |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3.5-4B`, un transformer decoder-only de la familia Qwen3.5 con clase de implementación `Qwen3_5ForCausalLM`. No se documentan innovaciones arquitectónicas propias: se trata de un ajuste fino supervisado (fine-tuning) sobre el modelo base, sin que la model card detalle si hubo RLHF, DPO u otras fases de alineamiento posteriores.

El entrenamiento se orienta a tres objetivos declarados: orquestación multi-paso, planificación de tool-use y manejo estructurado de rechazos y errores. La evaluación se realizó en un conjunto de test congelado y disjunto en nombres de herramientas (tool-name-disjoint), lo que sugiere que el modelo se entrena y evalúa con herramientas no vistas durante el entrenamiento, una práctica relevante para medir generalización en orquestación. No se especifican el número de tokens de entrenamiento, la composición del dataset ni los hiperparámetros.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`) y rol de sistema configurable.
- Planificación de orquestación multi-paso: descomposición de tareas y selección secuencial de herramientas.
- Tool calling / function calling con ejecución controlada de esquemas (validación de esquema declarada en la evaluación).
- Selección de herramienta y generación de argumentos exactos para invocaciones.
- Detección de rechazo y manejo de errores: el modelo está entrenado para emitir rechazos correctos cuando la tarea no es ejecutable o la herramienta no existe.
- Capacidades multilingües: no disponible (los idiomas no están documentados).
- Modo thinking, visión o audio: no disponible (no se documentan).

## Casos de uso

- Orquestación de agentes en producción: el modelo actúa como planificador que recibe una tarea en lenguaje natural y emite una secuencia de llamadas a herramientas con argumentos validables contra un esquema JSON, lo que encaja en pipelines de agentes donde se requiere parseo determinista.
- Enrutamiento de herramientas en asistentes corporativos: dado un catálogo de funciones internas (APIs, consultas a bases de datos, acciones sobre CRM), el modelo selecciona la herramienta adecuada y construye los argumentos, reduciendo la lógica de enrutamiento manual.
- Manejo de errores y rechazos controlados: en sistemas donde una invocación incorrecta tiene coste (operaciones financieras, cambios de estado), el modelo puede emitir un rechazo estructurado en lugar de alucinar una llamada, gracias a su entrenamiento específico en detección de rechazo.
- Automatización de flujos multi-paso en CI/CD: planificación de secuencias de acciones (build, test, despliegue) con argumentos exactos y validación de esquema antes de la ejecución.
- Capa de planificación en arquitecturas multi-agente: el modelo de 4B puede desempeñar el rol de orquestador ligero que delega subtareas a modelos mayores o a servicios especializados, manteniendo bajo el coste de inferencia del planificador.
- Evaluación y benchmarking de tool-use: al publicar un protocolo de evaluación con test congelado y disjunto en nombres de herramientas, sirve como referencia para comparar orquestadores en entornos controlados.
- Asistentes de soporte técnico con acciones: conversaciones multi-turno donde el modelo decide cuándo consultar documentación, cuándo escalar y cuándo rechazar una petición fuera de alcance.

## Benchmarks y rendimiento

El model card declara una evaluación controlada frente al base `Qwen/Qwen3.5-4B` con métricas primaria (`strict_task_pass`) y secundarias (selección de herramienta, corrección de argumentos, ejecución de esquema controlado, completitud multi-paso, detección de rechazo/error). Sin embargo, la tabla publicada contiene únicamente guiones («—») en todas las celdas, sin valores numéricos.

| Metrica | Qwen/Qwen3.5-4B (base) | Orchestrator-4B |
|---|---|---|
| `strict_task_pass` | — | — |
| Tool selection | — | — |
| Argument correctness | — | — |
| Multi-step completion | — | — |
| Refusal / error detection | — | — |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4,5-5 GB de pesos; en 4 bits: alrededor de 2,5-3 GB. No se distribuyen variantes GGUF oficiales, por lo que la cuantización requeriría conversión propia.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para despliegue con concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 con holgura.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en bf16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza.
- Opciones de despliegue: `transformers` (soporte nativo declarado), vLLM y TGI para serving con arquitectura Qwen3.5, llama.cpp/Ollama solo tras conversión a GGUF (no oficial).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sublayer-orchestrator-4b | ~4,2 B | no disponible | Orquestación y tool-use | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Modelo generalista | según base (no disponible) | Hugging Face |
| Alternativas de orquestación de ~4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La tabla de benchmarks del model card está vacía (todos los valores son «—»), por lo que no hay evidencia numérica publicada del rendimiento frente al base.
- No se documentan los idiomas soportados; el comportamiento multilingüe es incierto y no debe asumirse.
- No se especifica la longitud de contexto del modelo base ni la efectiva tras el ajuste fino.
- Al ser un ajuste fino especializado en orquestación, su rendimiento en tareas generales de texto puede degradarse respecto al base; no está pensado como modelo de propósito general.
- Riesgo de alucinación en nombres de herramientas o argumentos fuera del catálogo visto en entrenamiento; el propio autor evalúa con herramientas disjuntas, lo que indica conciencia de este riesgo, pero no publica los resultados.
- No se distribuyen cuantizaciones oficiales (GGUF, AWQ, GPTQ); cualquier despliegue en hardware limitado requiere conversión y validación propias.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte por parte del autor.
- El enlace al informe de evaluación del model card apunta a una URL de GitHub con una nota de sustitución («replace with your exact GitHub URL»), lo que sugiere que el enlace puede no estar operativo; conviene verificarlo antes de citarlo.
- El número de descargas (420) y likes (1) es bajo, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sublayerAI/sublayer-orchestrator-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe de evaluación controlada (enlace declarado en el model card, posiblemente no operativo): https://github.com/sublayer-ai/sublayer-orchestrator-4b/blob/main/docs/model2_evaluation_report.md
