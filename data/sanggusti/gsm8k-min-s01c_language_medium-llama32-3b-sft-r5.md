# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino (SFT con LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de "native preference tuning" (configuración `s01c_language_medium`). El modelo está entrenado específicamente para resolver problemas aritméticos del conjunto GSM8K en la lengua min (minangkabau), un idioma de Indonesia con recursos limitados, y se enmarca en una línea de trabajo de investigación sobre ajuste de preferencias para lenguas de bajos recursos.

Técnicamente, el checkpoint parte de la arquitectura Llama 3.2 de 3B parámetros (transformador denso con RoPE y GQA, según la familia base) y aplica un LoRA de rango 16 sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) durante 3 épocas sobre 427 filas del dataset `sanggusti/gsm8k-min-rft`. El resultado se evalúa con el scorer `numeric_match_locale` sobre 1319 ejemplos, obteniendo una precisión de 0,3882 (IC Wilson 95 %: [0,362; 0,415]).

Su relevancia es acotada pero clara: es un artefacto de investigación reproducible (semilla 55, revisiones de dataset fijadas) que documenta cómo el ajuste fino de preferencias y SFT afectan a un modelo de 3B en una tarea numérica y en un idioma de bajos recursos. No está pensado como modelo de producción generalista, sino como evidencia empírica dentro de un estudio comparativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.2, base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3B (heredados de la base; recuento sin verificar en el repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (la base Llama 3.2 3B-Instruct soporta 128k tokens, pero el checkpoint no lo declara explícitamente) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no especificada) |
| Idiomas soportados | `min` (minangkabau) según el campo `language` de la model card; la base soporta multilingüe pero el ajuste se centra en `min` |
| Licencia | MIT (según frontmatter de la model card; el campo de licencia de HF aparece como "no disponible") |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA de `meta-llama/Llama-3.2-3B-Instruct`, un transformador denso de 3B parámetros de la familia Llama 3.2. El procedimiento es SFT (supervised fine-tuning) con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) aplicado a todos los módulos lineales (`o_proj`, `up_proj`, `down_proj`, `k_proj`, `v_proj`, `q_proj`, `gate_proj`). Se entrenó durante 3 épocas con `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `scheduler_num_cycles=0.5` y `train_on_inputs=True`, con semilla 55.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y una cobertura de 0,427. El estudio se enmarca en una línea de "native preference tuning" con configuraciones por serie (`s01c_language_medium`), y el checkpoint se evalúa con el scorer `numeric_match_locale` (temperatura 0,0, máximo 2048 tokens) sobre 1319 ejemplos del split `sanggusti/gsm8k-min@d468efb6`. La model card no detalla innovaciones arquitectónicas adicionales más allá del propio procedimiento LoRA/SFT.

## Capacidades

- Generación de texto en min (minangkabau) y, por herencia de la base, en otros idiomas que soporte Llama 3.2 3B-Instruct.
- Resolución de problemas aritméticos de tipo GSM8K, con evaluación mediante coincidencia numérica (`numeric_match_locale`).
- Razonamiento paso a paso (la base Llama 3.2 3B-Instruct está orientada a instrucciones y razonamiento; el ajuste refuerza la tarea numérica).
- Generación de código y matemáticas básicas heredadas de la base (no reforzadas específicamente en este checkpoint).
- Soporte de tool calling / function calling: heredado de la base Llama 3.2 Instruct, no verificado en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este checkpoint.
- Capacidades multilingües: limitadas al alcance de la base; el ajuste se centra en `min`.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación reproducible en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación dentro del estudio `s01c_language_medium`, con semilla y revisiones de datos fijadas, para medir el efecto de RFT-SFT sobre GSM8K en min.
- Evaluación de técnicas LoRA en modelos de 3B: permite reproducir el pipeline (r=16, alpha=32, 3 épocas, lr=2e-4) sobre la base Llama 3.2 3B-Instruct y comparar curvas de precisión con otros checkpoints de la misma serie.
- Benchmarking de razonamiento numérico multilingüe: útil para medir cómo un modelo de 3B ajustado en un idioma de bajos recursos generaliza o no en tareas aritméticas (GSM8K-min), con el scorer `numeric_match_locale` como métrica.
- Educación y divulgación en minangkabau: como demostrador de que un modelo de 3B puede abordar problemas aritméticos escolares en una lengua regional con recursos limitados, aunque con precisión moderada (~39 %).
- Punto de partida para ajustes posteriores: al ser un LoRA sobre una base instruct, puede servir como inicialización para experimentos adicionales de SFT o DPO en min u otras lenguas de Indonesia.
- Análisis de linaje y trazabilidad de experimentos: el checkpoint documenta configuraciones (`configs/series/s01c_language_medium.yaml`), revisiones de dataset y exports de evaluación, lo que lo hace útil como artefacto de auditoría metodológica.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,3882 [0,362; 0,415] (Wilson 95 %) | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |

La model card indica que la referencia base está fijada y evaluada en el mismo split, pero los valores de base y delta aparecen como "?" (no disponibles). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de 3B en fp16, se suele requerir en torno a 6-7 GB de VRAM, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponibles. Por tamaño de la base (3B), cabría esperar compatibilidad con GPUs consumer de gama alta (por ejemplo, RTX 3090/4090) y GPUs de datacenter (A100, H100), pero no se documenta.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: la model card declara `library_name: transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/gsm8k-min-...-llama32-3b-sft-r5`) | 3B | No disponible | GSM8K-min: 0,3882 (n=1319) | MIT (según model card) | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128k (según la familia) | No disponible en la información | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma tarea (GSM8K en min) o en el mismo rango de tamaño.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "Research artifact; see the study reports for scope", sin garantías de uso en producción.
- Precisión moderada: 0,3882 en GSM8K-min implica que aproximadamente el 61 % de los problemas evaluados no se resuelven correctamente.
- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste sobre Llama 3.2 3B, hereda los sesgos de la base.
- Riesgo de alucinación: no cuantificado; en tareas aritméticas y en un idioma de bajos recursos, el riesgo de respuestas plausibles pero incorrectas es relevante.
- Limitaciones de contexto e idioma: el ajuste se centra en `min` (minangkabau); el comportamiento en otros idiomas no está verificado. La longitud de contexto efectiva del checkpoint no se declara.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de Hugging Face aparece como "no disponible"; además, la base Llama 3.2 tiene su propia licencia comunitaria, por lo que conviene verificar la compatibilidad antes de uso comercial.
- Caveats para producción: el recuento de parámetros del repo no está verificado; el tamaño del repo (6,5 GB) sugiere pesos en precisión alta, pero no se detalla la cuantización. No hay datos de latencia, throughput ni despliegue recomendado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r5
- Dataset de entrenamiento: `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`)
- Dataset de evaluación: `sanggusti/gsm8k-min@d468efb6`
- Modelo base: `meta-llama/Llama-3.2-3B-Instruct`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
