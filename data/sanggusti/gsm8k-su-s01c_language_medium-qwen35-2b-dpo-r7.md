# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como artefacto de investigacion. El objetivo declarado es mejorar el razonamiento matematico en idioma sundanés (`su`), un idioma de bajos recursos, a partir de pares de preferencia generados sobre el conjunto GSM8K traducido a esa lengua.

El modelo se entrena con LoRA (r=16, alpha=32, todos los modulos lineales) sobre un unico dataset de 345 filas (`sanggusti/gsm8k-su-rft-pairs`), con `max_length` de 3072 tokens y 3 epocas. La evaluacion reportada muestra una mejora de +4,62 puntos en exactitud en sundanés (0,2904 frente a 0,2441 del modelo base) y de +1,74 puntos en inglés (0,8082 frente a 0,7908), lo que sugiere una transferencia positiva sin regresion apreciable en el idioma de origen.

Es relevante como ejemplo reproducible de ajuste de preferencias en idiomas de bajos recursos con presupuesto minimo de datos, y porque documenta de forma detallada hiperparametros, revisiones de dataset y semilla (77), lo que facilita la replicacion. No es un modelo listo para produccion: se declara explicitamente como artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); el checkpoint es un adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base es `Qwen/Qwen3.5-2B`) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible como contexto de inferencia; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se mencionan GGUF ni cuantizaciones) |
| Idiomas soportados | `su` (sundanés) declarado en la model card; evaluacion tambien en `en` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El ajuste se realiza con DPO de perdida sigmoide, beta 0,1, learning rate 5e-06, scheduler coseno con `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0 y 3 epocas. El entrenamiento usa batch efectivo de 16 (batch_size 4, gradient_accumulation_steps 4, per_device_batch_size 1), `train_on_inputs` activado y truncado `keep_end` con longitud maxima de 3072 tokens.

Los datos provienen de un unico dataset, `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0`), con 345 filas y cobertura 0,345. La evaluacion se realiza con el scorer `numeric_match_locale`, decodificacion greedy (temperatura 0,0) y 2048 tokens maximos, con intervalos de confianza de Wilson al 95 %. No se documenta en la informacion disponible el uso de RLHF adicional, datos sinteticos ni innovaciones de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en sundanés y en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento matematico de tipo GSM8K (problemas aritmeticos de varios pasos) con respuesta numerica evaluada por coincidencia exacta.
- Ajuste de preferencias orientado a mejorar la calidad de las respuestas en el dominio de matematicas elementales en `su`.
- Capacidad multilingue limitada al par `su`/`en` documentado; no se declaran otros idiomas.
- Soporte de tool calling, function calling, agentes o modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre ajuste de preferencias en idiomas de bajos recursos: el checkpoint sirve como referencia reproducible (semilla, hiperparametros y revisiones de dataset fijadas) para comparar metodos DPO con presupuesto minimo de datos.
- Evaluacion de transferencia entre idiomas: permite medir el efecto de un ajuste en sundanés sobre el rendimiento en ingles con el mismo scorer y split, util para estudiar olvido catastrofico.
- Generacion de problemas aritmeticos resueltos en sundanés: puede utilizarse para producir borradores de soluciones paso a paso que luego se revisan manualmente, dado el 29 % de exactitud reportado.
- Linea base para experimentos de destilacion o RFT: el pipeline de pares de preferencia (`gsm8k-su-rft-pairs`) y este checkpoint pueden servir de punto de partida para iteraciones posteriores con mas datos o mayor rango LoRA.
- Pruebas de infraestructura de entrenamiento: por su tamano (repo de 3,9 GB) y configuracion LoRA, es adecuado para validar pipelines de DPO en una sola GPU antes de escalar a modelos mayores.
- Analisis de calibracion y errores en matematicas multilingues: los intervalos de Wilson y las metricas por idioma permiten estudiar la varianza de la exactitud con 1319 ejemplos por condicion.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8082 [0,786; 0,829] | 1319 | 0,7908 | +1,74 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO sigmoide nativo | 0,2904 [0,267; 0,315] | 1319 | 0,2441 | +4,62 | `sanggusti/gsm8k-su@f1708e79` |

Scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048. Intervalos de Wilson al 95 %. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el modelo base es de 2B parametros y el repo ocupa 3,9 GB, por lo que en precision completa (fp16/bf16) se situaria en el entorno de 4-5 GB de VRAM, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano del modelo base, cabria en GPUs de consumo con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070) en bf16, y en GPUs de datacenter (A100, H100) para entrenamiento o lotes grandes; esta estimacion no procede de datos publicados en la ficha.
- Cabe en GPU de consumo: previsiblemente si, segun el tamano del modelo base, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7` | Base 2B (adaptador LoRA) | No disponible (entrenamiento 3072) | 0,2904 en `su`; 0,8082 en `en` | MIT | Hugging Face, 95 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | 0,2441 en `su`; 0,7908 en `en` | No disponible en la informacion | Hugging Face |
| Alternativas de ajuste DPO en idiomas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no hay garantia de robustez en produccion.
- Exactitud baja en sundanés: 0,2904 sobre 1319 ejemplos, insuficiente para uso autonomo en tareas matematicas reales.
- Entrenado con solo 345 filas de preferencia; el ajuste puede sobreajustar al dominio GSM8K y no generalizar a otras tareas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; el modelo base Qwen3.5-2B puede generar razonamientos plausibles pero incorrectos, especialmente en `su`.
- Limitaciones de contexto e idioma: no se documenta la ventana de contexto de inferencia; el soporte multilingue declarado se limita a `su` y la evaluacion a `en`.
- Restricciones de licencia: MIT permite uso comercial, pero al ser un adaptador LoRA sobre `Qwen/Qwen3.5-2B` conviene verificar la licencia del modelo base antes de distribuirlo.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se documentan cuantizaciones ni formatos alternativos (GGUF), lo que limita el despliegue en entornos sin `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de pares de preferencia: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
