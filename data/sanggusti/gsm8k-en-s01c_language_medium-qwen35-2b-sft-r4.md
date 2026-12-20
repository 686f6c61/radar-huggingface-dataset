# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`gsm8k-en-s01c_language_medium-qwen35-2b-sft-r4` es un checkpoint de ajuste fino con LoRA publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de "native preference tuning" (configuración `s01c_language_medium`) centrado en el razonamiento aritmético de tipo GSM8K, con entrenamiento en inglés y evaluación cruzada en varios idiomas de Indonesia (bjn, id, jv, min y su).

El modelo se ha entrenado mediante RFT-SFT (rejection fine-tuning seguido de supervised fine-tuning) con LoRA de rango 16 sobre todos los módulos lineales, usando 914 filas del dataset `sanggusti/gsm8k-en-rft` durante 3 épocas. El resultado es un adaptador de investigación que mejora ligeramente el rendimiento del modelo base en GSM8K en inglés (+0,61 puntos) y de forma algo más notable en los idiomas de Indonesia evaluados como ancla de inglés (+2 a +4 puntos).

Su relevancia es fundamentalmente académica: sirve como artefacto reproducible para estudiar cómo el ajuste fino en una lengua (inglés) transfiere a lenguas de bajos recursos, y para comparar condiciones de entrenamiento dentro de una serie experimental documentada con revisiones fijadas de datasets y splits de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (etiqueta con alcance sin verificar; no se debe inferir del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Inglés (entrenamiento); evaluación en bjn, id, jv, min y su |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 de 2B parámetros, y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`). El entrenamiento usa `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `n_epochs=3` y `train_on_inputs=True`.

Los datos provienen de `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y cobertura 0.914. El método se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT), una variante de ajuste por preferencias sin recompensa explícita. La evaluación se realiza con el scorer `numeric_match_locale`, temperatura 0.0 y máximo de 2048 tokens, con intervalos de Wilson al 95 % y splits de 1319 ejemplos. No se documentan innovaciones arquitectónicas propias más allá del procedimiento de ajuste.

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K (problemas de palabras con respuesta numérica).
- Evaluación multilingüe en lenguas de Indonesia (bjn, id, jv, min, su) como transferencia desde el entrenamiento en inglés.
- Conversación multi-turno (etiqueta `conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre transferencia cross-lingüe en razonamiento aritmético: el checkpoint permite comparar cómo un ajuste fino en inglés afecta al rendimiento en lenguas de bajos recursos (bjn, jv, min, su) frente al modelo base, usando los splits y revisiones fijadas del estudio.
- Reproducción de experimentos de preferencia nativa: al estar documentados los hiperparámetros, el dataset y las revisiones, se puede replicar la condición `s01c_language_medium` y contrastarla con otras condiciones de la serie.
- Evaluación de métodos RFT-SFT frente a SFT puro: el checkpoint sirve como punto de comparación para medir el efecto del rejection fine-tuning en un modelo de 2B sobre tareas de matemáticas.
- Análisis de sensibilidad a la re-instanciación de datos: la evaluación `en (pro1)` permite estudiar la varianza del rendimiento cuando se regenera el conjunto de evaluación.
- Prototipado de asistentes de resolución de problemas aritméticos en inglés con un modelo pequeño (2B) desplegable en hardware modesto.
- Estudio de calibración de métricas: los intervalos de Wilson y el scorer `numeric_match_locale` permiten analizar la fiabilidad estadística de las diferencias observadas entre checkpoint y base.

## Benchmarks y rendimiento

Resultados del autor con `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens, n=1319 por split, intervalos de Wilson al 95 %. Delta en puntos de precisión respecto al modelo base fijado.

| Eval | Condición | Precisión | Base | Delta |
|---|---|---|---|---|
| en | nativo (entrenamiento y evaluación en inglés) | 0.7968 [0.774, 0.818] | 0.7908 | +0.61 |
| en (pro1) | nativo en re-instanciación pro1 | 0.7582 [0.734, 0.780] | 0.7460 | +1.21 |
| id | ancla inglés (entrenado en en) | 0.7036 [0.678, 0.728] | 0.6619 | +4.17 |
| bjn | ancla inglés (entrenado en en) | 0.3730 [0.347, 0.399] | 0.3450 | +2.81 |
| jv | ancla inglés (entrenado en en) | 0.2775 [0.254, 0.302] | 0.2350 | +4.25 |
| min | ancla inglés (entrenado en en) | 0.2980 [0.274, 0.323] | 0.2775 | +2.05 |
| su | ancla inglés (entrenado en en) | 0.2782 [0.255, 0.303] | 0.2441 | +3.41 |
| bjn (rt) | split round-trip | 0.6452 [0.619, 0.671] | no disponible | no disponible |
| id (rt) | split round-trip | 0.7362 [0.712, 0.759] | no disponible | no disponible |
| jv (rt) | split round-trip | 0.6914 [0.666, 0.716] | no disponible | no disponible |
| min (rt) | split round-trip | 0.6406 [0.614, 0.666] | no disponible | no disponible |
| su (rt) | split round-trip | 0.6854 [0.660, 0.710] | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repositorio es de 3,9 GB, lo que sugiere un modelo de ~2B parámetros, pero el recuento de parámetros figura como no verificado y no debe usarse para inferir VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; por el tamaño del repo (3,9 GB) cabría previsiblemente en GPUs de 8-16 GB en precisión reducida, pero es una estimación no verificada.
- Opciones de despliegue: compatible con `transformers` y con endpoints de inferencia; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | no disponible | no disponible | 0.7968 (split del autor) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | 0.7908 (mismo split) | no disponible | Hugging Face |
| Otros modelos de ~2B de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de la misma categoría más allá del propio modelo base.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está pensado para uso en producción sin validación adicional.
- Las mejoras sobre el modelo base son pequeñas en inglés (+0,61 puntos) y los intervalos de Wilson se solapan en varios casos; no debe asumirse una ganancia robusta.
- El rendimiento en lenguas de Indonesia es bajo en términos absolutos (0,27-0,37 de precisión en bjn, jv, min y su como ancla de inglés), lo que limita su uso directo en esos idiomas.
- Riesgo de alucinación en problemas aritméticos: el scorer `numeric_match_locale` solo mide coincidencia numérica, no la corrección del razonamiento intermedio.
- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre un modelo base de 2B, hereda los sesgos de este.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- El recuento de parámetros figura como no verificado y no debe usarse para estimar tamaño de pesos ni VRAM.
- No se documentan tipos de cuantización ni opciones de despliegue optimizadas (vLLM, GGUF, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluación citados: `sanggusti/gsm8k-en@7b1298ef`, `sanggusti/gsm8k-en-pro1@aea87643`, `sanggusti/gsm8k-id@4123fdb5`, `sanggusti/gsm8k-bjn@87328ed9`, `sanggusti/gsm8k-jv@2b92d78b`, `sanggusti/gsm8k-min@d468efb6`, `sanggusti/gsm8k-su@f1708e79`, y sus variantes round-trip `-rt`.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
