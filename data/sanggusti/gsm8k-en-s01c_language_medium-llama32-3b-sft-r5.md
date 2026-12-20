# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino (LoRA SFT con RFT, es decir, *rejection fine-tuning* o SFT sobre trayectorias filtradas) publicado por el usuario `sanggusti` sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio de *native preference tuning* denominado `s01c_language_medium`, con semilla 55 y entrenamiento en inglés sobre un subconjunto de 914 filas del dataset `sanggusti/gsm8k-en-rft`.

El modelo resuelve un problema acotado: mejorar la precisión aritmética de un modelo de 3B parámetros en tareas de razonamiento matemático tipo GSM8K en inglés, y medir cómo se transfiere esa mejora a otros idiomas (indonesio, javanés, minangkabau y sundanés) en condiciones de "anclaje en inglés". Es relevante como artefacto de investigación reproducible: publica hiperparámetros completos, revisión exacta del dataset, método de puntuación (`numeric_match_locale`) e intervalos de confianza Wilson al 95 % para cada evaluación.

Se distribuye como adaptador LoRA en formato safetensors con la librería `transformers`, licencia MIT y pipeline `text-generation`. El repositorio ocupa 6,5 GB, aunque el tamaño real de los pesos no se especifica y no debe inferirse del recuento de parámetros sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA sobre `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | No disponible (el recuento de parámetros del repo figura como "sin verificar") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés declarado (`language: [en]`); evaluación adicional en indonesio (`id`), javanés (`jv`), minangkabau (`min`) y sundanés (`su`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA, librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA de rango 16 (`lora_r: 16`), `lora_alpha: 32`, `lora_dropout: 0.05` y módulos lineales completos (`k_proj`, `q_proj`, `gate_proj`, `o_proj`, `up_proj`, `down_proj`, `v_proj`). El entrenamiento se realizó durante 3 épocas con `batch_size: 4`, tasa de aprendizaje 2e-4, scheduler coseno con `num_cycles: 0.5`, `warmup_ratio: 0.03`, `max_grad_norm: 1.0`, `weight_decay: 0.0` y `train_on_inputs: True`. El método declarado es RFT-SFT (SFT sobre trayectorias de rechazo) aplicado a un dataset de 914 filas (`sanggusti/gsm8k-en-rft`, revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con cobertura 0.914.

No se documenta en la model card el número exacto de tokens de entrenamiento, la composición completa del dataset ni si hubo fases adicionales de RLHF o DPO más allá del RFT-SFT. Tampoco se describen innovaciones técnicas propias del autor (decodificación especulativa, atención lineal, etc.). El interés técnico del artefacto reside en la trazabilidad: hiperparámetros, revisión del dataset, semilla y configuración de serie (`configs/series/s01c_language_medium.yaml`) están explicitados, lo que permite reproducir el experimento.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Razonamiento matemático de tipo GSM8K en inglés: la evaluación principal reporta 0.7612 de precisión con `numeric_match_locale` a temperatura 0.0 y 2048 tokens máximos.
- Capacidad multilingüe limitada y medida empíricamente: 0.5815 en indonesio, 0.2441 en minangkabau, 0.2335 en sundanés y 0.2153 en javanés, todas en condición de "anclaje en inglés".
- No se documenta soporte de *tool calling*, *function calling*, uso de agentes, modo de razonamiento explícito (etiquetas think), visión ni audio.
- Formato de salida orientado a respuestas numéricas evaluables mediante `numeric_match_locale`.

## Casos de uso

- Investigación sobre transferencia interlingüe de razonamiento matemático: el checkpoint sirve como punto de comparación en estudios que miden cuánto de la mejora en inglés se transfiere a idiomas de bajos recursos (indonesio, javanés, minangkabau, sundanés) bajo condiciones de anclaje.
- Reproducción de experimentos de preferencia nativa: al publicar semilla, hiperparámetros y revisión del dataset, permite replicar exactamente la configuración `s01c_language_medium` y contrastar resultados con otros checkpoints de la misma serie.
- Evaluación de métodos RFT-SFT en modelos pequeños: útil para comparar, sobre un backbone de 3B parámetros, si el RFT-SFT con LoRA mejora la precisión aritmética frente a SFT estándar o ajuste completo.
- Generación de respuestas numéricas en pipelines de evaluación automatizada: el scorer `numeric_match_locale` a temperatura 0.0 encaja en baterías de test reproducibles donde se necesita salida determinista.
- Estudio de degradación multilingüe: sirve para cuantificar la caída de precisión al aplicar un modelo afinado solo en inglés sobre preguntas en idiomas locales, como base para diseñar estrategias de aumento de datos.
- Prototipado docente o de laboratorio: al ser un adaptador LoRA sobre Llama 3.2 3B Instruct con licencia MIT, es adecuado para prácticas de ajuste fino y evaluación en entornos académicos con recursos limitados.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0.0, máximo 2048 tokens e intervalos Wilson al 95 %. No hay referencia del modelo base disponible en la matriz (`Base: ?`, `Delta: ?`).

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | nativo, contraste con base | 0.7612 [0.737, 0.783] | 1319 | ? | ? |
| id | anclaje en inglés, contraste con base | 0.5815 [0.555, 0.608] | 1319 | ? | ? |
| jv | anclaje en inglés, contraste con base | 0.2153 [0.194, 0.238] | 1319 | ? | ? |
| min | anclaje en inglés, contraste con base | 0.2441 [0.222, 0.268] | 1319 | ? | ? |
| su | anclaje en inglés, contraste con base | 0.2335 [0.211, 0.257] | 1319 | ? | ? |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de un adaptador LoRA sobre un modelo base de 3B parámetros, el requisito vendrá determinado por el backbone `meta-llama/Llama-3.2-3B-Instruct` más el adaptador, pero no se publican cifras concretas.
- GPU recomendadas: no disponible. No se especifican A100, H100, RTX 4090 ni otros modelos.
- Cabe en GPU de consumo: no confirmado en la información proporcionada; no se publican requisitos de memoria.
- Opciones de despliegue: la model card declara `transformers` como librería y el repo está etiquetado con `text-generation-inference` y `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama u otras.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, y la model card no incluye referencias al modelo base (`Base: ?`). La comparación cuantitativa con alternativas como el propio `meta-llama/Llama-3.2-3B-Instruct` u otros ajustes de 3B parámetros no puede realizarse con los datos disponibles.

| Modelo | Parámetros | Contexto | Precisión GSM8K-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r5` | No disponible (base 3B) | No disponible | 0.7612 (n=1319) | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B (según nombre del backbone) | No disponible | No disponible | Llama 3.2 Community License | Hugging Face |
| Alternativas de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer su alcance.
- Sin referencia del modelo base: los deltas frente al backbone no están publicados (`Base: ?`, `Delta: ?`), por lo que no se puede atribuir la mejora observada al ajuste fino sin una evaluación adicional.
- Rendimiento multilingüe bajo: en javanés (0.2153), sundanés (0.2335) y minangkabau (0.2441) la precisión cae drásticamente respecto al inglés (0.7612), lo que desaconseja su uso directo en esos idiomas.
- Entrenamiento solo en inglés: el dataset de ajuste es `gsm8k-en-rft`; no hay evidencia de ajuste en otros idiomas.
- Sesgos conocidos: no documentados en la model card; al heredar el backbone Llama 3.2, los sesgos del modelo base no se han caracterizado aquí.
- Riesgo de alucinación: no evaluado en la información disponible; el dominio de evaluación se limita a respuestas numéricas verificables.
- Restricciones de licencia: el adaptador se publica con licencia MIT, pero el uso del modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, con sus propios términos para uso comercial.
- Contexto e idiomas: la longitud de contexto no se declara en la model card; debe consultarse en la documentación del modelo base.
- Tamaño del repo (6,5 GB) y recuento de parámetros sin verificar: no deben usarse para estimar VRAM ni tamaño real de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (id): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
