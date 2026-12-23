# sanggusti/dev-gsm8k-min-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de investigacion derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` en Hugging Face. Se trata de un adaptador LoRA entrenado con KTO (Kahneman-Tversky Optimisation), un metodo de ajuste por preferencias, dentro de un estudio denominado "native-preference-tuning" (configuracion de serie `s01a_language_medium`). El objetivo declarado del experimento es evaluar el ajuste por preferencias en un idioma de bajos recursos: el minangkabau (`min`), con evaluacion complementaria en ingles (`en`) sobre GSM8K.

El modelo no es un lanzamiento de produccion, sino un checkpoint de desarrollo (pilot/smoke run) pensado para reproducibilidad de un estudio academico. La model card indica explicitamente que es un "dev checkpoint" y que los hiperparametros mas alla de la configuracion del adaptador no estan registrados en el repositorio. El repositorio ocupa 3,9 GB y tiene 78 descargas y 0 likes en el momento de la consulta.

Su relevancia es metodologica: documenta un flujo de ajuste por preferencias con LoRA sobre una base de 2B parametros, con intervalos de confianza de Wilson al 95 % y evaluacion en dos idiomas, lo que resulta util para investigadores que trabajan en alineacion multilingue de modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); el adaptador LoRA se aplica sobre la base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau) segun la model card; evaluacion tambien en `en` |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre `Qwen/Qwen3.5-2B`) |

Otros datos de la ficha del repositorio: libreria `transformers`, pipeline `text-generation`, tamano del repo 3,9 GB, creado el 2026-12-07 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con KTO. La configuracion del adaptador registrada en la model card es: `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`, con modulos objetivo `gate_proj`, `in_proj_z`, `v_proj`, `in_proj_qkv`, `down_proj`, `q_proj`, `out_proj`, `in_proj_b`, `o_proj`, `k_proj`, `up_proj` e `in_proj_a`. La presencia de modulos `in_proj_*` y `out_proj` sugiere que el adaptador cubre tambien capas de tipo SSM o hibridas de la arquitectura base, aunque la model card no detalla la arquitectura interna.

KTO es un metodo de optimizacion por preferencias que no requiere pares de respuestas emparejadas, a diferencia de DPO. El nombre del checkpoint (`lr5e6-e3-s01a`) apunta a una tasa de aprendizaje de 5e-6, tres epocas y la variante de serie `s01a`. Los datos de entrenamiento no estan registrados en el repositorio para esta ejecucion ("Training data not recorded in the repo for this run"), y la model card remite a ficheros de trazabilidad del estudio (`configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md`, seccion 3) que no se incluyen en la informacion disponible. No consta el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional (`conversational` en los tags del repositorio).
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K, evaluado en `min` y `en`.
- Ajuste por preferencias orientado a alinear respuestas en un idioma de bajos recursos (minangkabau).
- Capacidad multilingue limitada: la model card declara `min` como idioma de entrenamiento y evalua tambien en `en`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion multilingue: el checkpoint sirve como punto de comparacion reproducible para estudiar como KTO con LoRA afecta a un modelo de 2B en un idioma de bajos recursos, usando las metricas y los intervalos de Wilson ya publicados.
- Evaluacion de metodos de preferencia (KTO frente a DPO u otros): al estar etiquetado con `preference-tuning`, `lora` y `kto`, permite replicar la matriz de experimentos del estudio `s01a_language_medium` y comparar deltas frente a la base.
- Generacion de respuestas en minangkabau: el modelo puede emplearse para producir texto conversacional en `min`, un idioma con escasa cobertura en modelos comerciales, aunque con la precision limitada que reflejan sus resultados.
- Prototipado de asistentes de matematicas escolares en indonesio/minangkabau: el ajuste sobre GSM8K lo orienta a problemas aritmeticos de nivel escolar; seria adecuado para demos y validacion cualitativa, no para uso en produccion sin evaluacion adicional.
- Banco de pruebas de cuantizacion y despliegue de adaptadores LoRA: al ser un adaptador sobre una base de 2B, permite medir el coste de fusionar el adaptador y desplegar el modelo resultante en entornos con recursos limitados.
- Estudio de transferencia entre idiomas: la evaluacion simultanea en `min` (0,3306) y `en` (0,7688) permite analizar la brecha de rendimiento entre el idioma de ajuste y el idioma dominante de la base.
- Docencia y formacion: util como ejemplo practico de pipeline completo (LoRA + KTO + evaluacion con intervalos de confianza) en cursos de ajuste fino de LLM.

## Benchmarks y rendimiento

Evaluacion publicada en la model card con el scorer `numeric_match_locale` como metrica principal e intervalos de Wilson al 95 %. No hay referencia de la base ("No base reference available (dev evals outside the matrix)").

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,3306 [0,306; 0,356] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0,7688 [0,745; 0,791] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La informacion proporcionada no incluye el recuento verificado de parametros ni los pesos en precision concreta, y se indica expresamente que no se infiera tamano de pesos ni VRAM a partir del recuento sin verificar.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (depende del tamano real de la base `Qwen/Qwen3.5-2B` y de la cuantizacion, datos no proporcionados).
- Opciones de despliegue: el repositorio declara compatibilidad con `transformers` y `endpoints_compatible`; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1` | No disponible | No disponible | GSM8K `min`: 0,3306; `en`: 0,7688 | MIT | Hugging Face (78 descargas) |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | No disponible (sin referencia base en la model card) | No disponible en la informacion proporcionada | Hugging Face |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros checkpoints del mismo estudio ni con modelos alternativos de tamano o tarea equivalentes.

## Limitaciones y advertencias

- Es un checkpoint de desarrollo (pilot/smoke run), no un modelo final ni validado para produccion.
- Los hiperparametros mas alla de la configuracion del adaptador no estan registrados en el repositorio.
- Los datos de entrenamiento no estan registrados en el repositorio para esta ejecucion, lo que impide auditar composicion, sesgos o procedencia.
- No hay referencia de la base en la evaluacion: los deltas frente a `Qwen/Qwen3.5-2B` son desconocidos, por lo que no se puede atribuir la mejora o el deterioro al ajuste.
- La precision en `min` (0,3306) es baja en terminos absolutos y muy inferior a la de `en` (0,7688), lo que refleja una brecha notable entre idiomas.
- La evaluacion se realiza sobre un unico benchmark (GSM8K) con un scorer de coincidencia numerica; no cubre razonamiento abierto, codigo ni seguridad.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un modelo de 2B con ajuste por preferencias sobre datos limitados, el riesgo es relevante y debe validarse.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: MIT permite uso comercial, pero al ser un adaptador sobre `Qwen/Qwen3.5-2B` conviene verificar la licencia de la base antes de cualquier uso comercial.
- Longitud de contexto e idiomas soportados mas alla de `min` y `en`: no disponibles.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para estimar requisitos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min (revision `d468efb6`)
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
