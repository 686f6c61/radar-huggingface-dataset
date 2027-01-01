# paultang0516/PPO-MC-Count4-Blocksworld-WordSort-s42

## Resumen

`PPO-MC-Count4-Blocksworld-WordSort-s42` es un repositorio de artefactos de investigación publicado por el usuario `paultang0516` que agrupa pares de políticas (actor) y funciones de valor (critic) entrenadas con PPO para tres tareas de razonamiento de un solo turno: Count4, Blocksworld y Word Sort. No es un modelo único, sino tres checkpoints independientes almacenados como subcarpetas (`count4-step100`, `blocksworld-step100` y `wordsort-step50`) dentro de un mismo repo de Hugging Face.

Los experimentos parten de dos modelos base distintos: Qwen2.5-3B-Instruct para Count4 y Qwen3-0.6B para Blocksworld y Word Sort. Todos usan la semilla 42, GAE a nivel de token con γ = λ = 1, 8 prompts por paso y 16 muestras por prompt, y un esquema de PPO con un epoch y dos minibatches por paso. El objetivo declarado es comparar el valor estimado por el critic con el retorno medio Monte Carlo de continuaciones generadas por el propio actor, por lo que el interés principal es metodológico más que de despliegue en producción.

La relevancia actual del repo es limitada: 0 descargas, 0 likes, creado el 2027-01-01, y la model card advierte de que los resultados de evaluación están excluidos. Su utilidad es reproducir o auditar el entrenamiento de critics de PPO con head escalar sobre modelos Qwen, no usar el modelo como asistente general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct y Qwen3-0.6B) con critic de token classification y head escalar |
| Parametros totales | No disponible (heredados de Qwen2.5-3B-Instruct y Qwen3-0.6B; el repo no los reporta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repo; los límites de respuesta usados en entrenamiento son 2.048 (Count4), 12.288 (Blocksworld) y 8.192 (Word Sort) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | `other` con `license_name: per-model`: Qwen Research License para derivados de Qwen2.5-3B-Instruct y Apache 2.0 para derivados de Qwen3-0.6B |
| Formato de pesos | safetensors (subcarpetas `actor/` y `critic/`, cada una con su tokenizer) |

## Arquitectura y entrenamiento

Cada subcarpeta contiene un actor (`AutoModelForCausalLM`) y un critic (`AutoModelForTokenClassification` con head escalar de valor), ambos inicializados desde el modelo base correspondiente. El critic se evaluó con `logits[0, -1, 0]` sin sigmoid, leyendo el valor bruto en la última posición de un prefijo no padded. El entrenamiento usa PPO token-level con GAE γ = λ = 1, learning rate 1e-6 para el actor y 1e-5 para el critic, pérdida KL en el actor y recompensa para el critic sin término KL. Cada paso de PPO comprende un epoch con dos minibatches por modelo, 8 prompts y 16 muestras por prompt, con semilla 42 y parada temprana según el calendario original.

Los tres runs son de un solo turno y difieren en inicialización, temperatura, límite de respuesta y número de pasos: Count4 desde Qwen2.5-3B-Instruct (100 pasos, temperatura 1.0, 2.048 tokens), Blocksworld desde Qwen3-0.6B (100 pasos, temperatura 0.9, 12.288 tokens) y Word Sort desde Qwen3-0.6B (50 pasos, temperatura 0.9, 8.192 tokens). El repo excluye estados del optimizador, muestras de entrenamiento y resultados de evaluación; solo se conservan pesos post-actualización de actor y critic, tokenizers y `training_summary.json`.

## Capacidades

- Generación de texto con los modelos base Qwen2.5-3B-Instruct y Qwen3-0.6B (heredadas, no específicas del entrenamiento PPO).
- Estimación de valor de prefijos de respuesta mediante el critic de token classification con head escalar.
- Evaluación on-policy de continuaciones comparando el valor del prefijo con el retorno medio Monte Carlo (recompensa 1 para aciertos, 0 para errores, y 0 / −0,1 para respuestas mal formadas según la tarea).
- Razonamiento de un solo turno en las tres tareas de entrenamiento: Count4, Blocksworld y Word Sort.
- No se documenta soporte de tool calling, agentes, multimodalidad, audio ni modos de razonamiento extendido adicionales.

## Casos de uso

- Investigación en aprendizaje por refuerzo: comparar la estimación del critic con el retorno Monte Carlo de continuaciones generadas por el actor para estudiar sesgos de value estimation.
- Auditoría de entrenamientos PPO: reproducir la configuración (semilla 42, γ = λ = 1, 8 prompts, 16 muestras, 100 pasos) y contrastarla con `training_summary.json`.
- Estudio de tareas de planificación: usar Blocksworld y Word Sort como bancos de prueba para analizar cómo el ajuste PPO modifica la política de un modelo pequeño de 0,6B.
- Baseline para métodos de crítica: emplear el head escalar del critic como línea base frente a estimadores alternativos de valor en modelos Qwen.
- Experimentos de formato de evaluación: replicar la función de valor por prefijo con plantilla de chat y reglas de parada originales para validar pipelines de evaluación.
- Investigación educativa sobre PPO: analizar las diferencias de configuración entre tareas (temperatura, límites de respuesta, tamaño de modelo base) en un mismo repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de evaluación están excluidos del repositorio, por lo que no hay tablas de MMLU, HumanEval, GSM8K ni puntuaciones de las tareas Count4, Blocksworld o Word Sort.

## Requisitos de hardware

- VRAM estimada: no disponible en el repo. Orientativamente y por el tamaño de los modelos base, el run de Count4 (Qwen2.5-3B-Instruct en bf16) requiere aproximadamente 6–7 GB para solo pesos y más con caché KV para respuestas de hasta 2.048 tokens; los runs de Blocksworld y Word Sort (Qwen3-0.6B en bf16) requieren alrededor de 1,5–2 GB de pesos, pero con límites de respuesta de 12.288 y 8.192 tokens el consumo de caché KV crece de forma significativa.
- GPU recomendadas: no especificadas. Para el de 3B basta una RTX 4090 o una A100/H100 si se busca mayor throughput; para los de 0,6B con respuestas largas es recomendable al menos 24 GB para mantener los 12.288 tokens de contexto de respuesta con margen.
- Cabe en GPU consumer: sí, en GPUs con 8 GB o más para Count4 en bf16 o cuantizado, y en GPUs de 4 GB o más para los de 0,6B con límites de respuesta moderados.
- Opciones de despliegue: Transformers con soporte para token classification de Qwen2 y Qwen3 (el ejemplo de la model card); no se documentan plantillas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PPO-MC-Count4-Blocksworld-WordSort-s42 | base 3B y 0,6B (no reportados) | límites de respuesta 2.048 / 12.288 / 8.192 | per-model (Research Qwen2.5 / Apache 2.0 Qwen3) | HF, 0 descargas, 0 likes | Repo de artefactos PPO, sin benchmarks publicados |
| Qwen2.5-3B-Instruct | ~3B | 32.768 en el modelo base | Qwen Research License | HF | Modelo base del run Count4, con benchmarks oficiales |
| Qwen3-0.6B | ~0,6B | 32.768 en el modelo base | Apache 2.0 | HF | Modelo base de los runs Blocksworld y Word Sort |
| Otros repos de PPO con value head sobre Qwen | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables directos en la información disponible |

## Limitaciones y advertencias

- Uso comercial restringido: los checkpoints derivados de Qwen2.5-3B-Instruct heredan la Qwen Research License, que limita el uso comercial; los derivados de Qwen3-0.6B están bajo Apache 2.0. Hay que revisar `NOTICE.txt` y `license_link` antes de cualquier reutilización.
- No es un modelo de propósito general: es un conjunto de artefactos de investigación para evaluación Monte Carlo de critics de PPO; no se documentan resultados de calidad de la política.
- Riesgo de alucinación: no disponible, porque no se han publicado evaluaciones de las respuestas del actor.
- Idiomas: no documentados; se asume lo soportado por los modelos base, pero sin confirmación.
- Contexto: los límites de 12.288 y 8.192 tokens corresponden a los límites de respuesta en entrenamiento, no necesariamente a la ventana total del modelo base.
- El critic devuelve un valor escalar bruto sin sigmoid; una lectura incorrecta (aplicando sigmoid o leyendo una posición distinta a `len(prompt_ids) + t - 1`) invalida la estimación.
- El repo descarta estados del optimizador, muestras de entrenamiento y resultados de evaluación, lo que dificulta reproducir exactamente los runs sin el pipeline externo.
- Repo con 0 descargas y 0 likes y fecha de creación 2027-01-01: disponibilidad y mantenimiento no garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/paultang0516/PPO-MC-Count4-Blocksworld-WordSort-s42
- Aviso de licencia y atribución: https://huggingface.co/paultang0516/PPO-MC-Count4-Blocksworld-WordSort-s42/blob/main/NOTICE.txt
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
