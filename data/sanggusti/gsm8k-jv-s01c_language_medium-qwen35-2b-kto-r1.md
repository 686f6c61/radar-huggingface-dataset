# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1` es un checkpoint de ajuste fino por preferencias publicado por el usuario `sanggusti` (no se indica institucion u organizacion responsable) dentro de un estudio de preference tuning nativo en lenguas de bajos recursos (`s01c_language_medium`). Parte de `Qwen/Qwen3.5-2B`, un modelo de texto de alrededor de 2 000 millones de parametros, y se especializa en el idioma javanes (`jv`), en el que la model card declara `language: [jv]`.

El modelo se entrena con KTO (Kahneman-Tversky Optimization) sobre LoRA en todos los modulos lineales, usando un conjunto de 325 filas de pares de preferencia derivados de GSM8K en javanes (`sanggusti/gsm8k-jv-rft-pairs`). Su proposito es mejorar el razonamiento aritmetico de pocos pasos en javanes sin degradar el rendimiento en ingles: el checkpoint reporta 27,37 % de acierto en GSM8K-JV frente al 23,50 % del modelo base (+3,87 puntos) y una variacion de -0,08 puntos en GSM8K-EN.

Su relevancia es metodologica mas que de producto: sirve como artefacto reproducible y trazable (revisiones de dataset fijadas, hiperparametros completos, intervalos de Wilson y ledger de experimentos) para investigar como el tuning de preferencias afecta el multilinguecimiento de modelos pequenos en idiomas con poco corpus, y para calibrar si el ajuste localizado introduce regresiones en la lengua dominante de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card; tipo `qwen3_5_text` (familia Qwen3.5), con modulos LoRA con nombres propios de atencion lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) |
| Parametros totales | no disponible con verificacion (el identificador y el modelo base indican 2B; no se ha verificado el conteo de parametros) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible como especificacion del modelo; `max_length` de entrenamiento: 3072 |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican versiones cuantizadas) |
| Idiomas soportados | javanes (`jv`) segun el campo `language`; el checkpoint evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors; libreria `transformers` (adaptador LoRA/KTO, tamano de repo 3,9 GB) |

## Arquitectura y entrenamiento

El punto de partida es `Qwen/Qwen3.5-2B`, etiquetado en el repo con el tipo `qwen3_5_text`. La configuracion de LoRA incluye multiples proyecciones de entrada de atencion (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`) y `out_proj`, ademas de `q_proj`, `k_proj`, `v_proj`, `o_proj` y los MLP (`gate_proj`, `up_proj`, `down_proj`), lo que sugiere bloques de atencion hibridos con componentes lineales. El checkpoint es un artefacto de ajuste por preferencias, no un preentrenamiento desde cero.

El entrenamiento usa KTO (`loss_type: kto`) con `beta` 0,1 sobre 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs` (revision fijada `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, cobertura declarada 0,325). Hiperparametros destacados: LoRA con `r` 16, `alpha` 32, `dropout` 0,05 y modulos `all-linear`; 3 epocas; batch efectivo de 8 (batch_size 4 con perdevice 2 y acumulacion 2); tasa de aprendizaje 5e-06 con planificador coseno y `warmup_ratio` 0,03; `max_grad_norm` 1,0; `weight_decay` 0,0; `max_length` 3072; `train_on_inputs` verdadero; semilla 11.

La evaluacion se realiza con el scorer `numeric_match_locale`, decodificacion determinista (temperatura 0,0), hasta 2048 tokens generados y n = 1319 por condicion. La condicion de regresion en ingles compara contra el base fijado evaluado en el mismo split, y las cifras se acompanan de intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generacion de texto en javanes y en ingles conversacional (`pipeline: text-generation`, etiqueta `conversational`).
- Razonamiento aritmetico de cadena de pensamiento sobre problemas tipo GSM8K, objeto del ajuste.
- Ajuste por preferencias KTO, orientado a alinear la respuesta del modelo en el dominio de matematicas etiquetadas en javanes.
- No se documentan capacidades de tool calling, function calling ni uso como agente.
- No se documenta razonamiento multi-paso fuera del dominio GSM8K, ni vision, ni audio, ni modo de pensamiento explicito (no hay menciones a etiquetas think en el material disponible).

## Casos de uso

- Evaluacion de metodos de preference tuning: el checkpoint permite reproducir el experimento s01c_language_medium comparando la variante KTO frente al base en GSM8K-JV, util para investigadores que analizan la sensibilidad de KTO al volumen de pares de preferencia.
- Investigacion de regresion multilingue: la paridad en GSM8K-EN (-0,08 puntos, dentro del intervalo de Wilson del base) lo hace adequado para estudiar si el ajuste localizado desestabiliza la lengua dominante.
- Generacion de pares de preferencia y datos de ajuste: el perfil de salidas deterministicas con `numeric_match_locale` permite filtrar respuestas por coincidencia numerica en la validacion de datasets de javanes.
- Estudio experimental de LoRA sobre arquitecturas Qwen3.5: la configuracion documentada (todos los modulos lineales, alpha 32, r 16) sirve como referencia base para comparar recetas de ajuste en modelos de 2B.
- Prototipado de tutoria de aritmetica elemental en javanes: el modelo puede utilizarse en entornos de investigacion para generar explicaciones de problemas de varios pasos, con verificacion humana de las respuestas.
- Analisis de calibracion y fiabilidad: los intervalos de Wilson sobre 1319 muestras y la evaluacion a temperatura 0,0 permiten medir la varianza de las salidas en problemas aritmeticos, un insumo para decidir umbrales de confianza.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | regresion en ingles, checkpoint KTO | 0,7900 [0,767; 0,811] | 1319 | 0,7908 | -0,08 |
| jv | checkpoint KTO nativo | 0,2737 [0,250; 0,298] | 1319 | 0,2350 | +3,87 |

Scorer: `numeric_match_locale`; temperatura 0,0; max tokens 2048; intervalos de Wilson 95 %. Datos de evaluacion: `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-jv@2b92d78b`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. Como referencia de la clase 2B, la inferencia en FP16 suele requerir del orden de 4 a 5 GB, y en 4-bit alrededor de 2 a 3 GB, pero el conteo de parametros de este checkpoint no esta verificado y la ficha no publica mediciones.
- GPU recomendadas: no disponibles datos especificos. Por la clase del modelo, una GPU de consumo con 8 GB o mas deberia poder servirlo en cuantizacion baja, y una A100 o H100 no aportaria beneficio relevante por el tamano reducido.
- Cabe en GPU de consumo: previsiblemente si (clase 2B), aunque sin mediciones publicadas.
- Opciones de despliegue: al ser un checkpoint en safetensors compatible con `transformers`, es desplegable con cargadores estandar de la libreria; el repo no documenta integracion con vLLM, llama.cpp, Ollama o TGI, y no se distribuyen pesos GGUF.
- Latencia y throughput: no disponibles.
- Nota de disco: tamano de repo 3,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1` | no verificado (clase 2B) | `max_length` de entrenamiento 3072; contexto del base no disponible | GSM8K-JV 27,37 %; GSM8K-EN 79,00 % | MIT | Hugging Face, 100 descargas, 0 likes |
| `Qwen/Qwen3.5-2B` (base) | no disponible | no disponible | GSM8K-JV 23,50 %; GSM8K-EN 79,08 % (split del estudio) | no disponible en la informacion | Hugging Face |
| Otras variantes del estudio (`s01c_language_medium`, otros metodos o semillas) | no disponible | no disponible | no disponible | MIT | no disponible en la informacion |

No se identifican en la informacion disponible otros modelos comparables publicados especificamente para GSM8K en javanes.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como `research` y limita su alcance a los informes del estudio.
- Precision absoluta baja en javanes: 27,37 % (intervalo 95 % entre 25,0 % y 29,8 %), insuficiente para uso directo en productos sin verificacion de las respuestas.
- Los intervalos de Wilson del rendimiento en javanes se solapan parcialmente con el base; la mejora de +3,87 puntos debe interpretarse dentro de esa precision estadistica.
- Tamano de datos de ajuste muy reducido: 325 filas con cobertura declarada de 0,325, por lo que el efecto puede no generalizar fuera de GSM8K.
- Riesgo de alucinacion en generacion de texto libre no evaluado: la evaluacion solo cubre coincidencia numerica exacta.
- Sesgos y comportamiento cualitativo en javanes (registro formal u informal, variantes dialectales) no documentados.
- Sin datos sobre cuantizacion, despliegue en servidores de inferencia, latencia ni requisitos de hardware verificados.
- Licencia MIT: permite uso comercial, pero no hay documentacion sobre derechos de los datos de entrenamiento subyacentes de GSM8K ni del modelo base.
- Uso de LoRA (`train_on_inputs: True`) y de un conjunto de pares de preferencia no documentado mas alla de su identificador; la reproducibilidad depende de revisiones fijadas que pueden quedar obsoletas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Repositorio del estudio (referencias en la model card): `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` (seccion 3); URL no disponible.
