# Softsasi/Kanban-1-Planner

## Resumen

Kanban-1-Planner es un adaptador LoRA de 14B parámetros desarrollado por Softsasi, un estudio que lo publica como pesos abiertos bajo licencia Apache 2.0. No es un modelo de propósito general: es un motor especializado en generar y reparar tableros Kanban en un esquema JSON estricto y propietario, el «Softsasi Kanban Export v1», pensado para el generador e importador de tableros de la plataforma Softsasi Workspace. El modelo parte de `unsloth/Qwen3-14B-unsloth-bnb-4bit` y se ajusta mediante QLoRA sobre un dataset propio de 1.080 filas ChatML con 4.101 tareas.

La propuesta de valor es el cumplimiento de esquema: columnas con identificadores slug coherentes con `task.status`, colores hexadecimales de seis dígitos restringidos a una paleta cerrada, etiquetas de prioridad mapeadas a una lista fija, checklists agrupadas, descripciones en texto plano sin HTML y fechas ISO 8601 en UTC. Además de generar tableros desde cero, el adaptador modifica y repara JSON existente, incluyendo la migración de checklists planas, descripciones con HTML y colores con nombre a la estructura canónica.

Es relevante por su carácter vertical: en lugar de competir en razonamiento general, resuelve un problema de integración concreto (salida estructurada fiable para una aplicación) y lo hace con un coste de entrenamiento muy bajo (menos de tres horas en dos T4). Su utilidad queda acotada al ecosistema Softsasi y a tareas de planificación estructurada en inglés, bengalí y bengalí romanizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con adaptador LoRA (PEFT); QLoRA 4-bit NF4 en el ajuste |
| Parámetros totales | 14B en el modelo base; el adaptador LoRA se distribuye por separado (repo de 0,5 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (`max_seq_length=4096`); el contexto máximo del modelo base no se indica en la información disponible |
| Tipos de cuantización | QLoRA 4-bit NF4 para entrenamiento; GGUF `Q4_K_M` (9,0 GB) publicado en un repo aparte |
| Idiomas soportados | Inglés (`en`), bengalí (`bn`) y bengalí romanizado (banglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF `Q4_K_M` en `Softsasi/Kanban-1-Planner-GGUF` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-14B, un transformer decoder-only de 14B parámetros, mediante QLoRA con cuantización 4-bit NF4, rango `r=32`, `lora_alpha=32`, dropout 0 y adaptadores en las proyecciones `q/k/v/o/gate/up/down`. El entrenamiento se ejecutó con FSDP2 (sharding de datos en paralelo, `dp=2, fsdp=1`, NCCL) sobre 2 GPU NVIDIA Tesla T4 de 15 GiB, con un pico de memoria asignada de 10,85 GiB por rango y 12,53 GiB de RSS en host. La duración total fue de 2 h 53 min 5 s.

El dataset consta de 1.000 filas de entrenamiento (1.034 títulos de tarea únicos en 8 dominios) y 80 filas de validación reservadas con 125 títulos en dominios no vistos (`cybersecurity` y `logistics_ops`). Se entrenó durante 60 pasos (época 1,72; 3.623.968 tokens) con `max_seq_length=4096`, packing activado y `train_on_completions=true`, batch efectivo de 8, optimizador `adamw_8bit` y scheduler lineal con pico de `1.5e-4`, 6 pasos de calentamiento y decaimiento hasta `2.78e-6`. La pérdida de entrenamiento bajó de 0,3934 a 0,0314 (reducción del 92,03 %) y la norma de gradiente de 0,1118 a 0,0469. No se menciona RLHF ni DPO: el ajuste es supervisado sobre pares de instrucción y salida JSON.

## Capacidades

- Generación de tableros Kanban completos en JSON conforme al esquema Softsasi Export v1: claves `_softsasi_kanban_export`, `version`, `exportedAt`, `boardName`, `columns` y `tasks`.
- Producción de columnas con identificador slug sin espacios, nombre y color hexadecimal de seis dígitos restringido a la paleta de la plataforma (`#6b7280`, `#3b82f6`, `#10b981`, `#f97316`, `#a855f7`, `#ef4444`, `#eab308`, `#06b6d4`, `#ec4899`).
- Asignación de etiquetas de prioridad desde el conjunto cerrado `red`, `orange`, `yellow`, `green`, `blue`, `purple`, con correspondencia semántica a prioridad alta, media, baja y etiquetas de categoría.
- Generación de checklists agrupadas con estructura `name`, `assignedMembers` e `items` (cada ítem con `text`, `isCompleted` y `assignedMembers`).
- Descripciones en texto plano con saltos de línea `\n` y sin etiquetas HTML; fechas `dueDate` en ISO 8601 UTC (`YYYY-MM-DDTHH:MM:SS.000Z`) u omitidas.
- Ordenación entera de tareas y coherencia entre el estado de la tarea y el identificador de columna.
- Modificación y reparación de JSON existente: actualización de columnas y tareas, cambio de prioridades y plazos, reapertura o poda de tareas completadas y adición de grupos de checklist.
- Migración de estructuras heredadas: checklists planas, descripciones con HTML y colores con nombre, preservando el estado no afectado del tablero.
- Multilingüismo limitado a inglés, bengalí y bengalí romanizado.
- No se documentan capacidades de tool calling, uso de agentes, visión ni audio en la información disponible.

## Casos de uso

- Generación automática de tableros en el producto Softsasi Workspace: el modelo recibe una descripción de proyecto y devuelve el JSON que el importador de la plataforma consume directamente, sin capa de transformación intermedia, gracias al cumplimiento estricto del contrato de esquema.
- Migración de tableros heredados: se le pasa un JSON antiguo con checklists planas, HTML en descripciones y colores con nombre, y devuelve la versión canónica v1 preservando tareas, estados y miembros asignados.
- Reparación de exportaciones corruptas: dado un JSON que falla la validación (colores fuera de paleta, `status` incoherente con el `id` de columna, fechas en formato incorrecto), el adaptador reescribe solo los campos inválidos.
- Planificación de sprints desde lenguaje natural: un jefe de proyecto describe objetivos y el modelo produce columnas de flujo (por ejemplo, backlog, en curso, hecho), tareas con prioridad y plazos en UTC, útil para equipos que trabajan en bengalí o banglish y necesitan la salida en el esquema de la plataforma.
- Automatización de incorporación de equipos: generación de tableros plantilla por rol o dominio (los ocho dominios del dataset de entrenamiento) con checklists agrupadas de onboarding y miembros asignados.
- Integración en pipelines internos de gestión: el adaptador puede servirse con TGI o transformers y exponerse como endpoint que convierte texto libre en JSON validable, actuando como paso previo a la validación con JSON Schema en CI.
- Soporte a usuarios bilingües en Bangladesh: atención de instrucciones en bengalí y banglish con salida estructurada en inglés o bengalí, cubriendo un hueco que los modelos generalistas rara vez resuelven con esquema estricto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Métrica | Valor | Contexto |
|---|---|---|
| Validation loss (paso 30, época ~0,86) | 0,17946 | 80 tableros reservados, dominios no vistos |
| Validation loss (paso 60, época 1,72) | 0,2255 | 80 tableros reservados, dominios no vistos |
| Training loss final (paso 60) | 0,0314 | Reducción del 92,03 % respecto al paso 1 |
| Gradient norm final (paso 60) | 0,0469 | — |

El autor informa además de una evaluación en vivo sobre un prompt no visto («Horizon Telemetry — Sprint 4», 3 columnas, 3 tareas, temperatura 0,15, modo sin razonamiento) comparando variantes de condicionamiento del prompt con métricas de `JSON.parse()`, cumplimiento de paleta y etiquetas de prioridad; los valores numéricos de esa comparación no están completos en la información disponible. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en safetensors ocupa 0,5 GB, pero requiere cargar el modelo base Qwen3-14B para inferencia.
- En precisión completa (bf16), el modelo base de 14B necesita aproximadamente 28 GB de VRAM solo para pesos, más caché KV; en la práctica, 32 GB o más.
- Con cuantización 4-bit (el GGUF `Q4_K_M` de 9,0 GB publicado), cabe en GPU de consumo de 12 GB o más, como RTX 3060 de 12 GB, RTX 4070 Ti o RTX 4090; en 8 GB no cabe con comodidad.
- GPU de datacenter recomendadas para servicio concurrente: A100 40/80 GB, H100, L40S; el entrenamiento se realizó en 2× Tesla T4 de 15 GiB con FSDP2, lo que indica que el ajuste es viable en hardware modesto.
- Despliegue: transformers + PEFT para el adaptador, TGI (etiqueta `text-generation-inference`), llama.cpp u Ollama con el GGUF (`ollama run hf.co/Softsasi/Kanban-1-Planner-GGUF`), y vLLM si se fusionan los pesos.
- Latencia y throughput: no disponibles en la información proporcionada. La temperatura recomendada en la evaluación del autor es 0,15 y el modo sin razonamiento (*thinking off*) para minimizar latencia y desviaciones de esquema.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanban-1-Planner | 14B (adaptador LoRA) | 4.096 en entrenamiento | JSON Kanban esquema Softsasi v1, en/bn/banglish | Apache 2.0 | Hugging Face, GGUF, demo |
| Qwen3-14B (base) | 14B | Contexto nativo de Qwen3 (no indicado aquí) | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de salida estructurada genéricos | Variable | Variable | JSON Schema genérico | Variable | Hugging Face |

La comparación con alternativas de la misma categoría (motores de salida estructurada para gestión de proyectos) no está disponible en la información proporcionada. Frente a Qwen3-14B sin ajustar, la diferencia medible es la tasa de conformidad con el esquema Softsasi y la cobertura de bengalí y banglish en el dominio de planificación; no hay datos públicos que cuantifiquen esa diferencia más allá de las pérdidas de validación del autor.

## Limitaciones y advertencias

- Especialización estrecha: fuera del esquema Softsasi Export v1 y de tareas de planificación, el adaptador no aporta ventajas sobre el modelo base y puede degradar respuestas de propósito general.
- Dependencia de la plataforma: el esquema, la paleta de colores y el mapeo de etiquetas son propietarios de Softsasi Workspace; reutilizarlo en otra aplicación exige adaptar el consumidor o reentrenar.
- Idiomas limitados a inglés, bengalí y banglish; no hay evidencia de calidad en castellano ni en otras lenguas.
- Dataset pequeño (1.080 filas, 60 pasos de entrenamiento): riesgo de sobreajuste al estilo del dataset y de escasa generalización a dominios distintos de los ocho entrenados; la pérdida de validación subió de 0,17946 en el paso 30 a 0,2255 en el paso 60, lo que sugiere que el punto óptimo pudo estar antes del final del entrenamiento.
- Riesgo de alucinación estructural: puede inventar campos, omitir `exportedAt` o producir fechas no válidas; se recomienda validar siempre la salida con JSON Schema antes de importarla.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; la model card no incluye MMLU, HumanEval ni evaluaciones estándar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-14B tiene sus propios términos que deben respetarse; el adaptador no exime de esa obligación.
- Sin soporte documentado de tool calling, agentes multi-paso, visión ni audio; no debe asumirse por herencia del modelo base.
- El repo tiene 70 descargas y 1 like en el momento de la consulta: ecosistema y validación comunitaria muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Softsasi/Kanban-1-Planner
- Modelo base: https://huggingface.co/unsloth/Qwen3-14B-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/Softsasi/Kanban-1-Planner-Dataset
- GGUF Q4_K_M: https://huggingface.co/Softsasi/Kanban-1-Planner-GGUF
- Demo interactiva: https://huggingface.co/spaces/Softsasi/Kanban-1-Planner-Demo
- App estática de la demo: https://softsasi-kanban-1-planner-demo.static.hf.space
- Notebook de fusión y cuantización: https://www.kaggle.com/code/shakilanowersamrat/kanban-1-planner-q4-k-m-gguf-merge-push
- Colección Softsasi Enterprise AI Suite: https://huggingface.co/collections/Softsasi/softsasi-enterprise-ai-suite
- Plataforma Softsasi Workspace: https://www.softsasi.com/account#kanban
- Perfil del autor: https://huggingface.co/Softsasi
- Unsloth Studio: https://github.com/unslothai/unsloth
