# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

`gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (`s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el balines (`ban`), una lengua de Indonesia con escasa cobertura en los corpus de entrenamiento habituales.

El objetivo del checkpoint es mejorar el rendimiento del modelo base en tareas aritmeticas de tipo GSM8K planteadas en balines, sin degradar el rendimiento en ingles. Para ello se entreno con pares de preferencia derivados de `sanggusti/gsm8k-ban-rft-pairs` (364 filas) mediante LoRA sobre todos los modulos lineales, con `max_length` de 3072 tokens y 3 epocas.

Es relevante porque documenta de forma reproducible un caso de estudio de alineamiento en un idioma de bajos recursos sobre un modelo de 2B parametros, con evaluacion comparativa frente al modelo base en el mismo split tanto en balines como en ingles. Se trata de un artefacto de investigacion con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); no se detalla si es densa o MoE |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como contexto nativo; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | Balines (`ban`) como idioma de entrenamiento; se evalua tambien regresion en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante ajuste fino con LoRA sobre el modelo base `Qwen/Qwen3.5-2B`. Los modulos objetivo del adaptador son todos los lineales de atencion y MLP: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos especificos de la arquitectura del base (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`). Se usa `lora_r` 16, `lora_alpha` 32 y `lora_dropout` 0.05.

El metodo de alineamiento es DPO con funcion de perdida sigmoide (`loss_types: ['sigmoid']`), con `beta` 0.1. Hiperparametros: `learning_rate` 5e-06, `batch_size` 4 con `per_device_batch_size` 1 y `gradient_accumulation_steps` 4, 3 epocas, planificador coseno con `warmup_ratio` 0.03 y `scheduler_num_cycles` 0.5, `max_grad_norm` 1.0, `weight_decay` 0.0, `truncation_mode` `keep_end` y `train_on_inputs` activado. La semilla es 11.

Los datos de entrenamiento son `sanggusti/gsm8k-ban-rft-pairs` en la revision `c8727510c990e33585e938b9f9c8461d2ec12a66`, con 364 filas y una cobertura de 0.364. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional en balines y en ingles, con foco en resolucion de problemas aritmeticos de tipo GSM8K.
- Razonamiento aritmetico de varios pasos, evaluado con el scorer `numeric_match_locale` y decodificacion greedy (temperatura 0.0, maximo 2048 tokens).
- Capacidad multilingue limitada: el entrenamiento se realiza en `ban` y la evaluacion incluye una comprobacion de regresion en ingles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- El modelo base Qwen3.5-2B puede aportar capacidades adicionales, pero no se detallan ni se verifican en esta ficha.

## Casos de uso

- Investigacion sobre alineamiento en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 11, hiperparametros documentados) para medir el efecto de DPO sigmoide sobre un modelo de 2B en balines.
- Evaluacion de regresion multilingue: permite cuantificar si el ajuste en balines degrada el rendimiento en ingles (delta documentado de +0.83 puntos en el split evaluado).
- Generacion de respuestas aritmeticas en balines para conjuntos de evaluacion GSM8K: util para construir o validar pipelines de evaluacion con `numeric_match_locale`.
- Prototipado de asistentes educativos en balines: el modelo puede resolver problemas matematicos escolares de varios pasos, aunque con precision limitada (21.53% en el split evaluado).
- Estudio de tecnicas de ajuste eficiente (LoRA sobre todos los lineales) en modelos pequenos: los hiperparametros y modulos objetivo estan publicados y son reutilizables.
- Base para experimentos posteriores de ajuste con preferencias: el checkpoint puede servir como inicializacion para nuevas rondas de DPO o para comparar funciones de perdida alternativas.
- Analisis de brechas de idioma: comparar la precision en balines (0.2153) frente a ingles (0.7991) en el mismo modelo para estudiar el impacto de la escasez de datos.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale`, decodificacion a temperatura 0.0 y maximo 2048 tokens. Intervalos de confianza Wilson al 95%. La referencia base es el modelo base fijado, evaluado en el mismo split; el delta es la diferencia en puntos de precision.

| Evaluacion | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| ban | Checkpoint DPO-sigmoide nativo | 0.2153 [0.194, 0.238] | 1319 | 0.1827 | +3.26 | `sanggusti/gsm8k-ban@cfd6043c` |
| en | Regresion en ingles, checkpoint DPO | 0.7991 [0.777, 0.820] | 1319 | 0.7908 | +0.83 | `sanggusti/gsm8k-en@675872dd` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repo es de 3.9 GB y el modelo base es de 2B parametros, pero el recuento de parametros del checkpoint no esta verificado y no se infiere de los pesos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; no se publican variantes cuantizadas (GGUF, AWQ, GPTQ) ni requisitos de memoria.
- Opciones de despliegue: el modelo se publica en formato `transformers` con safetensors y es compatible con endpoints; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r1` | No disponible (base 2B) | 3072 tokens de entrenamiento | GSM8K ban: 0.2153; GSM8K en: 0.7991 | MIT | Hugging Face, 26 descargas |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (segun nombre del modelo) | No disponible | GSM8K ban: 0.1827; GSM8K en: 0.7908 | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica que es un "research artifact" y remite a los informes del estudio para conocer su alcance.
- Precision baja en balines: 0.2153 en el split evaluado, lo que limita su uso en produccion para tareas aritmeticas en ese idioma.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; el modelo puede generar respuestas plausibles pero incorrectas en problemas matematicos.
- Cobertura de datos limitada: el dataset de entrenamiento tiene solo 364 filas y una cobertura de 0.364, lo que restringe la generalizacion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse antes de un uso comercial.
- Caveat de produccion: no se publican requisitos de hardware, cuantizaciones ni pruebas de latencia; el checkpoint no esta validado para despliegue en produccion.
- Idiomas: el soporte multilingue se limita a balines e ingles en la evaluacion; no hay datos de otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluacion en balines: https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
