# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

Checkpoint de ajuste fino por preferencias (DPO con pérdida sigmoide) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de ajuste fino de preferencias nativo (serie `s01c_language_medium`, semilla 11). El objetivo declarado es mejorar el rendimiento en tareas de razonamiento matemático (GSM8K) en el idioma `min` (minangkabau), un idioma de bajos recursos, sin degradar significativamente el rendimiento en inglés.

El modelo se entrena con LoRA sobre un conjunto de 329 pares de preferencias derivados de `sanggusti/gsm8k-min-rft-pairs`, con una ventana máxima de 3072 tokens y 3 épocas. Se trata de un artefacto de investigación con 113 descargas y sin likes en el momento de la consulta; su relevancia radica en documentar el efecto de DPO en un idioma de bajos recursos y su impacto medido en la regresión de inglés.

El modelo base tiene 2B parámetros según su nombre, pero el recuento de parámetros del checkpoint no está verificado y no se infiere tamaño de pesos ni VRAM a partir de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del base indica 2B, sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; evaluación también en inglés |
| Licencia | MIT (según frontmatter de la model card); el campo de licencia de la ficha de HF figura como no disponible |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se ajusta mediante DPO con pérdida sigmoide (`loss_types: ['sigmoid']`, `beta: 0.1`) usando LoRA (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) sobre todos los módulos lineales (`all-linear`), con módulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv` y `out_proj`. Los hiperparámetros incluyen `learning_rate: 5e-06`, `batch_size: 4`, `gradient_accumulation_steps: 4`, `per_device_batch_size: 1`, `n_epochs: 3`, `lr_scheduler_type: cosine` con `scheduler_num_cycles: 0.5`, `warmup_ratio: 0.03`, `max_grad_norm: 1.0`, `weight_decay: 0.0`, `train_on_inputs: True` y `truncation_mode: keep_end`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y una cobertura de 0.329. No se detalla la composición completa del dataset ni si hubo etapas previas de SFT o RLHF más allá del pipeline RFT que sugiere el nombre del dataset. La evaluación se realiza con el scorer `numeric_match_locale` a temperatura 0.0 y máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento matemático orientado a problemas de tipo GSM8K, con mejora medida en `min` (+3.71 puntos de precisión sobre el base).
- Evaluación de regresión en inglés: mantiene el rendimiento del base (+0.53 puntos), lo que sugiere que el ajuste DPO no degrada la capacidad en inglés.
- Capacidad multilingüe limitada a los idiomas evaluados (`min` e inglés); no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- No se documenta capacidad de código ni de matemáticas más allá de GSM8K.

## Casos de uso

- Investigación sobre ajuste fino de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 11, hiperparámetros documentados) para estudiar el efecto de DPO sigmoide en `min` frente a otros métodos y configuraciones.
- Evaluación de regresión multilingüe: útil para medir si el ajuste en un idioma de bajos recursos degrada el rendimiento en inglés, gracias a la evaluación documentada en ambos idiomas con intervalos de Wilson.
- Reproducción de experimentos: los pins de datos, la configuración de serie (`configs/series/s01c_language_medium.yaml`) y el ledger de estudio permiten reproducir el entrenamiento y la evaluación.
- Prototipado de resolución de problemas aritméticos en minangkabau: el modelo puede usarse para generar soluciones paso a paso en `min` sobre problemas de tipo GSM8K, con la precisión documentada (0.3146) como referencia realista.
- Base para ajustes posteriores: al ser un checkpoint LoRA sobre Qwen3.5-2B, puede servir como punto de partida para experimentos adicionales de DPO o SFT en el mismo idioma.
- Análisis de artefactos de investigación: útil para estudios de reproducibilidad que comparen checkpoints de la misma serie con distintas semillas o configuraciones de idioma.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens, intervalos de Wilson al 95 %:

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DPO | 0.7961 [0.773, 0.817] | 1319 | 0.7908 | +0.53 |
| min | Checkpoint DPO-sigmoide nativo | 0.3146 [0.290, 0.340] | 1319 | 0.2775 | +3.71 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros no está verificado y no se infiere tamaño de pesos ni VRAM a partir de él; el tamaño del repo es de 3.9 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + DPO) | No verificado (base 2B por nombre) | No disponible (entrenamiento 3072) | en: 0.7961; min: 0.3146 | MIT (model card) | Hugging Face, 113 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (por nombre) | No disponible | en: 0.7908; min: 0.2775 | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la única comparación documentada es frente al modelo base en el mismo split de evaluación.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica que es un "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Precisión baja en el idioma objetivo: 0.3146 en `min` sobre GSM8K, lo que limita su uso en aplicaciones reales que requieran fiabilidad matemática.
- Riesgo de alucinación: no se documenta evaluación de alucinación ni de robustez fuera de GSM8K.
- Sesgos conocidos: no disponibles.
- Cobertura de datos reducida: solo 329 filas de entrenamiento con cobertura 0.329, lo que puede limitar la generalización.
- Licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Idiomas: solo se documentan `min` e inglés; no hay garantías para otros idiomas.
- Sin datos de cuantización ni de despliegue eficiente documentados.
- El recuento de parámetros no está verificado; no deben inferirse requisitos de hardware a partir del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
