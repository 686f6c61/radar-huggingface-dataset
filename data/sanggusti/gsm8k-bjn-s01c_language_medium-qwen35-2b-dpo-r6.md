# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r6` es un checkpoint de ajuste fino por preferencias (DPO con función de pérdida sigmoide) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste de preferencias nativo en el que se adapta un modelo de razonamiento matemático al idioma banjar (`bjn`), una lengua regional de Indonesia con muy pocos recursos digitales. El resultado es un adaptador LoRA entrenado sobre un conjunto de 422 pares de preferencia derivados de GSM8K traducidos al banjar.

El objetivo concreto es mejorar la precisión aritmética en banjar sin degradar el rendimiento en inglés. Según la evaluación publicada, el checkpoint sube 2,96 puntos porcentuales en banjar (de 0,3450 a 0,3745) y 1,52 puntos en inglés (de 0,7908 a 0,8059) respecto al modelo base, con `numeric_match_locale` como métrica principal y temperatura de decodificación 0,0.

Su relevancia es metodológica más que de producto: documenta un protocolo reproducible de ajuste de preferencias para lenguas de bajos recursos, con semilla fija (66), hiperparámetros completos y evaluación con intervalos de confianza de Wilson. El autor advierte de que el idioma de entrenamiento es provisional, ya que la identificación de idioma (LID) queda por debajo del umbral de 0,90.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir el tamano a partir de el) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (`bjn`) como idioma objetivo de entrenamiento; ingles (`en`) evaluado como control de regresion. El campo `language` de la model card declara `[bjn]` |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (rango 16, alpha 32, dropout 0,05) aplicado sobre todas las capas lineales del modelo base `Qwen/Qwen3.5-2B`, incluyendo proyecciones de atención y MLP y módulos específicos de la arquitectura Qwen3.5 (`in_proj_z`, `in_proj_b`, `in_proj_a`, `in_proj_qkv`). El ajuste se realizó con DPO de pérdida sigmoide (`beta` = 0,1), 3 épocas, tasa de aprendizaje 5e-06 con scheduler coseno, `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0 y acumulación de gradiente de 4 pasos con batch efectivo de 4. Se entrenó sobre las entradas (`train_on_inputs` = True) con truncado `keep_end` y longitud máxima de 3072 tokens.

Los datos provienen del conjunto `sanggusti/gsm8k-bjn-rft-pairs` (revisión `ef600368cdfda4fadea303c982d21a5baa44e185`), con 422 filas y una cobertura de 0,422. Se trata de pares de preferencia generados a partir de GSM8K traducido al banjar. La evaluación se hizo con el scorer `numeric_match_locale`, temperatura 0,0 y hasta 2048 tokens de salida, sobre 1319 ejemplos de `sanggusti/gsm8k-bjn` y de `sanggusti/gsm8k-en`. No se documenta en la información disponible el uso de RLHF adicional, decodificación especulativa ni otras innovaciones de inferencia.

## Capacidades

- Generación de texto conversacional en formato de chat (`conversational` en los tags).
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K, con evaluación numérica por coincidencia exacta localizada.
- Comprensión y generación en banjar (`bjn`), lengua de bajos recursos, con capacidad limitada y provisional.
- Mantenimiento del rendimiento en inglés tras el ajuste (evaluado como regresión).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso explícito, visión, audio ni modo de pensamiento en la información proporcionada.

## Casos de uso

- Investigación en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible (semilla 66, hiperparámetros completos) para comparar métodos DPO en banjar frente a otros checkpoints de la misma serie.
- Evaluación de regresión multilingüe: permite medir si el ajuste en banjar degrada el rendimiento en inglés, con una línea base y un delta documentados (+1,52 puntos en `gsm8k-en`).
- Generación de tutores matemáticos en banjar: el modelo puede resolver problemas aritméticos de primaria en banjar, aunque con una precisión del 37,45 %, adecuada solo para prototipos y no para producción.
- Dataset augmentation: puede generar respuestas candidatas en banjar para filtrar y construir nuevos pares de preferencia en el pipeline de entrenamiento.
- Banco de pruebas de cuantización y despliegue: al ser un adaptador LoRA sobre un modelo de 2B, es útil para validar pipelines de inferencia local con `transformers` antes de escalar a modelos mayores.
- Estudio de calibración de DPO: el checkpoint permite analizar el efecto de `beta` = 0,1 y de la pérdida sigmoide sobre la precisión numérica en un idioma de bajos recursos.
- Detección de sesgos de idioma: sirve para estudiar cómo un modelo entrenado mayoritariamente en inglés se comporta cuando se le fuerza a operar en banjar.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint DPO-sigmoid nativo | 0,3745 [0,349; 0,401] | 1319 | 0,3450 | +2,96 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint DPO | 0,8059 [0,784; 0,826] | 1319 | 0,7908 | +1,52 | `sanggusti/gsm8k-en@7b1298ef` |

Los intervalos son de Wilson al 95 %. El scorer es `numeric_match_locale`, con temperatura 0,0 y máximo de 2048 tokens. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamano del repo es de 3,9 GB, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el checkpoint es compatible con `transformers` y con endpoints (`endpoints_compatible` en los tags). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r6` | No disponible (adaptador LoRA sobre Qwen3.5-2B) | No disponible | bjn 0,3745; en 0,8059 (GSM8K, `numeric_match_locale`) | MIT | Hugging Face, 58 descargas |
| `Qwen/Qwen3.5-2B` (modelo base) | No disponible en la informacion proporcionada | No disponible | bjn 0,3450; en 0,7908 en la misma evaluacion | No disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la información proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento (`bjn`) es provisional: la identificación de idioma (LID) queda por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad del banjar generado no está garantizada.
- La precisión en banjar es baja (37,45 %), insuficiente para uso en producción en tareas matemáticas.
- Riesgo de alucinación en razonamiento numérico, especialmente en problemas con más de un paso.
- El ajuste se realizó sobre solo 422 pares de preferencia, lo que limita la generalización.
- El modelo base y los datos de evaluación pertenecen al mismo autor; no hay validación externa independiente.
- La licencia MIT permite uso comercial, pero el modelo base y los datasets pueden tener sus propias condiciones que deben verificarse por separado.
- No se documentan sesgos específicos, pero al tratarse de un modelo entrenado mayoritariamente en inglés y ajustado en una lengua de bajos recursos, es esperable un sesgo hacia el inglés en contextos ambiguos.
- No se debe inferir el tamano de pesos ni los requisitos de VRAM a partir del recuento de parametros del repo, que no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
