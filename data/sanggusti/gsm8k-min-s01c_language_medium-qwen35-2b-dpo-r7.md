# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r7` es un checkpoint de ajuste fino por preferencias (DPO con función de pérdida sigmoide) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste por preferencias nativo (serie `s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el idioma `min` (minangkabau), con el objetivo de mejorar el razonamiento aritmético en ese idioma sin degradar el rendimiento en inglés.

El ajuste se realizó con LoRA sobre un conjunto de 329 pares de preferencia derivados de GSM8K en minangkabau (`sanggusti/gsm8k-min-rft-pairs`), con 3 épocas, rango LoRA 16 y beta 0,1. La evaluación reportada por el autor muestra una mejora de +3,94 puntos de precisión en `min` (de 0,2775 a 0,3169) y de +1,97 puntos en inglés (de 0,7908 a 0,8105), lo que sugiere que el ajuste no provoca olvido catastrófico en la tarea de referencia.

Se trata de un artefacto de investigación con 58 descargas y sin likes en el momento de la consulta. Su relevancia radica en documentar de forma reproducible (pines de revisión de datasets, hiperparámetros completos y ledger de experimentos) cómo aplicar DPO a modelos pequeños para lenguas de bajos recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parámetros totales | no disponible (el autor no verifica el recuento; el repo ocupa 3,9 GB) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 3072 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | `min` (minangkabau) y evaluación de regresión en inglés |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante DPO con pérdida sigmoide sobre el modelo base `Qwen/Qwen3.5-2B`, usando adaptadores LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones de entrada `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`). El entrenamiento emplea `learning_rate` 5e-6, `beta` 0,1, 3 épocas, `batch_size` 4 con acumulación de gradientes 4, scheduler coseno con `warmup_ratio` 0,03 y truncamiento `keep_end` con `max_length` 3072. La semilla es 77.

Los datos de preferencia provienen de `sanggusti/gsm8k-min-rft-pairs` (revisión fijada `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y cobertura 0,329. El autor no detalla la composición del dataset ni si hubo etapas previas de SFT o RLHF más allá de esta fase de DPO. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas de tipo GSM8K.
- Resolución de problemas matemáticos de varios pasos en minangkabau (`min`) y en inglés.
- Ajuste por preferencias para alinear las respuestas con pares de preferencia del dataset de entrenamiento.
- Capacidad multilingüe limitada a los dos idiomas evaluados (`min` e inglés); no hay evidencia de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- No se documenta soporte de contexto largo más allá de los 3072 tokens usados en entrenamiento.

## Casos de uso

- Evaluación de investigación en lenguas de bajos recursos: el checkpoint sirve como punto de referencia reproducible para medir el efecto de DPO sigmoide sobre un modelo de 2B en minangkabau, comparando contra el base fijado.
- Estudio de regresión multilingüe: permite analizar si el ajuste en `min` degrada el rendimiento en inglés, con métricas de precisión y intervalos de Wilson ya publicados.
- Línea base para experimentos de ajuste por preferencias: los hiperparámetros completos (LoRA r=16, beta=0,1, lr=5e-6) permiten replicar o variar la configuración en estudios comparativos.
- Generación de respuestas matemáticas en minangkabau para prototipos educativos: el modelo puede resolver problemas aritméticos sencillos en ese idioma, aunque con precisión del 31,69 %, adecuada solo para experimentación.
- Análisis de alineación con datos sintéticos de preferencia: útil para estudiar cómo conjuntos pequeños (329 pares) afectan al comportamiento de un modelo de 2B.
- Integración en pipelines de evaluación automatizada: el scorer `numeric_match_locale` con temperatura 0,0 y 2048 tokens máximos permite reproducir las métricas reportadas en entornos de CI de investigación.

## Benchmarks y rendimiento

Evaluación del autor con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens e intervalos de confianza Wilson al 95 %:

| Evaluación | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DPO | 0,8105 [0,788; 0,831] | 1319 | 0,7908 | +1,97 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint DPO sigmoide nativo | 0,3169 [0,292; 0,343] | 1319 | 0,2775 | +3,94 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 3,9 GB en safetensors, pero el autor advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la librería `transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r7` | no disponible (base Qwen3.5-2B) | no disponible (entrenamiento 3072) | GSM8K-min 0,3169; GSM8K-en 0,8105 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre) | no disponible | GSM8K-min 0,2775; GSM8K-en 0,7908 | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base fijado en la misma partición de evaluación; no se han publicado comparativas con otros modelos en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente como tal y remite a los informes del estudio para conocer su alcance.
- Precisión baja en minangkabau (0,3169): no es adecuado para uso en producción sin validación adicional.
- Riesgo de alucinación: no se documenta, pero al ser un ajuste DPO sobre un modelo de 2B con datos limitados (329 pares), el riesgo es relevante en tareas fuera del dominio GSM8K.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: solo se evalúan `min` e inglés; no hay evidencia de otros idiomas.
- Restricciones de licencia: la model card indica MIT, pero la información de Hugging Face no muestra licencia; conviene verificar antes de uso comercial.
- Recuento de parámetros no verificado: el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del recuento.
- Cobertura de datos limitada (0,329): el conjunto de entrenamiento cubre una fracción reducida del dataset fuente.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
