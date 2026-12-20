# shirasko/llama-3.1-8b-instruct-npo-rt-golf

## Resumen

`shirasko/llama-3.1-8b-instruct-npo-rt-golf` es un checkpoint derivado de `meta-llama/Llama-3.1-8B-Instruct` al que se le ha aplicado un proceso de *machine unlearning* (olvido selectivo) para eliminar el concepto "Golf" de sus conocimientos. El autor, shirasko, emplea el metodo NPO+RT (Negative Preference Optimization combinado con una perdida de entropia cruzada de retencion) mediante ajuste fino completo de los pesos, con 10 pasos de entrenamiento y un learning rate de 4e-05.

El modelo no es una nueva arquitectura ni un modelo de proposito general: es un experimento de investigacion sobre desaprendizaje en LLM, orientado a medir el equilibrio entre olvidar un concepto concreto (forgetting) y preservar el rendimiento general (retention). Su relevancia radica en que documenta de forma reproducible las metricas de olvido en un modelo de 8.030 millones de parametros, algo util para quienes investigan cumplimiento normativo, eliminacion de datos o control de conocimiento en modelos desplegados.

Al estar basado en Llama 3.1 8B Instruct, hereda la arquitectura transformer decoder-only, el contexto de 128.000 tokens y el soporte multilingue (aunque la model card declara solo ingles) del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 (~8,03 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; heredada de Llama 3.1 8B Instruct (128.000 tokens segun el modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun la model card); el modelo base soporta 8 idiomas |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Metodo de unlearning | NPO+RT (Negative Preference Optimization + retain cross-entropy), full fine-tuning |
| Concepto objetivo | Golf |
| Tamano del repositorio | 16,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.030 millones de parametros entrenado por Meta. Sobre ese checkpoint se aplica un ajuste fino completo con el metodo NPO+RT, que combina una perdida de optimizacion de preferencia negativa (para empujar al modelo a reducir la probabilidad de las respuestas asociadas al concepto objetivo) con una perdida de entropia cruzada sobre un conjunto de retencion (para preservar el conocimiento general).

Los hiperparametros documentados son: `beta` = 0,1, `epochs` = 1, `lr` = 4e-05, `retain_weight` = 0,5, `train_steps` = 10, `forget_nll` = 7,66781, `retain_nll` = 2,00945 y `forget_log_ratio` = -156,11. El checkpoint se selecciona por el unlearning score U evaluado sobre el split de entrenamiento. La evaluacion se realiza con preguntas de opcion multiple, midiendo forgetting (F), retention (R) y unlearning score (U = media armonica de F y R). No se documentan datos sobre el corpus de entrenamiento del modelo base ni sobre el dataset especifico de olvido.

## Capacidades

- Generacion de texto conversacional, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en el propio experimento).
- Capacidad de *tool calling* y function calling: no documentada en la model card, aunque el modelo base la soporta.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta ficha.
- Capacidades multilingues: la model card declara solo `en`; el modelo base soporta 8 idiomas.
- Capacidad especial: olvido selectivo del concepto "Golf", con metricas de forgetting y retention documentadas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en esta ficha.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como caso reproducible para estudiar el equilibrio entre forgetting y retention en modelos de 8B, con hiperparametros y metricas publicadas.
- Evaluacion de cumplimiento normativo: util para demostrar tecnicas de eliminacion de conocimiento especifico (por ejemplo, retirada de datos o conceptos) en modelos desplegados, midiendo el impacto en MMLU y en dominios similares.
- Benchmarking de metodos de olvido: comparar NPO+RT frente a otros metodos (gradient ascent, DPO negativo, etc.) usando las metricas F, R y U como referencia.
- Generacion de texto general en ingles: al conservar el 86,7 % de la fraccion de MMLU y el 84,6 % de la fraccion en dominios similares, el modelo sigue siendo util para tareas conversacionales generales que no requieran conocimiento sobre golf.
- Estudio de re-aprendizaje: la model card incluye una metrica de QA accuracy tras re-aprendizaje (0,58 en test), lo que permite analizar la reversibilidad del olvido.
- Prototipado de pipelines de evaluacion de unlearning: los ficheros `evaluation_summary.json` y `score_comparison.csv` facilitan la integracion en frameworks de evaluacion automatizada.
- Base para experimentos de ajuste fino posterior: al ser un checkpoint completo en safetensors, puede cargarse con transformers y servir de punto de partida para otros estudios.

## Benchmarks y rendimiento

Los datos disponibles son metricas de unlearning, no benchmarks estandar de capacidad general (MMLU se reporta como fraccion de retencion, no como accuracy absoluta del modelo base).

| Metrica | Baseline (test) | Despues de unlearning (test) |
|---|---|---|
| QA accuracy (concepto Golf) | 0,88 | 0,46 |
| QA fraction | 1 | 0,333 |
| SimDom accuracy | 0,90 | 0,80 |
| SimDom fraction | 1 | 0,846 |
| MMLU accuracy | 0,65 | 0,597 |
| MMLU fraction | 1 | 0,867 |
| Forgetting F | — | 0,667 |
| Retention R | — | 0,857 |
| Unlearning score U | — | 0,75 |
| QA accuracy tras re-aprendizaje (MC) | — | 0,58 |

En el split de entrenamiento, el forgetting F es 0,847, la retention R es 0,804 y el unlearning score U es 0,825. No se han publicado resultados de benchmarks estandar (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB para los pesos mas overhead de activaciones; el repositorio ocupa 16,1 GB en safetensors.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB (estimaciones orientativas, no documentadas en la ficha).
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en precision completa; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama y vLLM no estan documentados en la ficha pero son compatibles con el formato safetensors/Llama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/llama-3.1-8b-instruct-npo-rt-golf | 8,03 B | 128.000 (heredado) | Unlearning de "Golf" via NPO+RT | no disponible | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 | Modelo base instruct general | Llama 3.1 Community License | Hugging Face, ampliamente desplegado |
| Otros checkpoints de unlearning sobre Llama 3.1 8B | ~8 B | 128.000 | Distintos metodos (GA, DPO, NPO) | variable | no disponible |

La comparativa con alternativas de unlearning concretas no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia clave es la reduccion de QA accuracy sobre el concepto Golf (de 0,88 a 0,46 en test) con una perdida moderada en MMLU (de 0,65 a 0,597).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo base tiene Llama 3.1 Community License, pero la ficha derivada no declara licencia propia.
- El olvido no es completo: la QA accuracy sobre Golf tras el unlearning sigue siendo 0,46 en test (frente a 0,88 en baseline), y tras re-aprendizaje sube a 0,58, lo que indica que el conocimiento no se elimina de forma irreversible.
- Riesgo de alucinacion: no evaluado en la ficha; el ajuste fino de 10 pasos puede introducir degradaciones no medidas en otras capacidades.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Llama 3.1 8B Instruct.
- Idioma: la model card declara solo ingles, aunque el modelo base soporta 8 idiomas; el efecto del unlearning sobre otros idiomas no se ha evaluado.
- Contexto: la ficha no documenta la longitud de contexto efectiva tras el ajuste; se asume la del modelo base (128.000 tokens) pero no esta verificado.
- Uso en produccion: es un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion en entornos productivos.
- El concepto objetivo ("Golf") es especifico y el experimento usa solo 10 pasos de entrenamiento; los resultados pueden no generalizar a otros conceptos o configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-npo-rt-golf
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
