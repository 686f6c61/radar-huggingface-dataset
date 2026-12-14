# Physicsru/compgen-checkpoints

## Resumen

Physicsru/compgen-checkpoints no es un modelo único, sino una colección de 15 checkpoints derivados de Qwen3-4B-Base que documentan un estudio controlado sobre generalización composicional. La pregunta central es si un modelo puede componer habilidades que solo ha visto de forma aislada: se entrenan 25 operadores de cadena con nombres opacos (`func_0` a `func_24`) y se prueba la composición de 12 operadores retenidos que nunca aparecen compuestos en los datos de entrenamiento. Cada checkpoint es una celda del estudio; los pares de carpetas aíslan un único efecto (datos de co-ocurrencia, demos de composición, profundidad, RL).

El modelo base es Qwen3-4B-Base (4.000 millones de parámetros, transformer denso), sobre el que se aplica una cadena de etapas: RFT sobre ejecución de código, una etapa "closed-book" con 20.000 tareas atómicas y 12.000 composiciones de operadores de entrenamiento, y desde ahí celdas de SFT con formato recall-then-assemble y ejecuciones GRPO. El repositorio ocupa 314,3 GB porque almacena 15 directorios completos de modelo en fp32 (unos 16 GB cada uno).

Su relevancia es metodológica e interpretativa: los resultados cuantifican cómo la co-ocurrencia de habilidades atómicas en una misma respuesta y las demos de composición disparan la precisión en composiciones retenidas (de 0,65/0,16 a 0,93/0,47 en el contraste más limpio), y cómo el RL puede derivar hacia errores de aridad que se detectan con una métrica específica. No está pensado como modelo de producción, sino como material reproducible para investigación en generalización composicional e interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base) |
| Parametros totales | 4.000 millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en fp32; no se documentan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, `model.safetensors` ≈ 16 GB por checkpoint) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B-Base sin modificaciones estructurales: transformer denso con atención estándar. La innovación no está en el modelo sino en el protocolo de entrenamiento. La tarea define 25 operadores de cadena con nombres opacos, entre ellos `func_3` (ordenar caracteres) y `func_24` (transformación de palíndromo con backtracking y un parámetro `depth` semánticamente no usado). El modelo aprende primero cada operador como habilidad atómica en modo closed-book: dado `def main_solution(x): return func_3(x)` y una entrada, debe recordar el cuerpo del operador y escribir un programa. Después se entrena sobre composiciones construidas solo con 13 operadores de entrenamiento; los 12 restantes nunca se componen en los datos de entrenamiento y se reservan para evaluar.

La cadena de linaje parte de Qwen3-4B-Base, pasa por una etapa 1 de RFT sobre ejecución de código, una etapa 1.5 closed-book (20.000 tareas atómicas de profundidad 1 sobre los 25 operadores más 12.000 composiciones de profundidad 2-4 con operadores de entrenamiento, en prosa y un bloque de código) que produce `stage15b-init`, y desde ahí las celdas SFT (2 épocas, batch 128, LR 2e-5, semilla 1) y las ejecuciones GRPO (KL 0,01 respecto al init, 100 pasos). Todas las celdas SFT comparten las mismas 10.000 tareas atómicas (400 por operador, los 25 operadores) y difieren en cómo se empaquetan esas tareas en las respuestas y qué filas de composición se añaden. El formato de respuesta recall-then-assemble incluye un bloque `Recall func_N: <gloss>` con la definición por operador y un bloque `Assemble:` con todas las definiciones más `main_solution`. Las cuatro celdas `sft-d1-s1`, `sft-v1-s1`, `sft-c1-s1` y `sft-eco-s1` forman un diseño 2x2 (co-ocurrencia sí/no x demos sí/no).

## Capacidades

- Recuperación de definiciones de operadores de cadena a partir de su nombre opaco (habilidad atómica closed-book).
- Composición de operadores en programas anidados de profundidad 4 y 8, incluidos operadores retenidos no vistos en composición durante el entrenamiento.
- Generación de código Python ejecutable en el formato recall-then-assemble.
- Razonamiento multi-paso sobre cadenas de anidamiento puras de hasta profundidad 20 (`f1(f2(...f20(x)))`).
- Capacidad de generalización composicional medida con métricas específicas (precisión d4/d8, cadenas d20, tasa de error de aridad).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Investigación en generalización composicional: usar los pares de checkpoints (`sft-matched-isolated-s1` frente a `sft-matched-grouped-s1`, o `sft-d1-s1` frente a `sft-v1-s1`) para reproducir los contrastes del estudio con flujo de tareas y pasos idénticos.
- Estudio de formatos de elicitación: comparar `stage15b-init` con cualquier celda `sft-*` para medir el efecto del formato recall-then-assemble sobre la precisión en composiciones retenidas (de 0,03/0,00 a valores superiores).
- Análisis de deriva en RL: usar `rl-mda-step5`, `rl-mda-step50` y `rl-mda-step100` para observar cómo la tasa de error de aridad de `func_24` pasa de 6% a 44% y a 0,3% a lo largo del entrenamiento.
- Diagnóstico de errores de aridad: la métrica de aridad sobre `Recall func_24` permite aislar un fallo concreto (pérdida del segundo parámetro) y estudiar su relación con la precisión en cadenas d20.
- Reproducibilidad de semillas en RL: comparar `rl-r1a-step100` y `rl-r1b-step100`, con el mismo pool e init, para cuantificar la varianza entre semillas (d20 0,61 frente a 0,89; error de aridad 25% frente a 1%).
- Evaluación de currículos de profundidad: contrastar `sft-c4-s1` (demos de profundidad 2) con `sft-c4b-s1` (profundidad 2-4, mismo número de filas) para medir el efecto de la profundidad de las demos (0,70/0,12 frente a 0,90/0,62).
- Docencia y divulgación: los checkpoints y los conjuntos de evaluación (`eval/heldout_trees_d1-8.parquet`, `eval/heldout_chains_d1-20.parquet`) sirven como ejemplo reproducible de diseño experimental controlado en IA.

## Benchmarks y rendimiento

Los datos publicados son resultados internos del estudio, no benchmarks estándar. Precisión en composiciones con operadores retenidos (d4 / d8 salvo indicación):

| Contraste | Sin | Con | Efecto |
|---|---|---|---|
| Co-ocurrencia atómica (flujo y pasos idénticos) | `sft-matched-isolated-s1`: 0,65 / 0,16 | `sft-matched-grouped-s1`: 0,93 / 0,47 | +0,28 / +0,31 |
| Co-ocurrencia atómica (modelos del paper) | `sft-v1-s1`: 0,53 / 0,09 | `sft-eco-s1`: 0,97 / 0,73 | +0,44 / +0,64 |
| Demos de composición (atómicas single-task) | `sft-d1-s1`: 0,00 / 0,00 | `sft-v1-s1`: 0,53 / 0,09 | +0,53 / +0,09 |
| Demos de composición (atómicas en grupos) | `sft-c1-s1`: 0,66 / 0,08 | `sft-eco-s1`: 0,97 / 0,73 | +0,31 / +0,65 |
| Profundidad de las demos | `sft-c4-s1`: 0,70 / 0,12 | `sft-c4b-s1`: 0,90 / 0,62 | +0,20 / +0,50 |
| RL con buen resultado (cadenas d20) | `sft-eco-s1`: 0,50 | `rl-mdb-step100`: 0,95 | +0,45 |
| RL con deriva (cadenas d20) | `sft-eco-s1`: 0,50 | `rl-r1a-step100`: 0,61 | +0,11; error de aridad en `func_24` 25% |
| Solo semilla (cadenas d20) | `rl-r1a-step100`: 0,61 | `rl-r1b-step100`: 0,89 | error de aridad 25% frente a 1% |
| Misma ejecución RL en el tiempo (cadenas d20) | `rl-mda-step5`: 0,82 | `rl-mda-step50`: 0,57; `rl-mda-step100`: 0,93 | error de aridad 6% → 44% → 0,3% |
| El formato recall-then-assemble | `stage15b-init`: 0,03 / 0,00 | cualquier `sft-*` | efecto positivo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en fp32 cada checkpoint ocupa unos 16 GB de pesos, por lo que la inferencia requiere aproximadamente 16-18 GB de VRAM según el framework y la longitud de secuencia.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para fp32; una RTX 3090 (24 GB) también debería acomodar un checkpoint fp32.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) en fp32; en GPUs de 16 GB haría falta conversión a fp16/bf16 o cuantización, no documentada en el repositorio.
- Opciones de despliegue: transformers con `AutoModelForCausalLM.from_pretrained(repo, subfolder=...)` y `torch_dtype=torch.float32`; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación usa decodificación greedy con 3.072 tokens nuevos, lo que implica generaciones largas y costosas en fp32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Physicsru/compgen-checkpoints | 4.000 M | no disponible | Estudio de generalización composicional (15 checkpoints) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | 4.000 M | no disponible en la información | Modelo base generalista | Apache 2.0 | Hugging Face |
| Modelos de investigación en composicionalidad de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría (estudios de generalización composicional con checkpoints públicos) no está disponible en la información proporcionada. El único punto de referencia claro es el propio modelo base Qwen3-4B-Base, del que estos checkpoints heredan arquitectura y tamaño.

## Limitaciones y advertencias

- No es un modelo de propósito general: está especializado en la tarea de 25 operadores de cadena y su vocabulario efectivo de habilidades es limitado.
- El idioma declarado es únicamente inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación en la recuperación de definiciones de operadores: el fallo de aridad en `func_24` (pérdida del segundo parámetro) aparece en hasta el 44% de los bloques en algunos checkpoints RL, lo que evidencia inconsistencias en el recall.
- Alta varianza entre semillas en RL: con el mismo pool e init, la precisión en cadenas d20 varía entre 0,61 y 0,89 y el error de aridad entre 1% y 25%.
- El repositorio pesa 314,3 GB por almacenar 15 copias fp32; la descarga completa es costosa y conviene usar `subfolder` para bajar solo el checkpoint necesario.
- No se documentan cuantizaciones, por lo que el despliegue en GPUs de menos de 16 GB requiere conversión manual no validada por el autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está diseñado ni evaluado para producción; los resultados del estudio no garantizan comportamiento fuera del dominio de los operadores de cadena.
- No hay soporte documentado de tool calling, agentes, visión ni modo thinking; no debe asumirse ninguna de estas capacidades.
- Los resultados de benchmarks estándar no están publicados, lo que impide comparar su calidad general frente a otros modelos de 4.000 millones de parámetros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Physicsru/compgen-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Conjunto de evaluación de árboles retenidos: `eval/heldout_trees_d1-8.parquet` (incluido en el repositorio)
- Conjunto de evaluación de cadenas retenidas: `eval/heldout_chains_d1-20.parquet` (incluido en el repositorio)
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
