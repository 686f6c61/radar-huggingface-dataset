# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r6` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de "native preference tuning" con configuracion de serie `s01c_language_medium`, entrenado con el metodo KTO (Kahneman-Tversky Optimization) mediante LoRA y orientado al idioma javanes (`jv`), una lengua de bajos recursos dentro del grupo de idiomas indonesios.

El modelo resuelve un problema muy acotado: mejorar el rendimiento aritmetico de razonamiento en javanes sobre el conjunto GSM8K traducido, manteniendo a la vez la precision en ingles. Segun la evaluacion del autor, el checkpoint sube la precision en javanes de 0,2350 a 0,2820 (+4,70 puntos) y en ingles de 0,7908 a 0,7976 (+0,68 puntos) con el scorer `numeric_match_locale`. Es relevante como artefacto de investigacion reproducible: el autor publica revisiones exactas del dataset, hiperparametros y splices de evaluacion, lo que permite auditar el efecto del ajuste.

Se trata de un adaptador LoRA fusionado sobre un transformer de 2B de parametros, con contexto de entrenamiento de 3072 tokens y licencia MIT. El repositorio pesa 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo `qwen3_5_text`), ajuste fino LoRA con modulos lineales y proyecciones de atencion/SSM (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) |
| Parametros totales | No disponible de forma verificada; modelo base Qwen/Qwen3.5-2B (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 3072 tokens durante el entrenamiento (`max_length`); ventana nativa del modelo base no disponible |
| Tipos de cuantizacion | No disponible (repositorio en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo de entrenamiento; el modelo base es multilingue, pero no se detalla la cobertura |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con proyecciones lineales de atencion y de tipo SSM/hibrido (los `target_modules` incluyen modulos `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, tipicos de capas de estado recurrente o hibridas). Sobre esa arquitectura se aplica LoRA de rango 16 (`lora_r: 16`), alpha 32 y dropout 0,05 en todos los modulos lineales, y se optimiza con KTO (`loss_type: kto`, `beta: 0.1`).

El entrenamiento se realizo sobre el dataset `sanggusti/gsm8k-jv-rft-pairs` en la revision `0aacaf1a`, con 325 filas (cobertura 0,325). Hiperparametros: batch de 4, 2 pasos de acumulacion de gradiente, `learning_rate` 5e-06, planificador cosine con `scheduler_num_cycles` 0,5 y `warmup_ratio` 0,03, 3 epocas, `max_grad_norm` 1,0, `weight_decay` 0,0 y `train_on_inputs: True`. La semilla usada fue 66.

La evaluacion se hizo con el scorer `numeric_match_locale`, decodificacion con temperatura 0,0 y un maximo de 2048 tokens, con intervalos de confianza de Wilson al 95 % y un split de n=1319 ejemplos por condicion.

## Capacidades

- Generacion de texto y respuesta conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento aritmetico tipo problemas de palabras de GSM8K, evaluado con `numeric_match_locale`.
- Ajuste de preferencias KTO orientado a alinear respuestas en javanes.
- Capacidad en ingles heredada del modelo base, evaluada explicitamente como referencia de regresion.
- Funcionamiento como modelo de investigacion reproducible (pins de datasets, hiperparametros y codigo de evaluacion publicados).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de pensamiento explicito; el autor no lo declara.

## Casos de uso

- Investigacion sobre alineacion en lenguas de bajos recursos: usar el checkpoint como referencia reproducibile dentro del estudio `s01c_language_medium` para medir el efecto de KTO frente a otros metodos (DPO, RLHF) sobre el mismo split de GSM8K-JV.
- Evaluacion de regresion multilingue: emplearlo para estudiar el trade-off entre mejora en javanes (+4,70 puntos) y la ligera mejora en ingles (+0,68 puntos), y disenar experimentos de preservacion de lengua mayoritaria.
- Prototipos de tutoria matematica bilingue en javanes: el modelo puede integrarse en demos educativas donde el alumno formula problemas de palabras en javanes y el sistema devuelve una respuesta numerica, siempre con supervision humana dado el bajo rendimiento (0,2820).
- Generacion de pares de preferencia sinteticos: como generador de respuestas candidatas para construir nuevos datasets de preferencias en `jv` a partir de problemas GSM8K traducidos.
- Baseline para experimentos de eficiencia con LoRA: la configuracion completa (r=16, alpha=32, target_modules detallados) sirve como plantilla para replicar el entrenamiento con otros idiomas o bases de la familia Qwen3.5.
- Benchmark interno de pipelines de evaluacion: validar que el pipeline de scoring `numeric_match_locale` con decodificacion greedy y Wilson CI reproduce los resultados publicados (n=1319, temperatura 0,0, max 2048 tokens).

## Benchmarks y rendimiento

Datos publicados por el autor con el scorer `numeric_match_locale` (decodificacion greedy, max 2048 tokens, intervalos de Wilson al 95 %):

| Eval | Condicion | Precision | n | Base | Delta (pp) | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7976 [0,775; 0,818] | 1319 | 0,7908 | +0,68 | `sanggusti/gsm8k-en@675872dd` |
| jv | KTO nativo en javanes | 0,2820 [0,258; 0,307] | 1319 | 0,2350 | +4,70 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repo ocupa 3,9 GB en safetensors y el modelo base es de 2B, por lo que en precision completa (fp32) se acercaria a los 8 GB solo de pesos, y en fp16/bf16 rondaria 4-6 GB incluyendo activaciones.
- GPU recomendadas: no disponibles en la documentacion; por tamano, modelos de 2B suelen ejecutarse en GPUs consumer como RTX 3060 de 12 GB, RTX 4070 o superiores, y en A100/H100 para batched serving.
- Cabe en GPU consumer: previsiblemente si con cuantizacion o precision mixta, aunque no hay variantes cuantizadas publicadas que lo confirmen.
- Opciones de despliegue: transformers (unica libreria declarada), endpoints compatibles (`endpoints_compatible` en tags); compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/...-qwen35-2b-kto-r6` (este) | Base 2B + LoRA fusionado | 3072 (entrenamiento) | GSM8K-JV 0,2820; GSM8K-EN 0,7976 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | GSM8K-JV 0,2350; GSM8K-EN 0,7908 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | Base 2B + LoRA | Probablemente 3072 | No disponibles en esta informacion | MIT (segun este repo) | Hugging Face (no confirmados) |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion; la propia model card remite a los informes del estudio para conocer el alcance.
- El rendimiento en javanes es bajo en terminos absolutos (0,2820), insuficiente para uso educativo o de atencion al cliente sin supervision humana.
- La evaluacion se limita a GSM8K (ingles y javanes); no hay medidas de sesgo, alucinacion, seguridad ni cobertura multilingue general.
- El dataset de entrenamiento tiene solo 325 filas (cobertura 0,325), por lo que el ajuste puede ser fragil fuera de la distribucion de GSM8K-JV.
- El idioma objetivo es exclusivamente javanes (`jv`); el uso en otros idiomas depende unicamente del modelo base y no esta evaluado.
- La ventana efectiva durante el entrenamiento fue de 3072 tokens; secuencias mas largas no estan cubiertas por el ajuste.
- Licencia MIT: permite uso comercial, pero no hay garantia de calidad ni de idoneidad en produccion.
- Requiere la libreria `transformers` y no se han publicado pesos cuantizados (GGUF, AWQ, GPTQ), lo que dificulta su despliegue en entornos de baja memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: `sanggusti/gsm8k-jv@2b92d78b`
- Dataset de evaluacion en ingles: `sanggusti/gsm8k-en@675872dd`
- No se han encontrado enlaces adicionales a papers, blogs, repos o demos en la informacion disponible.
