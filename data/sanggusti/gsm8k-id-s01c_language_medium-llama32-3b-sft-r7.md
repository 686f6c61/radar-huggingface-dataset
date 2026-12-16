# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint de ajuste fino derivado de `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario `sanggusti` dentro de un estudio de investigación sobre ajuste fino con preferencias nativas (denominado `s01c_language_medium`). El modelo se ha entrenado mediante RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) con LoRA, sobre el conjunto de datos `sanggusti/gsm8k-id-rft`, orientado a razonamiento matemático en indonesio.

Resuelve un problema concreto de investigación: mejorar el rendimiento de un modelo pequeño (3B parámetros) en tareas de aritmética y razonamiento numérico en un idioma de bajos recursos como el indonesio, partiendo de un modelo base entrenado principalmente en inglés. Es relevante como artefacto reproducible de un estudio sistemático sobre ajuste fino con preferencias en idiomas de bajos recursos, con semilla fija (77) y configuración de hiperparámetros documentada.

El modelo tiene 3B parámetros (según el modelo base), una longitud de contexto heredada del modelo base (no especificada en la model card), y se distribuye en formato safetensors con un tamaño de repositorio de 6,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptadores LoRA entrenados |
| Parametros totales | 3B (heredados de `meta-llama/Llama-3.2-3B-Instruct`; no verificado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) según el campo `language`; no se detallan otros idiomas |
| Licencia | MIT (según el frontmatter de la model card) |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros. Sobre él se aplica un ajuste fino con LoRA de rango 16 (`lora_r: 16`), `lora_alpha: 32`, `lora_dropout: 0.05` y módulos entrenables `all-linear` (target modules: `k_proj`, `up_proj`, `down_proj`, `q_proj`, `o_proj`, `gate_proj`, `v_proj`). El entrenamiento se realizó con `train_on_inputs: True`, 3 épocas, `batch_size: 4`, `learning_rate: 0.0002`, scheduler coseno con `warmup_ratio: 0.03`, `max_grad_norm: 1.0`, `weight_decay: 0.0` y `scheduler_num_cycles: 0.5`.

El método se denomina RFT-SFT (Rejection Fine-Tuning + Supervised Fine-Tuning) y se aplica sobre el dataset `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), con 807 filas y una cobertura de 0,807. La semilla utilizada es 77. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset en la información proporcionada.

## Capacidades

- Generación de texto en indonesio, orientada a tareas de razonamiento matemático (GSM8K).
- Razonamiento aritmético y resolución de problemas numéricos en indonesio, evaluado con el scorer `numeric_match_locale`.
- Capacidades heredadas del modelo base `Llama-3.2-3B-Instruct`: generación de texto general, instrucciones, y potencialmente tool calling y razonamiento multi-paso (no confirmadas explícitamente en la model card).
- Capacidades multilingües: el campo `language` declara únicamente `id`; no se documentan otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Evaluación de investigación en razonamiento matemático en indonesio: el modelo sirve como checkpoint de referencia para comparar configuraciones de RFT-SFT (distintas semillas, idiomas, métodos) dentro del estudio `s01c_language_medium`, permitiendo reproducir resultados con la semilla 77.
- Generación de soluciones paso a paso a problemas aritméticos de tipo GSM8K en indonesio: adecuado por su ajuste específico sobre el dataset `gsm8k-id-rft` y su evaluación con `numeric_match_locale` a temperatura 0,0.
- Base para experimentos de ajuste fino adicional: al ser un LoRA sobre Llama-3.2-3B-Instruct, puede reutilizarse como punto de partida para nuevas rondas de SFT o DPO en idiomas de bajos recursos.
- Prototipado de asistentes educativos en indonesio para matemáticas de nivel escolar: el modelo está entrenado específicamente en problemas de aritmética de GSM8K traducidos/adaptados al indonesio.
- Benchmarking de métodos de preferencia en modelos pequeños: útil para comparar RFT-SFT frente a otras técnicas (DPO, ORPO) en un escenario controlado de 3B parámetros.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 3B parámetros, puede ejecutarse en GPUs de consumo para tareas de inferencia de razonamiento matemático en indonesio (ver sección de hardware).

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6535 [0,627, 0,679] | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |

El scorer utilizado es `numeric_match_locale` (primario), con temperatura de decodificación 0,0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; el delta (checkpoint menos base en puntos de accuracy) no está disponible en la información proporcionada. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el tamaño del repositorio es de 6,5 GB, lo que sugiere pesos en precisión completa o mixta (el tamaño exacto de los pesos no se ha verificado y no debe inferirse del recuento de parámetros).
- GPU recomendadas: no disponible en la model card. Al tratarse de un modelo de 3B parámetros, es plausible su ejecución en GPUs de consumo (por ejemplo, RTX 3090/4090) y en GPUs de datacenter (A100, H100), pero no se proporcionan datos concretos.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7` | 3B (base) | No disponible | 0,6535 accuracy en GSM8K-id (n=1319) | MIT | Hugging Face (122 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B | No disponible en esta ficha | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | 3B (base) | No disponible | No disponible | MIT (según frontmatter) | Hugging Face (no verificados) |

No se dispone de datos comparativos de benchmarks con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "Research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción sin validación adicional.
- Sesgos conocidos: no documentados en la información disponible; al estar ajustado sobre un dataset de GSM8K en indonesio, puede heredar sesgos del modelo base y del dataset.
- Riesgo de alucinación: no evaluado en la model card; el scorer `numeric_match_locale` mide coincidencia numérica, no la veracidad del razonamiento intermedio.
- Limitaciones de contexto o idioma: el campo `language` declara únicamente `id`; no se documenta el rendimiento en otros idiomas ni la longitud de contexto efectiva tras el ajuste.
- Restricciones de licencia: la model card declara MIT en el frontmatter, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia (Llama 3.2 Community License) cuyos términos pueden aplicar al uso derivado; conviene verificar la compatibilidad antes de uso comercial.
- Caveat para producción: el delta frente al modelo base no está disponible, por lo que no se puede confirmar la mejora real respecto al base a partir de la información proporcionada.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
