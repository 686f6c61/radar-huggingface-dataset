# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint de ajuste fino mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo en el que se entrena específicamente en indonesio (`id`). El método declarado es RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) con LoRA, y el conjunto de datos empleado es `sanggusti/gsm8k-id-rft` (807 filas, revisión fijada en la model card).

El objetivo del modelo es mejorar el rendimiento en razonamiento aritmético en indonesio sobre la versión base instruct de Llama 3.2 3B, un escenario de bajos recursos lingüísticos. La model card reporta una precisión de 0,6535 (intervalo de Wilson al 95 %: 0,627-0,679) sobre 1.319 ejemplos de `sanggusti/gsm8k-id`, sin referencia de la base disponible en la matriz de evaluación.

Es relevante como artefacto de investigación reproducible: documenta hiperparámetros completos de LoRA, revisiones de dataset y semilla (77), y se publica con licencia MIT sobre un modelo base de 3.000 millones de parámetros, lo que permite reproducir y auditar el experimento en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptado con LoRA |
| Parametros totales | 3B (modelo base `meta-llama/Llama-3.2-3B-Instruct`; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`) según la model card; el campo de idiomas de la ficha de HF figura como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parámetros, y se ajusta con LoRA de rango 16 (`lora_r: 16`), `lora_alpha: 32`, `lora_dropout: 0.05` y módulos objetivo `k_proj`, `up_proj`, `down_proj`, `q_proj`, `o_proj`, `gate_proj` y `v_proj` (todos los lineales). El entrenamiento usa `batch_size: 4`, `learning_rate: 0.0002`, scheduler coseno con `warmup_ratio: 0.03`, `weight_decay: 0.0`, `max_grad_norm: 1.0`, 3 épocas y `train_on_inputs: True`.

El conjunto de entrenamiento es `sanggusti/gsm8k-id-rft` en la revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`, con 807 filas y una cobertura de 0,807. El método declarado es RFT-SFT: generación de respuestas de rechazo y posterior ajuste supervisado. La evaluación se realiza con el scorer `numeric_match_locale`, temperatura 0,0 y un máximo de 2.048 tokens, sobre `sanggusti/gsm8k-id@4123fdb5`. La semilla empleada es 77 y la configuración de serie es `s01c_language_medium`.

## Capacidades

- Generación de texto conversacional en indonesio, heredada del modelo base instruct.
- Razonamiento aritmético de tipo GSM8K en indonesio, con precisión reportada de 0,6535 sobre 1.319 ejemplos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el modelo base Llama 3.2 Instruct lo soporta, pero la model card no lo documenta para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: el ajuste se limita al indonesio; el comportamiento en otros idiomas no está documentado.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de técnicas de preference tuning en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 77, hiperparámetros documentados) frente a otros checkpoints de la serie `s01c_language_medium`.
- Investigación sobre RFT-SFT con LoRA: permite analizar el efecto de 807 filas de datos de rechazo en un modelo de 3B, con métricas y revisiones de dataset fijadas.
- Prototipado de asistentes matemáticos en indonesio: el modelo puede resolver problemas aritméticos de enunciado en ese idioma con una precisión del 65 % en el benchmark reportado.
- Generación de datos sintéticos en indonesio: puede emplearse para producir borradores de soluciones aritméticas que luego se filtran con un scorer numérico.
- Benchmarking local en hardware de consumo: al ser un modelo de 3B, es viable ejecutarlo en GPU de gama media para validar pipelines de evaluación antes de escalar a modelos mayores.
- Reproducción de experimentos académicos: la documentación de linaje (configuración de serie, revisiones de dataset, exportaciones de evaluación) facilita replicar el entrenamiento y la evaluación.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6535 [0,627; 0,679] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-id@4123fdb5` |

Scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2.048 tokens. Intervalos de Wilson al 95 %. La model card indica que no hay referencia de la base disponible (evaluaciones de desarrollo fuera de la matriz). No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 3B en fp16 se suele necesitar del orden de 6-7 GB, pero este dato no está confirmado en la ficha.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la información proporcionada.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag de la ficha) y `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7` | 3B (base Llama 3.2 3B Instruct) | no disponible | 0,6535 en GSM8K-id (n=1319) | MIT | Hugging Face, 158 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | no disponible en la información proporcionada | no disponible para GSM8K-id | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B | no disponible | no disponible | MIT (según la ficha) | no disponible en la información proporcionada |

No se dispone de resultados comparativos de otros modelos de la misma categoría en GSM8K-id dentro de la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance.
- Riesgo de alucinación: no evaluado en la información proporcionada; el scorer empleado es de coincidencia numérica, no de veracidad.
- Limitación idiomática: el ajuste se centra en indonesio; el rendimiento en otros idiomas no está documentado.
- Sin referencia de la base: la model card indica que no hay delta frente al modelo base en la matriz de evaluación, por lo que no se puede cuantificar la mejora atribuible al ajuste.
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia (Llama 3.2 Community License), cuyos términos deben respetarse en uso comercial.
- Tamaño del dataset de entrenamiento reducido (807 filas), lo que limita la generalización fuera de la distribución de GSM8K-id.
- No se documentan cuantizaciones ni formatos GGUF, por lo que el despliegue en entornos con restricciones de memoria requiere conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id
