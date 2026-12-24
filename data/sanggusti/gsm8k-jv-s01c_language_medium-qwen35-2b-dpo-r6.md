# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

El modelo `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6` es un adaptador de ajuste por preferencias (DPO con funcion de perdida sigmoide) derivado del modelo base `Qwen/Qwen3.5-2B` y publicado por el autor `sanggusti` en Hugging Face. Forma parte de un estudio de ajuste por preferencias nativo denominado `s01c_language_medium`, con el idioma de entrenamiento `jv` (javanés) y semilla 66. Su proposito es mejorar el razonamiento aritmetico en javanés sobre el conjunto GSM8K traducido, un escenario de bajos recursos.

Tecnicamente es un adaptador LoRA entrenado sobre el modelo base Qwen 3.5 de 2.000 millones de parametros, orientado a tareas de generacion de texto conversacional. El entrenamiento se realizo sobre el dataset `sanggusti/gsm8k-jv-rft-pairs` (325 filas, cobertura 0,325) y emplea una configuracion LoRA con rango 16 y modulos lineales completos, lo que permite una actualizacion de bajo coste sobre el modelo base.

Su relevancia actual radica en que documenta de forma reproducible (con revisiones fijadas, hiperparametros completos y evaluacion con intervalos de confianza de Wilson) el efecto del ajuste DPO en un idioma de bajos recursos: mejora la precision en javanés en +3,49 puntos porcentuales (alcanzando 0,2699) sin degradar el ingles, que incluso mejora +1,36 puntos (0,8044).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `Qwen/Qwen3.5-2B`, tipo `qwen3_5_text`); adaptador LoRA sobre modelo base |
| Parametros totales | No disponible de forma verificada; el modelo base es de 2.000 millones de parametros segun su nombre, pero el recuento del adaptador no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `max_length` de entrenamiento 3072 tokens; longitud de contexto nativa del modelo base no disponible |
| Tipos de cuantizacion | No disponible (se publica en `safetensors` con `transformers`) |
| Idiomas soportados | Javanés (`jv`) segun la model card; el modelo base Qwen 3.5 soporta multilingue, pero no se detalla en la informacion disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura del modelo `Qwen/Qwen3.5-2B`, un transformer de 2.000 millones de parametros, sobre el que se aplica un adaptador LoRA con rango `r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos entrenables `all-linear` (entre ellos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones de estado `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`). El ajuste emplea DPO con funcion de perdida sigmoide (`loss_types=['sigmoid']`) y `beta=0.1`.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-jv-rft-pairs` en su revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, con 325 filas y una cobertura de 0,325. La configuracion de entrenamiento incluye `batch_size=4`, `gradient_accumulation_steps=4`, `per_device_batch_size=1`, `learning_rate=5e-06`, `lr_scheduler_type=cosine`, `scheduler_num_cycles=0.5`, `min_lr_ratio=0.0`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `n_epochs=3`, `max_length=3072`, `truncation_mode=keep_end` y `train_on_inputs=True`. La evaluacion emplea el scorer `numeric_match_locale` como metrica principal, con decodificacion a temperatura 0.0 y `max_tokens=2048`.

## Capacidades

- Generacion de texto conversacional en javanés (`jv`), orientada a tareas de razonamiento aritmetico tipo GSM8K.
- Resolucion de problemas matematicos de varios pasos en javanés y en ingles (se evalua en ambos idiomas).
- Soporte de tool calling / function calling: heredado del modelo base Qwen 3.5; no se detalla especificamente en la informacion disponible para el adaptador.
- Soporte de agentes y razonamiento multi-paso: heredado del modelo base; no documentado especificamente para el adaptador.
- Capacidades multilingues: el entrenamiento es en javanés con regresion evaluada en ingles; el resto de idiomas del modelo base no se detalla.
- Capacidad especial: checkpoint de investigacion de ajuste por preferencias (DPO) con metrica de evaluacion localizada (`numeric_match_locale`).

## Casos de uso

- Investigacion sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint permite reproducir y comparar el efecto del DPO sigmoide sobre `Qwen/Qwen3.5-2B` en javanés, usando las revisiones fijadas y la semilla documentadas.
- Evaluacion de regresion multilingue: al incluir un punto de evaluacion en ingles (0,8044 de precision) permite medir si el ajuste en javanés degrada o no el rendimiento en ingles dentro de un mismo pipeline de experimentacion.
- Sistemas de tutoria aritmetica para javanés: el modelo puede generar explicaciones paso a paso de problemas matematicos escolares en javanés, aprovechando los 3072 tokens de `max_length` de entrenamiento.
- Generacion de pares de preferencia y datos sinteticos: al estar ajustado sobre pares de preferencia (`gsm8k-jv-rft-pairs`), puede utilizarse como generador base para ampliar datasets en javanés.
- Integracion en pipelines `transformers`: al publicarse en `safetensors` con la libreria `transformers` y ser `endpoints_compatible`, se puede desplegar en servicios de inferencia compatibles con esos formatos.
- Comparativa experimental controlada de metodos de ajuste: sirve como linea base de la serie `s01c_language_medium` para comparar con otras variantes de entrenamiento con la misma semilla y configuracion.

## Benchmarks y rendimiento

Evaluacion con `numeric_match_locale`, temperatura 0.0, `max_tokens=2048`; intervalos de Wilson al 95 %.

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8044 [0,782; 0,825] | 1319 | 0,7908 | +1,36 |
| jv | Checkpoint DPO-sigmoide nativo | 0,2699 [0,247; 0,295] | 1319 | 0,2350 | +3,49 |

Datos de evaluacion: `sanggusti/gsm8k-en@675872dd` para ingles y `sanggusti/gsm8k-jv@2b92d78b` para javanés.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros del adaptador no esta confirmado y no se debe inferir el tamano de pesos a partir de el. El modelo base es de 2.000 millones de parametros segun su denominacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; depende del modelo base y de la cuantizacion elegida, no documentada.
- Opciones de despliegue: `transformers` (libreria declarada), `endpoints_compatible` segun los tags; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables en la informacion proporcionada (mismos parametros, mismo idioma o misma tarea) con los que contrastar parametros, contexto, rendimiento y licencia. La unica referencia comparativa disponible es el propio modelo base `Qwen/Qwen3.5-2B`, frente al cual el checkpoint mejora +3,49 puntos en javanés y +1,36 puntos en ingles segun la evaluacion del autor.

## Limitaciones y advertencias

- Es un artefacto de investigacion: la model card indica explicitamente que su alcance viene definido por los informes del estudio y no garantiza uso en produccion.
- La precision en javanés es baja en terminos absolutos (0,2699), por lo que no es adecuado para tareas aritmeticas en produccion sin validacion adicional.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; al ser un modelo de 2.000 millones de parametros y con datos de entrenamiento limitados (325 filas), el riesgo en dominios fuera de GSM8K no es despreciable.
- Limitacion de idioma: el ajuste se centra en javanés (`jv`) y en la regresion en ingles; no hay datos sobre el resto de idiomas del modelo base.
- Limitacion de contexto: el entrenamiento usa `max_length=3072`; no hay datos sobre el comportamiento con secuencias mas largas.
- Restricciones de licencia: la licencia es MIT, permisiva para uso comercial, pero el uso del modelo base `Qwen/Qwen3.5-2B` debe cumplir la licencia del propio modelo base, no detallada en la informacion disponible.
- Poca adopcion: 77 descargas y 0 likes; no se ha verificado el modelo de forma comunitaria.
- Los intervalos de confianza de Wilson indican incertidumbre no despreciable en las metricas (por ejemplo, 0,2699 con intervalo [0,247; 0,295]).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion (javanés): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Papers, blogs, repositorios o demos adicionales: no disponibles en la informacion proporcionada.
