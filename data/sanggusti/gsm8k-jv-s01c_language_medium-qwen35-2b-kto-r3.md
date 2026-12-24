# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r3` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimisation) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el autor `sanggusti` como artefacto de investigación dentro de un estudio de preference tuning nativo para lenguas de bajos recursos. El objetivo concreto es mejorar el razonamiento aritmético en javanés (`jv`) sobre el conjunto GSM8K traducido, un escenario donde los modelos generalistas rinden muy por debajo de su nivel en inglés.

La variante se entrena con LoRA (`r=16`, `alpha=32`, `all-linear`) sobre un único dataset de pares de preferencia, `sanggusti/gsm8k-jv-rft-pairs` (325 filas, cobertura 0,325), con semilla 33 y la configuración `s01c_language_medium`. El resultado reportado es una mejora de +4,55 puntos de precisión en javanés (de 0,2350 a 0,2805, n=1319) sin degradación en inglés (0,7908 idéntico al base).

Su relevancia es metodológica más que de producto: documenta de forma reproducible cómo el ajuste por preferencias con pocos datos afecta a una lengua de bajos recursos, con particiones de evaluación fijadas por revisión y métricas con intervalos de Wilson al 95 %. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (etiqueta `qwen3_5_text`); adaptador LoRA fusionado o aplicado sobre el base |
| Parametros totales | no disponible (el modelo base se denomina Qwen3.5-2B; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | no disponible (no se publican pesos cuantizados; el repo contiene safetensors) |
| Idiomas soportados | javanes (`jv`) como idioma de entrenamiento; el base es multilingue, pero la model card solo declara `jv` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El método de preferencias es KTO con `beta=0.1` y `loss_type=kto`, optimizador con `learning_rate=5e-06`, scheduler coseno (`scheduler_num_cycles=0.5`), `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `batch_size=4`, `gradient_accumulation_steps=2`, `per_device_batch_size=2`, 3 epocas y `train_on_inputs=True`.

Los datos provienen de un unico dataset, `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con 325 filas y una cobertura declarada de 0,325. La evaluacion se realiza con el scorer `numeric_match_locale`, temperatura 0.0 y 2048 tokens maximos, sobre `sanggusti/gsm8k-en@675872dd` para la regresion en ingles y `sanggusti/gsm8k-jv@2b92d78b` para el rendimiento nativo en javanes (n=1319 en cada conjunto). El autor no documenta detalles adicionales del dataset de preferencias ni innovaciones tecnicas mas alla del propio protocolo experimental.

## Capacidades

- Generacion de texto conversacional en javanes y en el resto de idiomas cubiertos por el base Qwen3.5-2B.
- Razonamiento aritmetico de tipo GSM8K en javanes, con una mejora medida de +4,55 puntos sobre el base en el split de evaluacion fijado.
- Respuesta a problemas matematicos de varios pasos con evaluacion por coincidencia numerica (`numeric_match_locale`), no por coincidencia de texto.
- Regresion nula en ingles: la precision reportada en `gsm8k-en` es identica a la del base (0,7908), lo que indica que el ajuste no degrada la capacidad previa.
- Capacidades heredadas del base (tool calling, modo de razonamiento con etiquetas think, agentes) no estan verificadas ni documentadas para este checkpoint.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Investigacion sobre preference tuning en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (misma semilla, mismo split, misma metrica) frente a otras variantes de la serie `s01c_language_medium` y frente al base sin ajustar.
- Evaluacion de aritmetica escolar en javanes: permite medir la brecha entre el rendimiento en ingles (0,7908) y en javanes (0,2805) con un protocolo estandarizado y conjuntos de evaluacion fijados por revision.
- Estudio de regresion multilingue: al reportar cero perdida en ingles, es un candidato para analizar si el ajuste por preferencias con pocos datos (325 filas) preserva capacidades del idioma dominante.
- Base para ablaciones de hiperparametros: la configuracion documentada (KTO, beta=0.1, lora_r=16, lr=5e-06, 3 epocas) permite reproducir y variar un unico factor para aislar su efecto.
- Generacion de datos sinteticos en javanes para entrenamiento posterior: puede usarse para producir borradores de soluciones aritmeticas que luego se filtran por verificacion numerica.
- Banco de pruebas de pipelines de evaluacion: el scorer `numeric_match_locale` con intervalos de Wilson al 95 % y exportaciones en `logs/<series>/<benchmark>/<lang>/<condition>/` sirve para validar infraestructura de evaluacion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7908 [0,768; 0,812] | 1319 | 0,7908 | +0,00 | `sanggusti/gsm8k-en@675872dd` |
| jv | Checkpoint KTO nativo | 0,2805 [0,257; 0,305] | 1319 | 0,2350 | +4,55 | `sanggusti/gsm8k-jv@2b92d78b` |

Intervalos de confianza de Wilson al 95 %. Decodificacion con temperatura 0,0 y 2048 tokens maximos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros no esta confirmado y el tamano del repositorio (3,9 GB) incluye el adaptador y artefactos, por lo que no debe usarse para inferir el peso real.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la model card declara `transformers` como libreria y la etiqueta `endpoints_compatible`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (s01c_language_medium, KTO) | Base Qwen3.5-2B | no disponible (max_length de entrenamiento 3072) | 0,2805 | MIT | Hugging Face, 121 descargas |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | 0,2350 | no disponible en la informacion | Hugging Face |
| Otras variantes de la serie s01c_language_medium | Base Qwen3.5-2B | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos numericos es frente al modelo base, con una ganancia de +4,55 puntos en javanes y sin cambios en ingles. No hay informacion sobre modelos alternativos equivalentes en ajuste de preferencias para javanes.

## Limitaciones y advertencias

- Artefacto de investigacion declarado explicitamente por el autor; no esta validado para uso en produccion.
- Precision absoluta baja en javanes (0,2805, intervalo [0,257; 0,305]): mas de dos tercios de las respuestas evaluadas no coinciden numericamente con la solucion esperada.
- Dependencia de un unico dataset de 325 filas, con cobertura declarada de 0,325; el riesgo de sobreajuste a ese conjunto y de escasa generalizacion fuera de el es alto.
- El ajuste LoRA se aplica sobre modulos lineales de un base de 2B; no se documenta el impacto en tareas distintas de la aritmetica evaluada.
- No hay evaluacion de sesgos, toxicidad ni alucinacion en la informacion disponible.
- El idioma declarado es unicamente `jv`; el comportamiento en otros idiomas distintos del ingles evaluado no esta medido.
- La licencia MIT permite uso comercial sin restricciones formales, pero el autor no ofrece garantias ni soporte.
- La model card no documenta la longitud de contexto efectiva del checkpoint ni la compatibilidad con runtime de inferencia alternativos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de preferencias: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Esplit de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Esplit de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
