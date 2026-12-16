# sanggusti/dev-gsm8k-min-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de investigación derivado de `Qwen/Qwen3.5-2B` mediante ajuste por preferencias (preference tuning) con LoRA, desarrollado por el usuario sanggusti. Forma parte de un estudio de ajuste por preferencias nativo (configuración `s01a_language_medium`) orientado a lenguas de bajos recursos, en concreto el idioma min (minangkabau), y evaluado sobre el conjunto GSM8K en min y en inglés.

El modelo no es un lanzamiento de producción, sino un checkpoint de desarrollo («pilot/smoke run») concebido para medir el efecto del ajuste por preferencias sobre el razonamiento matemático en un idioma de bajos recursos. El repositorio ocupa 3,9 GB y se distribuye en formato safetensors con la librería `transformers`, bajo arquitectura `qwen3_5_text`.

Su relevancia es metodológica: documenta de forma trazable (dataset fijado por revisión, hiperparámetros de LoRA y evaluación con intervalos de Wilson) un experimento reproducible de preference tuning sobre un modelo de 2B, con resultados de exactitud medidos tanto en min (0,3184) como en inglés (0,7991) sobre 1319 ejemplos de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, según tag de Hugging Face) |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | min (minangkabau); el autor declara `language: [min]` en la model card |
| Licencia | MIT (según el frontmatter de la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos lineales completos (`all-linear`), incluyendo proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) y proyecciones específicas de la arquitectura (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`). El entrenamiento usa `batch_size=4`, `learning_rate=0.0002` (el nombre del run sugiere 5e-6, pero la tabla de hiperparámetros indica 0.0002), programador coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`, durante 3 épocas.

El dataset de entrenamiento es `sanggusti/gsm8k-min-rft-pairs` en la revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`, con 329 filas y una cobertura de 0,329. El método es preference tuning (el nombre del run indica DPO con función sigmoide, aunque la model card no detalla la función de pérdida ni si hubo una fase previa de SFT o RFT). La evaluación se realiza con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y un máximo de 2048 tokens.

## Capacidades

- Generación de texto y resolución de problemas matemáticos de tipo GSM8K (razonamiento aritmético de varios pasos).
- Evaluación bilingüe: el checkpoint se mide tanto en min (minangkabau) como en inglés, lo que indica cierta transferencia entre idiomas.
- Ajuste por preferencias orientado a investigación: el modelo está optimizado para estudiar el efecto del preference tuning en lenguas de bajos recursos.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- No se documenta soporte multilingüe más allá del par min/inglés evaluado.

## Casos de uso

- Investigación en preference tuning para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible frente al modelo base `Qwen/Qwen3.5-2B` en el conjunto GSM8K-min, con intervalos de confianza de Wilson publicados.
- Evaluación de transferencia cross-lingüe: permite medir cuánto del ajuste en minangkabau se transfiere al inglés (0,7991 de exactitud en inglés frente a 0,3184 en min sobre 1319 ejemplos).
- Línea base para experimentos de DPO/LoRA: los hiperparámetros y la revisión del dataset están fijados en la model card, lo que facilita replicar o variar el run (por ejemplo, cambiar la función de pérdida o el learning rate).
- Análisis de calibración y robustez numérica: al usar un scorer de coincidencia numérica con locale y decodificación determinista, es útil para estudiar errores de formato y de razonamiento aritmético en modelos pequeños.
- Prototipado de asistentes matemáticos en minangkabau: aunque con exactitud limitada (0,3184), puede emplearse en demos internas para evaluar la viabilidad de tutores o correctores aritméticos en ese idioma.
- Estudio de eficiencia de LoRA en modelos de 2B: el conjunto de módulos entrenables (`all-linear` con proyecciones específicas) permite analizar qué capas contribuyen más al ajuste de preferencias.

## Benchmarks y rendimiento

Datos publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %):

| Eval | Condición | Exactitud | n | Base | Delta | Dataset de evaluación |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,3184 [0,294; 0,344] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0,7991 [0,777; 0,820] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@7b1298ef` |

La model card indica que la referencia del modelo base está fijada y evaluada sobre el mismo split, pero los valores de base y delta figuran como «?» en la tabla proporcionada, por lo que no se pueden reportar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 3,9 GB en safetensors, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño del modelo a partir del tamaño de los pesos.
- GPU recomendadas: no disponible. Al tratarse de un modelo derivado de una familia de 2B, cabría esperar ejecución en GPU de consumo, pero no hay datos confirmados en la información proporcionada.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: `transformers` (librería declarada en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1` | no disponible (base Qwen3.5-2B) | no disponible | GSM8K-min 0,3184; GSM8K-en 0,7991 (n=1319) | MIT (model card) | Hugging Face, 47 descargas |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (según nombre del modelo) | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |
| Otros checkpoints del estudio `s01a_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (modelos de 2B ajustados para lenguas de bajos recursos) más allá del propio modelo base.

## Limitaciones y advertencias

- Checkpoint de desarrollo («pilot/smoke run»): no está pensado para producción y sus hiperparámetros completos no están registrados en el repositorio.
- Exactitud limitada en el idioma objetivo: 0,3184 en GSM8K-min, con un intervalo de Wilson de [0,294; 0,344] sobre 1319 ejemplos.
- Riesgo de alucinación y errores aritméticos: es un modelo de 2B ajustado con 329 filas de entrenamiento, por lo que la generalización fuera del dominio GSM8K no está garantizada.
- Cobertura de datos reducida: el dataset de entrenamiento tiene 329 filas con cobertura 0,329, lo que limita la diversidad de estilos y problemas.
- Idiomas: solo se declara min (minangkabau) en la model card; el rendimiento en otros idiomas no está documentado.
- Licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar antes de un uso comercial.
- Sin datos de cuantización ni de despliegue optimizado: no se documentan variantes GGUF, AWQ ni GPTQ, ni requisitos de VRAM verificados.
- Inconsistencia en el learning rate: el nombre del run indica `lr5e6` mientras que la tabla de hiperparámetros indica 0.0002; debe confirmarse antes de replicar el experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
