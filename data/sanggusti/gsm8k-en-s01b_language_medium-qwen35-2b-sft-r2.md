# sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino supervisado (SFT) con LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (serie `s01b_language_medium`, semilla 22). El modelo se ha entrenado exclusivamente con datos en inglés del conjunto `sanggusti/gsm8k-en-rft` (914 filas), orientado a mejorar el razonamiento aritmético de tipo GSM8K en un modelo de 2B de parámetros.

Se trata de un artefacto de investigación con 59 descargas y sin likes, cuyo interés principal no es el rendimiento absoluto (la mejora sobre el base es de +0,30 puntos en inglés nativo, dentro del intervalo de confianza), sino el diseño experimental: evalúa la transferencia cross-lingual del ajuste en inglés hacia indonesio, javanés, minangkabau y sundanés, con deltas positivos de entre +1,67 y +4,17 puntos en los anclajes en inglés.

El checkpoint se distribuye en formato `safetensors` con un tamaño de repositorio de 3,9 GB, etiquetado con la arquitectura `qwen3_5_text` y la librería `transformers`. La model card declara licencia MIT y idioma inglés, aunque la metadata de Hugging Face no refleja ni licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer, modelo base Qwen/Qwen3.5-2B) |
| Parametros totales | 2B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (declarado en la model card); evaluado además en indonesio, javanés, minangkabau y sundanés |
| Licencia | MIT (según model card); no disponible en la metadata de Hugging Face |
| Formato de pesos | safetensors (tamaño de repositorio: 3,9 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA del base `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen 3.5 en su variante de 2B parámetros. El entrenamiento emplea SFT con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y módulos lineales completos: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, además de `in_proj_a`, `in_proj_b`, `in_proj_qkv` y `in_proj_z` (proyecciones internas típicas de capas SSM/híbridas o de atención lineal).

Hiperparámetros: `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `min_lr_ratio=0.0`, 3 épocas y `train_on_inputs=True`. El conjunto de datos es `sanggusti/gsm8k-en-rft` en la revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`, con 914 filas (cobertura 0,914). No se documenta número de tokens de entrenamiento, composición completa del dataset ni uso de RLHF/DPO (el método declarado es RFT-SFT, sin detalle del proceso RFT).

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K (problemas de matemáticas de primaria en inglés).
- Resolución de problemas matemáticos en formato de respuesta numérica, evaluada con el scorer `numeric_match_locale`.
- Transferencia cross-lingual parcial: el ajuste en inglés mejora el rendimiento en indonesio, javanés, minangkabau y sundanés respecto al base.
- Evaluación con decodificación greedy (`temperature=0.0`) y `max_tokens=2048`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada (el modelo base Qwen 3.5 podría soportarlo, pero no se documenta en esta ficha).
- Capacidades multilingües: inglés como idioma de entrenamiento; evaluación adicional en cuatro idiomas de Indonesia.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en transferencia cross-lingual: el checkpoint permite reproducir el experimento de ajustar en inglés y medir el efecto en indonesio, javanés, minangkabau y sundanés usando los splits de evaluación referenciados (`sanggusti/gsm8k-id`, `gsm8k-jv`, `gsm8k-min`, `gsm8k-su` y sus variantes round-trip).
- Estudio de métodos de preferencia: forma parte de la serie `s01b_language_medium` y sirve como punto de comparación frente a otros checkpoints de la misma serie (distintas semillas, métodos o configuraciones de idioma) para aislar el efecto del ajuste LoRA.
- Evaluación de robustez de razonamiento matemático en modelos pequeños: con 2B parámetros y 0,79 de accuracy en GSM8K inglés, es útil como baseline de bajo coste para comparar técnicas de SFT/RFT.
- Prototipado de asistentes matemáticos en inglés: para preguntas de aritmética escolar con respuesta numérica, el modelo puede desplegarse en local con `transformers` y decodificación greedy.
- Análisis de degradación cross-lingual: los resultados en javanés, minangkabau y sundanés (0,26–0,30 en el anclaje en inglés frente a 0,65–0,68 en round-trip) permiten estudiar cómo el idioma de evaluación afecta a la precisión de un modelo ajustado solo en inglés.
- Reproducibilidad de experimentos: la model card documenta pins de dataset, revisión, semilla y configuración de la serie, lo que facilita replicar el entrenamiento en entornos de investigación con una sola GPU consumer.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, `temperature=0.0`, `max_tokens=2048`, intervalos de Wilson al 95 %, `n=1319` en todos los casos. El delta es la diferencia en puntos de accuracy respecto al base fijado, evaluado en el mismo split.

| Eval | Condición | Accuracy | Base | Delta |
|---|---|---|---|---|
| en | nativo (train y eval en inglés) | 0,7938 [0,771; 0,815] | 0,7908 | +0,30 |
| en (pro1) | nativo en la reinstanciación pro1 | 0,7498 [0,726; 0,772] | 0,7460 | +0,38 |
| id | anclaje en inglés (entrenado en en) | 0,6929 [0,668; 0,717] | 0,6619 | +3,11 |
| id (rt) | split round-trip | 0,7430 [0,719; 0,766] | ? | ? |
| jv | anclaje en inglés (entrenado en en) | 0,2767 [0,253; 0,301] | 0,2350 | +4,17 |
| jv (rt) | split round-trip | 0,6717 [0,646; 0,697] | ? | ? |
| min | anclaje en inglés (entrenado en en) | 0,2957 [0,272; 0,321] | 0,2775 | +1,82 |
| min (rt) | split round-trip | 0,6482 [0,622; 0,674] | ? | ? |
| su | anclaje en inglés (entrenado en en) | 0,2608 [0,238; 0,285] | 0,2441 | +1,67 |
| su (rt) | split round-trip | 0,6785 [0,653; 0,703] | ? | ? |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 3,9 GB en safetensors; el modelo base es de 2B parámetros, por lo que en fp16 se espera un consumo del orden de 4–5 GB de VRAM más overhead de contexto y KV cache (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: no disponible. Por tamaño del base (2B), cabría en GPUs consumer con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 8 GB de VRAM en fp16; en cuantización 4-bit podría caber en 6 GB (estimación no confirmada).
- Opciones de despliegue: `transformers` (librería declarada en la model card). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al publicarse solo en safetensors, sería necesario convertir a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2` | 2B (base Qwen3.5-2B) | no disponible | 0,7938 | MIT (model card) | Hugging Face, 59 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | no disponible | 0,7908 | no disponible | Hugging Face |
| Otros checkpoints de la serie `s01b_language_medium` | 2B | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

La comparativa se limita al base, ya que no se han encontrado en la información proporcionada otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo califica como "research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para uso en producción.
- Mejora marginal en inglés: el delta de +0,30 puntos en el split nativo está dentro del intervalo de confianza de Wilson, por lo que la mejora sobre el base no es estadísticamente concluyente.
- Rendimiento muy bajo en idiomas de Indonesia cuando se evalúa con el anclaje en inglés (0,26–0,30 en javanés, minangkabau y sundanés), aunque sube a 0,65–0,68 en los splits round-trip.
- Riesgo de alucinación: no se documenta ninguna evaluación de alucinación ni de fidelidad factual; el modelo está ajustado solo para respuestas numéricas de GSM8K.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: la model card declara MIT, pero la metadata de Hugging Face no refleja licencia; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de cualquier uso comercial.
- Idiomas: el entrenamiento es exclusivamente en inglés; el soporte multilingüe es una consecuencia observada, no un objetivo de entrenamiento.
- Contexto: no se documenta la longitud de contexto soportada, lo que impide garantizar el comportamiento en conversaciones multi-turno largas.
- Datos de entrenamiento: el dataset tiene solo 914 filas y no se documenta su composición ni el proceso RFT en detalle, lo que limita la reproducibilidad completa del estudio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Splits de evaluación citados en la model card:
  - https://huggingface.co/datasets/sanggusti/gsm8k-en
  - https://huggingface.co/datasets/sanggusti/gsm8k-en-pro1
  - https://huggingface.co/datasets/sanggusti/gsm8k-id
  - https://huggingface.co/datasets/sanggusti/gsm8k-id-rt
  - https://huggingface.co/datasets/sanggusti/gsm8k-jv
  - https://huggingface.co/datasets/sanggusti/gsm8k-jv-rt
  - https://huggingface.co/datasets/sanggusti/gsm8k-min
  - https://huggingface.co/datasets/sanggusti/gsm8k-min-rt
  - https://huggingface.co/datasets/sanggusti/gsm8k-su
  - https://huggingface.co/datasets/sanggusti/gsm8k-su-rt
