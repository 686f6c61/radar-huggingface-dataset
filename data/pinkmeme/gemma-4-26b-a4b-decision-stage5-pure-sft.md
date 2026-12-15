# pinkmeme/gemma-4-26b-a4b-decision-stage5-pure-sft

## Resumen

`gemma-4-26b-a4b-decision-stage5-pure-sft` es un ajuste fino completo (full fine-tuning) del modelo `google/gemma-4-26B-A4B-it` desarrollado por el usuario pinkmeme, orientado a tareas de decisión con salida de probabilidad calibrada sobre un conjunto cerrado de 255 opciones. El modelo se publica en Hugging Face bajo la librería `halo`, con pesos en formato safetensors y un repositorio de 51,6 GB.

Se trata de un modelo MoE de 25,8 mil millones de parámetros totales con 4 mil millones activos, heredado de la arquitectura Gemma-4 (128 expertos, `hidden_size=2816`). La innovación principal es la combinación de atención bidireccional híbrida (capas locales causales y capas globales bidireccionales) con una cabeza de lectura de decisión de 255 vías (`readout.safetensors`), entrenada sin fusiones de pesos ni adaptadores (α = 0,0) en dos etapas sobre 2× NVIDIA B300.

Es relevante porque propone una alternativa a los pipelines de "decision models" basados en merging o LoRA, con métricas publicadas en el `apolinario/decision-index` (Edición 0.3) y en paneles OOD decontaminados, además de un router MoE verificado como saludable. Su uso está restringido por la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma-4) con atención bidireccional híbrida (`noncausal_full_attention`) |
| Parametros totales | 25.805.936.206 (≈25,8B) |
| Parametros activos | ≈4B (128 expertos) |
| Longitud de contexto | no disponible (entrenamiento con `max_length=4096`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | gemma |
| Formato de pesos | safetensors (+ `readout.safetensors`) |
| Libreria | halo |
| Modelo base | google/gemma-4-26B-A4B-it |
| Tamano del repo | 51,6 GB |
| Descargas / likes | 24 / 0 |
| Fecha de creacion | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un MoE con 128 expertos y `hidden_size=2816`. El ajuste modifica la atención: las capas locales de ventana deslizante permanecen causales, mientras que las capas globales de atención completa pasan a ser bidireccionales (`bidirectional_attention: true`). Se entrena el backbone completo (todos los expertos, router, atención y embeddings) bajo `expert_parallel_size=2`, con `padding_free=true`, `balance_rank_loads=true`, `bf16_optimizer=true` y `fsdp_defer_grad_sync=true`; solo se congelan los módulos `*vision_tower*` y `*embed_vision*`. Se añade una cabeza lineal de lectura de 255 vías inicializada desde `lm_head`, con `bias=false`, bloqueada a 255 códigos de un solo token verificados (`stage5_option_codes.json`).

El entrenamiento se realizó en dos etapas sobre 2× NVIDIA B300, con `GBS=128`, `max_length=4096`, `shuffle_options=true`, `weight_decay=0.05`, `adam_beta2=0.95` y `loss_type="hybrid_ce"`. La Stage 5A-v1 usó 307.756 filas (314.096 slots, 90,41% soft targets, 2.451 pasos, 1 época, LR de backbone 3,5e-6→3,5e-7 con 4% warmup, LR de readout 2,0e-5, Brier/EMD/LS 0,50/0,50/0,03, semilla 501). La Stage 5B-v1 (el modelo publicado) usó 49.966 filas al 100% soft targets, 1 época, LR de backbone 1,2e-6→1,2e-7 con 8% warmup, LR de readout 6,0e-6, Brier/EMD/LS 0,75/0,50/0,02, semilla 502. No se empleó destilación desde modelos de decisión: las probabilidades sintéticas provienen de `google/gemma-4-31B-it` con `T=1.25` y de datasets abiertos anotados por humanos. La calibración nativa usa `T=1.0`.

## Capacidades

- Decisión sobre un conjunto cerrado de 255 opciones con salida de probabilidad calibrada (cabeza de lectura dedicada).
- Atención bidireccional en capas globales, útil para tareas que requieren ver la secuencia completa antes de decidir.
- Capacidades heredadas del modelo base Gemma-4 26B-A4B-it: generación de texto, razonamiento, código y matemáticas (no verificadas de forma independiente en esta ficha).
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: lectura de alta K (`K=32..180`) entrenada para evitar el hambre de slots finales; verificación offline con `K=150` y `p_gold=0.9985`.
- Verificación de salud del router MoE: deriva media del 1,45%, CV máximo 0,00155 (estado HEALTHY).

## Casos de uso

- Enrutamiento y clasificación de tickets en atención al cliente: el modelo asigna probabilidades calibradas sobre 255 categorías cerradas, lo que permite umbrales de confianza y derivación a agentes humanos cuando la probabilidad máxima es baja.
- Moderación de contenido con taxonomía fija: al emitir una distribución sobre códigos predefinidos, se puede integrar en pipelines de revisión con umbrales por categoría y auditoría de calibración (ECE publicado).
- Sistemas de recomendación de acciones en flujos de trabajo: seleccionar entre un catálogo cerrado de decisiones (aprobar, rechazar, escalar, etc.) con probabilidad asociada para priorización.
- Evaluación automática de respuestas en pipelines de anotación: usar la cabeza de lectura para puntuar opciones candidatas en tareas de elección múltiple sobre datos en inglés.
- Detección de cuándo invocar una herramienta (when-to-call): los benchmarks RAGTruth y When2Call publicados por el autor (49,97% y 63,11%) indican que el modelo está orientado a decidir si se debe llamar a una herramienta o recuperar contexto.
- Clasificación de documentos en procesos de back-office: con contexto de hasta 4096 tokens en entrenamiento, puede procesar contratos o correos en inglés y asignar una de las 255 etiquetas con nivel de confianza.
- Investigación sobre modelos de decisión sin merging: sirve como referencia reproducible (α = 0,0, receta completa) para estudiar calibración y atención bidireccional en MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (media de 3 semillas: 42, 43, 44; T = 1,0; panel OOD decontaminado):

| Metrica | Stage 5A-v1 | Stage 5B-v1 (este modelo) | Stage 5B-v2 |
|---|---:|---:|---:|
| OpenDecisions Acc (CC / NLL / ECE / Cov@5%) | 82,91% (75,61% / 0,4689 / 0,0243 / 59,61%) | 82,99% (75,69% / 0,4934 / 0,0593 / 59,35%) | 82,44% (74,70% / 0,4908 / 0,0409 / 54,08%) |
| JevBench Acc (CC / NLL / Flip) | 90,61% (87,10% / 0,2506 / 1,28%) | 90,61% (87,06% / 0,2782 / 1,76%) | 91,12% (87,79% / 0,2411 / 1,64%) |
| DI-15 Matched (Strict-12 / NLL / ECE) | 69,64% (64,42% / 0,5498 / 0,0191) | 70,32% (65,04% / 0,5950 / 0,0618) | 69,92% (64,69% / 0,5648 / 0,0376) |
| RAGTruth / When2Call | 45,67% / 63,11% | 49,97% / 63,11% | 50,66% / 64,00% |
| Deriva del router | 1,39% | 1,45% | 1,24% |
| Composite | 77,82 | 78,18 | 77,92 |

Indice oficial `apolinario/decision-index` (Edicion 0.3, `complete=True`, 43 benchmarks, 140.178 filas):

| Metrica | Stage 5B-v1 | Stage 5B-v2 |
|---|---:|---:|
| Public Decision Index (`balanced_skill`) | 54,36 | 54,05 |
| Balanced Raw | 65,50 | 65,37 |
| Breadth Skill | 53,48 | no disponible |
| Latencia batch-1 p50 | 86,96 ms | no disponible |
| Paridad argmax batch-1 | 99,47% | no disponible |

En comparación cara a cara sobre los 37 benchmarks del índice, Stage 5B-v1 gana 20, pierde 14 y empata 3 frente a Stage 5B-v2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta un pico de 50,36 GiB durante la sonda de inferencia offline con `K=150` en precisión nativa; el repositorio ocupa 51,6 GB en safetensors.
- GPU recomendadas: NVIDIA B300 (usadas en entrenamiento y verificación); para inferencia en precisión completa se requiere un acelerador con al menos ~52 GB de VRAM (A100 80GB, H100 80GB, B200/B300).
- GPU de consumo: no cabe en GPU de consumo en precisión nativa; con cuantización a 4 bits podría reducirse a ~13-15 GB, pero no hay datos publicados de cuantización ni de calidad tras cuantizar.
- Opciones de despliegue: librería `halo` (usada por el autor); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El formato safetensors permite cargarlo con transformers si la arquitectura Gemma-4 está soportada.
- Latencia y throughput: latencia batch-1 p50 de 86,96 ms en el Decision Index; no hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (Composite OOD) | Disponibilidad |
|---|---|---|---|---|---|
| Stage 5B-v1 (este modelo) | 25,8B totales / 4B activos | no disponible (entreno 4096) | gemma | 78,18 | Hugging Face |
| Stage 5B-v2 (hermano) | 25,8B / 4B | no disponible | gemma | 77,92 | Hugging Face |
| Stage 5A-v1 | 25,8B / 4B | no disponible | gemma | 77,82 | Hugging Face |
| Stage 4B Branch_D_final | 1,1M + LoRA | no disponible | no disponible | 76,49 | no disponible |
| google/gemma-4-26B-A4B-it (base) | 25,8B / 4B | no disponible | gemma | no disponible | Hugging Face |

No se dispone de comparativas con modelos de decisión de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Tarea restringida: la cabeza de lectura está bloqueada a 255 códigos de un solo token; no es un modelo de propósito general para generación abierta.
- Calibración: aunque se reporta ECE, el valor de ECE en OpenDecisions (0,0593) y DI-15 (0,0618) es superior al de la Stage 5A-v1 (0,0243 y 0,0191), lo que indica peor calibración en esos paneles pese a la mejor precisión.
- Sesgos: no se documentan análisis de sesgo; al derivar de Gemma-4 hereda los sesgos del modelo base y de los datasets sintéticos y anotados.
- Riesgo de alucinación: no evaluado en la model card; la salida probabilística reduce el riesgo en clasificación cerrada, pero no lo elimina en tareas abiertas.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos antes de desplegar en producción.
- Longitud de contexto: el entrenamiento usó `max_length=4096`; no se documenta la ventana máxima efectiva del modelo base.
- Dependencia de la librería `halo`: no se documenta compatibilidad con stacks estándar (vLLM, TGI, llama.cpp), lo que puede complicar el despliegue.
- Modelo de nicho con 24 descargas y 0 likes; sin validación independiente por parte de terceros.
- La atención bidireccional en capas globales puede afectar a tareas de generación autoregresiva estándar; no se documenta su comportamiento fuera de la tarea de decisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pinkmeme/gemma-4-26b-a4b-decision-stage5-pure-sft
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo de destilación: https://huggingface.co/google/gemma-4-31B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/pinkmeme/gemma-4-26b-a4b-decision-data
- Librería Halo: https://github.com/whitecircle/halo
