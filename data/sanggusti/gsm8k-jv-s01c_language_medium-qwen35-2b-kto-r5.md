# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r5` es un checkpoint de ajuste por preferencias (KTO, Kahneman-Tversky Optimization) de un estudio de afinado de preferencias nativo denominado `s01c_language_medium`. Lo publica el usuario de Hugging Face `sanggusti` y parte del modelo base `Qwen/Qwen3.5-2B`, sobre el que se aplica un adaptador LoRA. El objetivo del experimento es mejorar el rendimiento en aritmetica de enunciado (`gsm8k`) en javanes (`jv`), un idioma de bajos recursos, sin degradar el comportamiento en ingles.

El modelo se distribuye como artefacto de investigacion con licencia MIT, etiquetado con `text-generation`, `low-resource`, `indonesian-languages`, `preference-tuning` y `kto`. La evaluacion usa la metrica `numeric_match_locale` con decodificacion determinista (temperatura 0.0) y 2048 tokens maximos: frente al modelo base, el checkpoint sube 3,11 puntos en el conjunto javanes (0,2350 a 0,2661) y mantiene practicamente igual el ingles (0,7908 a 0,7938, +0,30 puntos).

Su relevancia es metodologica mas que de producto: documenta un protocolo reproducible (seed 55, revisión fijada del dataset, hiperparametros publicados) para evaluar si el ajuste de preferencias en un idioma de bajos recursos ayuda sin castigar el desempeño en otro idioma. No es un modelo orientado a despliegue generalista, sino a experimentacion comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA; tags del Hub `qwen3_5_text` |
| Parametros totales | no disponible; el tag de parametros del Hub no esta verificado. El modelo base se denomina "2B" en el identificador |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | declarado: javanes (`jv`); evaluado ademas en ingles (`en`) como control de regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`); tamano del repositorio: 3,9 GB |

## Arquitectura y entrenamiento

El checkpoint deriva de `Qwen/Qwen3.5-2B` y se entrena mediante LoRA con KTO (`loss_type: kto`), un metodo de ajuste por preferencias por pares que no requiere emparejamiento humano estricto. Los modulos entrenables son `all-linear` con rango `r` = 16, `lora_alpha` = 32 y `lora_dropout` = 0,05. Los modulos objetivo listados en la model card son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones de estado `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`, estas ultimas propias de los bloques recurrentes de estado del modelo base.

El entrenamiento usa el dataset `sanggusti/gsm8k-jv-rft-pairs` en revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, con 325 filas y cobertura declarada de 0,325. Hiperparametros: `batch_size` 4, `per_device_batch_size` 2, `gradient_accumulation_steps` 2, tasa de aprendizaje 5e-06 con planificador coseno (`scheduler_num_cycles` 0,5, `warmup_ratio` 0,03, `min_lr_ratio` 0,0), 3 epocas, `beta` = 0,1 para KTO, `max_grad_norm` = 1,0, `weight_decay` = 0,0 y `train_on_inputs` = True. No se indica en la model card si hubo decodificacion especulativa, atencion lineal u otras optimizaciones de inferencia.

La evaluacion se realiza con el scorer `numeric_match_locale`, intervalo de confianza de Wilson al 95 %, `max_length` 3072 y 1319 ejemplos por conjunto, comparando contra el modelo base fijado en el mismo split.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`conversational`), heredada del modelo base y del pipeline `text-generation`.
- Aritmetica de enunciado (`gsm8k`) en javanes: el checkpoint alcanza 0,2661 de exactitud en el conjunto `gsm8k-jv`, frente a 0,2350 del base.
- Razonamiento aritmetico en ingles como habilidad no olvidada: 0,7938 en `gsm8k-en` frente a 0,7908 del base.
- Efecto de ajuste por preferencias (KTO) sobre respuestas del modelo hacia el formato de solucion esperado en el dataset de entrenamiento.
- Soporte multilingue limitado al par javanes-ingles evaluado; no se declaran otras lenguas.
- No se documentan tool calling, function calling, modo agente, capacidades de vision ni audio en la model card.
- No se documentan modos de razonamiento especiales (etiquetas think u otros) para este checkpoint.

## Casos de uso

- Investigacion reproductible sobre ajuste de preferencias en lenguas de bajos recursos: lanzar el checkpoint frente al base con la misma semilla y el mismo split `gsm8k-jv` para replicar el delta de +3,11 puntos y comparar con otras condiciones del estudio (`s01c_language_medium`).
- Evaluacion del efecto de KTO frente a otros metodos (por ejemplo, SFT o DPO) en pares de preferencias generados por RFT: el dataset `gsm8k-jv-rft-pairs` y los hiperparametros publicados permiten comparar directamente.
- Monitorizacion de regresion multilingue: usar `gsm8k-en` como control para medir cuanto "olvido" en ingles introduce el ajuste afinado (en este caso, +0,30 puntos).
- Generacion de resúmenes numericos locales en javanes para pruebas de exactitud: el scorer `numeric_match_locale` sugiere el uso de la salida para extractar una cifra final y comprobar coincidencia.
- Estudio de la configuracion de LoRA sobre bloques recurrentes de estado: la lista de modulos objetivo (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`) permite analizar el impacto de adaptar esas proyecciones frente a solo las de atencion.
- Referencia de linea base para equipos que quieran construir su propio afinado en javanes: el checkpoint fija un punto de partida a 0,2661 de exactitud, util para decidir si merece la pena ampliar datos (325 filas y cobertura 0,325 son escasos).

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud (Wilson 95 %) | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7938 [0,771, 0,815] | 1319 | 0,7908 | +0,30 puntos |
| jv | KTO nativo en javanes | 0,2661 [0,243, 0,291] | 1319 | 0,2350 | +3,11 puntos |

Datos procedentes de `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-jv@2b92d78b`. No hay resultados publicados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El repositorio ocupa 3,9 GB en formato safetensors, un dato que orienta sobre el peso en disco y no sobre la VRAM necesaria.
- GPU recomendadas: no disponible. Al estar etiquetado como `endpoints_compatible`, el checkpoint esta preparado para servirse con la infraestructura de endpoints de Hugging Face.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: libreria `transformers`, `pipeline` de `text-generation` y endpoints compatibles; no consta compatibilidad confirmada con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r5` | no disponible (base 2B, LoRA r=16) | no disponible (max_length de entrenamiento 3072) | gsm8k-jv 0,2661; gsm8k-en 0,7938 | MIT | Hugging Face, 84 descargas, 0 likes |
| `Qwen/Qwen3.5-2B` (base) | no disponible en esta ficha | no disponible en esta ficha | gsm8k-jv 0,2350; gsm8k-en 0,7908 | no disponible en esta ficha | Hugging Face |
| Otros checkpoints del mismo estudio (`s01c_language_medium`) | no disponible | no disponible | no disponible | MIT | no disponible |

No se dispone de datos de benchmark de modelos alternativos en la informacion proporcionada; la unica comparacion solida es la del checkpoint contra su propio modelo base.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente ("Research artifact; see the study reports for scope"). No hay garantia de calidad fuera del protocolo de evaluacion del estudio.
- Rendimiento bajo en la tarea objetivo: 0,2661 de exactitud en `gsm8k-jv` implica que casi 3 de cada 4 respuestas no coinciden numericamente, por lo que no es adecuado para un producto real.
- Entrenamiento con datos escasos: 325 filas y cobertura 0,325 sobre el dataset. Riesgo alto de sobreajuste al formato concreto de esas filas y de alucinacion de cifras o pasos intermedios.
- Sesgo lingüistico: el idioma declarado es exclusivamente javanes; el comportamiento en otras lenguas (incluida variantes del javanes no cubiertas) no se ha verificado.
- Sin pruebas de tool calling, agentes ni seguridad: la model card no documenta ninguna buena practica en estos ambitos.
- Licencia MIT: permite uso comercial, pero no hay aviso de la fuente sobre riesgos de uso productivo ni exenciones adicionales.
- El intervalo de confianza en javanes es amplio ([0,243, 0,291]), de modo que el delta de +3,11 puntos debe interpretarse con cautela y repetirse con semillas adicionales.
- Los parametros totales del tag del Hub no estan verificados; no deben usarse para dimensionar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
