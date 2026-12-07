# rwlinno/finopd-qwen3.5-9b-policy

## Resumen

FinOPD Qwen3.5-9B exposure policy es un adaptador LoRA de rango 16 publicado por el usuario rwlinno sobre el modelo base Qwen/Qwen3.5-9B. No se distribuye como modelo fusionado, sino como pesos de adaptador que deben cargarse junto al modelo base en BF16. Su proposito no es la conversacion financiera general, sino actuar como una politica numerica restringida que asigna a cada episodio una de tres acciones discretas de exposicion a renta variable estadounidense: efectivo, media exposicion o exposicion completa (codigos A, B y C).

El adaptador consume veinte caracteristicas OHLCV causales redondeadas a cinco decimales y puntua las tres acciones sobre un horizonte de cinco sesiones bursatiles mantenidas. La seleccion del checkpoint se realizo sobre un subconjunto fijo de validacion de 100 episodios, escogiendo el paso 48 entre los pasos 16, 32, 48 y 64. El entrenamiento completo consistio en 256 episodios muestreados, no en una pasada sobre los 4.900 episodios previos a 2023 disponibles.

La relevancia de esta publicacion es metodologica mas que de rendimiento: documenta de forma explicita un contrato de evaluacion serial batch-one, reproduce exactamente las probabilidades guardadas y publica intervalos de confianza bootstrap por bloques de fechas. El propio autor declara que la puerta de despliegue en validacion es falsa y que la mejora frente al modelo base no supera a las lineas base estaticas, por lo que debe tratarse como un artefacto de investigacion, no como un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B) con adaptador LoRA de rango 16 sobre proyecciones de atencion seleccionadas |
| Parametros totales | 9B en el modelo base; el adaptador LoRA se distribuye por separado (72 tensores LoRA-B, todos no nulos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la configuracion verificada usa BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un Qwen3.5-9B congelado en BF16, con actualizaciones LoRA de rango 16 unicamente en proyecciones de atencion seleccionadas. El entrenamiento emplea una variante de bandido contextual de un solo paso sobre destilacion hindsight on-policy: muestras frescas de la politica, objetivos de un profesor hindsight congelado previo a la actualizacion, un critico de riesgo analitico, perdida de Jensen-Shannon, KL de referencia y una guarda KL posterior a la actualizacion. No se trata de un entrenamiento de trayectoria multiagente ni de parametros completos.

La ejecucion uso semilla 42, 64 pasos, tamano de lote cuatro y tasa de aprendizaje 2e-5, lo que suma 256 episodios de entrenamiento muestreados. Los datos cubren un universo fijo de 25 acciones supervivientes, con 2.075 episodios de validacion en 2023-2024 y 1.425 de test en 2025 hasta mayo de 2026. Los episodios estan separados por seis sesiones, comienzan en efectivo, observan el cierre en t, entran al cierre en t+1 y salen al cierre en t+6. El adaptador guardado reproduce las 100 probabilidades del subconjunto de validacion seleccionado con error absoluto maximo de 0.0.

## Capacidades

- Clasificacion restringida de exposicion: asigna probabilidades normalizadas a tres acciones discretas (A = efectivo, B = media exposicion, C = exposicion completa).
- Consumo de veinte caracteristicas OHLCV causales redondeadas a cinco decimales, sin ticker, fecha, resultados futuros ni factores privados en el prompt.
- Puntuacion numerica determinista bajo inferencia serial batch-one con `use_cache=False` y `enable_thinking=False`.
- Servicio mediante API local restringida (`POST /v1/policy/score`) que acepta un array de caracteristicas numericas.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto libre; el autor prohibe explicitamente sustituir la inferencia por generacion de texto sin restricciones.
- Capacidad multilingue: no disponible; la model card solo declara ingles.

## Casos de uso

- Investigacion de politicas de asignacion: el adaptador sirve como referencia reproducible para estudiar bandidos contextuales de un paso aplicados a decisiones de exposicion, gracias a que el contrato de evaluacion serial esta documentado y es verificable.
- Panel asesor en herramientas internas: la model card indica que los scores se exponen como panel advisory que no determina los pesos de cartera, de modo que puede integrarse como senal auxiliar en un cuadro de mando de investigacion.
- Reproduccion de experimentos: el repositorio fuente incluye scripts de construccion de datos, entrenamiento, evaluacion y servido, lo que permite reconstruir el pipeline con un panel OHLCV debidamente licenciado.
- Auditoria de contratos de evaluacion: el archivo `evaluation.json` y la reproducibilidad exacta de las probabilidades lo convierten en un caso de estudio sobre como documentar inferencia batch-one en produccion.
- Pruebas de infraestructura de servido: dado que la configuracion verificada se ejecuto en una L20 de 46 GB, puede emplearse para validar despliegues de adaptadores PEFT con transformers 5.5.0 y peft 0.18.1.
- Comparacion de lineas base: util para contrastar el comportamiento de una politica aprendida frente a lineas base estaticas (efectivo y media exposicion fija) en el mismo universo y horizonte.

## Benchmarks y rendimiento

| Metrica | Validacion base | Validacion adaptador | Test base | Test adaptador |
|---|---:|---:|---:|---:|
| Utilidad media de riesgo | -0.00405136 | -0.00321179 | -0.00618545 | -0.00503056 |
| Retorno neto medio por episodio | 0.00083399 | 0.00060958 | -0.00003695 | -0.00005796 |
| Exposicion media | 0.57848 | 0.44720 | 0.56559 | 0.44472 |
| Precision hindsight de accion | 0.18651 | 0.55904 | 0.21895 | 0.54456 |
| Brier score | 0.80675 | 0.60278 | 0.79476 | 0.60689 |

La utilidad se define como `e*(return-0.0025) - 3*(e*vol5)^2 - 0.25*e*drawdown`, con `vol5=max(annualized_20day_volatility,0.05)*sqrt(5/252)` y `e` la exposicion. La mejora de utilidad del adaptador menos la base tiene intervalo bootstrap circular por bloques de fechas al 95% de [0.000394, 0.001272] en validacion y [0.000497, 0.001925] en test. La utilidad de efectivo es cero y la de media exposicion estatica es -0.002987 en validacion y -0.004704 en test, ambas mejores que la utilidad media del adaptador. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; la configuracion verificada requiere una GPU CUDA compatible con memoria suficiente para BF16 del modelo de 9B. El autor probo una unica L20 de 46 GB.
- GPU recomendadas: L20 de 46 GB (configuracion verificada); no se documentan otras.
- Cabe en GPU de consumo: no disponible; no se documenta ejecucion en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: servidor local propio (`scripts/serve_policy.py`) con torch 2.10.0, transformers 5.5.0 y peft 0.18.1, atencion SDPA, BF16, `use_cache=False`, `enable_thinking=False` y batch size uno. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se especifica inferencia serial batch-one.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinOPD Qwen3.5-9B exposure policy | 9B base + LoRA rango 16 | no disponible | Politica de exposicion restringida a tres acciones | apache-2.0 | Adaptador en Hugging Face, codigo en GitHub |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo de lenguaje general | no disponible en la informacion | Hugging Face |
| Linea base estatica de media exposicion | no aplica | no aplica | Exposicion fija del 50% | no aplica | Referencia interna del estudio |

No se dispone de datos de otros adaptadores financieros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La puerta de despliegue en validacion es falsa segun el propio autor.
- La mejora frente al modelo base no supera a las lineas base estaticas: efectivo y media exposicion fija obtienen mejor utilidad media que el adaptador.
- El entrenamiento uso solo 256 episodios muestreados, muy por debajo de los 4.900 episodios previos a 2023 disponibles.
- El checkpoint se selecciono entre cuatro candidatos sobre 100 episodios de validacion; no se reclama un mejor modelo global.
- Los resultados son estimaciones de episodio unico, no retornos de una cartera invertible; la rentabilidad no esta establecida.
- La integracion a nivel de cartera no ha sido validada.
- El panel de mercado fuente, las predicciones por episodio y el banco de factores privados no se redistribuyen, lo que limita la reproduccion byte a byte.
- Las caracteristicas anonimizadas no garantizan ausencia de contaminacion por preentrenamiento.
- El universo es un conjunto fijo de 25 acciones supervivientes, lo que introduce sesgo de supervivencia.
- Uso restringido: debe emplearse con logits limitados a los codigos A/B/C de un solo token tras el prefijo de asistente y normalizados; no se debe sustituir por generacion de texto libre.
- Idioma limitado al ingles segun la model card.
- Riesgo de alucinacion no evaluado en este contexto, dado que la tarea es de clasificacion restringida y no de generacion abierta.
- La licencia apache-2.0 permite uso comercial del adaptador, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/rwlinno/finopd-qwen3.5-9b-policy
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio fuente: https://github.com/RWLinno/FinOPD/tree/main
- Script de construccion de datos: `scripts/training/build_policy_data.py`
- Script de entrenamiento: `scripts/training/train_policy.py`
- Script de evaluacion: `scripts/training/evaluate_policy.py`
- Script de servido: `scripts/serve_policy.py`
- Evidencia de evaluacion: `evaluation.json`
- Contrato de politica: `policy_contract.json`
