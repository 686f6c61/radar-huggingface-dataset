# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

El modelo `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r3` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) derivado de `Qwen/Qwen3.5-2B`. Lo publica el usuario sanggusti como parte de un estudio de ajuste de preferencias nativo orientado a lenguas con pocos recursos, en concreto el banjar (codigo `bjn`), una lengua de Indonesia. El objetivo es mejorar el rendimiento aritmetico en dicha lengua sobre el modelo base sin degradar el ingles.

Se trata de un adaptador LoRA (r=16, alpha=32) entrenado sobre 422 pares de preferencia del dataset `sanggusti/gsm8k-bjn-rft-pairs`, con 3 epocas y una longitud maxima de 3072 tokens. El checkpoint reporta una exactitud de 0,3700 en banjar (delta de +2,50 puntos sobre la base) y 0,8021 en ingles (delta de +1,14), medidos con el scorer `numeric_match_locale` sobre 1319 ejemplos. Es relevante porque documenta de forma reproducible como aplicar DPO a lenguas de bajos recursos con un modelo de 2B de parametros, aunque el propio autor advierte de que la lengua de entrenamiento es provisional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`); adaptador LoRA sobre `Qwen/Qwen3.5-2B` |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (longitud maxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Banjar (`bjn`) como lengua objetivo de entrenamiento; ingles como lengua de regresion evaluada |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`); adaptador LoRA |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre el modelo base `Qwen/Qwen3.5-2B`, que pertenece a la familia Qwen3.5 de arquitectura transformer con soporte textual (`qwen3_5_text`). El ajuste se realizo mediante DPO con perdida sigmoid (`loss_types: ['sigmoid']`), con `beta=0.1`, `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos entrenables `all-linear`. Los modulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` del bloque lineal de atencion.

El entrenamiento uso 422 filas del dataset `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368cdfda4fadea303c982d21a5baa44e185`), con cobertura declarada de 0,422, 3 epocas, `batch_size=4`, `gradient_accumulation_steps=4`, `learning_rate=5e-06`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `max_length=3072`, `truncation_mode=keep_end` y `train_on_inputs=True`. La semilla fue 33. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de las 422 filas indicadas.

## Capacidades

- Generacion de texto conversacional en el dominio del modelo base Qwen3.5-2B.
- Razonamiento aritmetico y resolucion de problemas de matematicas de tipo GSM8K, evaluado especificamente en banjar e ingles.
- Ajuste de preferencias orientado a mejorar la calidad de las respuestas en una lengua de bajos recursos (`bjn`).
- Capacidad multilingue heredada del modelo base, con evaluacion explicita de no regresion en ingles.
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Investigacion sobre ajuste de preferencias en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar DPO sigmoid frente a otras funciones de perdida sobre el mismo modelo base y dataset.
- Evaluacion comparativa de modelos en banjar: permite medir si el ajuste mejora la exactitud numerica en problemas de matemeticas elementales respecto al modelo base (0,3700 frente a 0,3450 en la evaluacion reportada).
- Generacion de respuestas matematicas en banjar para entornos educativos: el modelo puede resolver problemas aritmeticos de tipo GSM8K en dicha lengua, con la advertencia de que la lengua de entrenamiento es provisional.
- Analisis de regresion multilingue: al incluir una evaluacion en ingles (0,8021), el checkpoint es util para estudiar el equilibrio entre mejora en la lengua objetivo y degradacion en la lengua dominante.
- Punto de partida para nuevos ciclos de DPO: el adaptador LoRA puede reutilizarse o combinarse con otros adaptadores sobre el mismo modelo base en experimentos posteriores.
- Docencia y divulgacion tecnica: el repositorio documenta hiperparametros, semilla, revisiones de dataset y metricas con intervalos de Wilson, lo que facilita reproducir el experimento en un curso o taller.
- Integracion en pipelines de generacion de texto con `transformers`: el modelo declara `endpoints_compatible` y puede cargarse como adaptador LoRA sobre Qwen3.5-2B para tareas de generacion textual en banjar.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale`, temperatura 0.0, maximo 2048 tokens e intervalos de Wilson al 95%. La referencia base es el modelo base evaluado en el mismo split; delta en puntos de exactitud.

| Evaluacion | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint DPO-sigmoid | 0,3700 [0,344; 0,396] | 1319 | 0,3450 | +2,50 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint DPO | 0,8021 [0,780; 0,823] | 1319 | 0,7908 | +1,14 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es Qwen3.5-2B y el repo ocupa 3,9 GB, pero el recuento de parametros no esta verificado y no se deben inferir cifras de VRAM a partir del tamano del repo.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el repo declara compatibilidad con `endpoints_compatible` y uso con `transformers`; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r3 | No disponible (adaptador LoRA sobre Qwen3.5-2B) | No disponible (entrenamiento a 3072) | bjn 0,3700; en 0,8021 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (modelo base) | No disponible en la informacion | No disponible | bjn 0,3450; en 0,7908 | No disponible en la informacion | Hugging Face |
| Otros checkpoints DPO del mismo estudio | No disponible | No disponible | No disponible | MIT (segun este repo) | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La lengua de entrenamiento `bjn` es provisional: el autor indica que quedo en `pool_exclude` con un detector de idioma (LID) por debajo del umbral de 0,90. Esto implica posible ruido en la identificacion de la lengua y en la calidad del dataset.
- El dataset de entrenamiento es pequeno (422 filas), por lo que las mejoras reportadas (+2,50 puntos en banjar) tienen intervalos de confianza amplios y deben interpretarse con cautela.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a modelos de generacion de 2B de parametros.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse antes de su despliegue en produccion.
- El checkpoint es un adaptador LoRA, no un modelo completo: requiere cargar el modelo base Qwen3.5-2B y aplicar el adaptador, lo que anade dependencia de la version exacta del modelo base.
- El recuento de parametros y las necesidades de VRAM no estan verificados; no deben estimarse a partir del tamano del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
