# Tonic/halo-ws-f-materialized-gemma4e2b

## Resumen

halo-ws-f-materialized-gemma4e2b es un modelo derivado de Qwen/Qwen3-4B-Instruct-2507 publicado por el usuario Tonic en Hugging Face. No se trata de un modelo entrenado de forma convencional, sino de un artefacto experimental: reproduce el modelo base completo de Qwen y sustituye 24 bloques de pesos muestreados (cada uno de 256 valores float32, cuantizados a 4 bits) por los pesos decodificados que emitió un modelo generador de bits denominado "F bit-writer". El resto de los pesos permanece intacto respecto al modelo base.

El modelo se produjo en el marco de la White Circle Halo Competition (pista `ft-hf`, modelo Qwen/Qwen3-4B-Instruct-2507, fecha de corte el 10 de diciembre de 2026), con @Josephrp como lider de equipo. La motivacion es evaluar si un modelo puede reconstruir bloques de pesos de otro modelo a partir de una representacion comprimida emitida por un generador, un ejercicio de investigacion sobre el espacio de pesos (weight-space) mas que un modelo listo para produccion.

Aunque la arquitectura subyacente es la de Qwen3-4B-Instruct-2507 (transformer denso de aproximadamente 5.120 millones de parametros segun los safetensors), la relevancia practica de este checkpoint es limitada: las metricas reportadas por el autor muestran `mean_rel_err` y `max_rel_err` iguales a infinito, `pass_5pct` de 0.0 y solo 3 bloques contabilizados frente a los 24 mencionados en la descripcion. La perplejidad, eso si, se mantiene practicamente identica a la del modelo base (1,27013 frente a 1,27008), lo que sugiere que los bloques sustituidos tienen un impacto minimo en la perplexity agregada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 5.123.178.051 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en safetensors; los bloques sustituidos se generaron a partir de payloads cuantizados a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte del transformer denso de Qwen3-4B-Instruct-2507, un modelo de aproximadamente 5.120 millones de parametros. Sobre esa base, el procedimiento descrito en la model card sustituye 24 bloques de pesos muestreados, de 256 valores float32 cada uno, por los valores decodificados a partir de payloads cuantizados a 4 bits emitidos por el modelo "F bit-writer". La materializacion se ejecuto con el script `competition/daytona_materialize.py` sobre una GPU RTX 4090 en Daytona, tomando como fuente las filas de `ab_f_v2_gemma4e2b_emitted.jsonl` del repositorio `Tonic/halo-ws-f-ab`. Todos los demas pesos son los originales del modelo base sin modificar.

No se describe un proceso de entrenamiento convencional (no hay datos de preentrenamiento, RLHF ni DPO especificos de este checkpoint), sino un proceso de reconstruccion en el espacio de pesos. La metrica reportada `ppl_base` de 1,27013 frente a `ppl_materialized` de 1,27008 indica que la perplejidad apenas cambia tras la sustitucion, y `sanity_generation_ok: true` confirma que el modelo sigue generando texto coherente. Sin embargo, las metricas de error relativo por bloque (`mean_rel_err`, `max_rel_err`) son infinitas y `pass_5pct` es 0.0, lo que indica que la reconstruccion de los bloques muestreados no alcanza el umbral del 5 % de error relativo en ningun caso.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas basicas, segun las capacidades del modelo base.
- Generacion de codigo, segun las capacidades del modelo base.
- Pipeline declarado `image-text-to-text`, aunque no se documenta ninguna torre de vision ni procesador multimodal en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre el espacio de pesos: el checkpoint sirve como artefacto reproducible para estudiar si un generador de bits puede reconstruir bloques de pesos de un modelo grande, comparando la perplejidad del modelo materializado con la del base.
- Validacion de pipelines de materializacion: permite comprobar que el script `competition/daytona_materialize.py` produce checkpoints cargables en transformers y con generacion funcional, gracias a `sanity_generation_ok: true`.
- Reproducibilidad de experimentos de competicion: al conservar intactos todos los pesos salvo los bloques muestreados, facilita aislar el efecto de la sustitucion sobre la perplexity y sobre tareas concretas.
- Estudio de robustez frente a perturbaciones de pesos: los bloques con error relativo infinito permiten analizar como afectan perturbaciones localizadas a la salida del modelo en dominios especificos.
- Base para experimentos de compresion extrema: los payloads a 4 bits de 256 valores por bloque son un caso de estudio para tecnicas de cuantizacion selectiva.
- Docencia y divulgacion: sirve para ilustrar de forma tangible que es un checkpoint de pesos y como se puede manipular a nivel de tensor sin reentrenar.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| n_blocks | 3 |
| mean_rel_err | Infinity |
| max_rel_err | Infinity |
| pass_5pct | 0.0 |
| ppl_base | 1,2701307980559038 |
| ppl_materialized | 1,2700823554101768 |
| sanity_generation_ok | true |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son internas del experimento de materializacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 5-6 GB; en 4 bits: aproximadamente 3-4 GB.
- GPU recomendadas para fp16: A100, H100, L40S o RTX 4090 (24 GB) para secuencias cortas.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 10,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| halo-ws-f-materialized-gemma4e2b | 5.123.178.051 | no disponible | apache-2.0 | Hugging Face (Tonic) |
| Qwen/Qwen3-4B-Instruct-2507 | aproximadamente 4.000 millones | no disponible | apache-2.0 | Hugging Face (Qwen) |
| Modelos de 4B de la familia Qwen3 | aproximadamente 4.000 millones | no disponible | apache-2.0 | Hugging Face |

La comparativa de rendimiento con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de error relativo de los bloques materializados son infinitas y `pass_5pct` es 0.0, lo que indica que la reconstruccion de pesos no es fiel en los bloques muestreados.
- Solo se contabilizan 3 bloques en las metricas, frente a los 24 mencionados en la descripcion, lo que genera una inconsistencia interna en la model card.
- El modelo es un artefacto de competicion, no un checkpoint validado para produccion; no hay evaluaciones de sesgo, alucinacion ni seguridad.
- Idiomas soportados no documentados; el comportamiento multilingue depende del modelo base y no ha sido verificado en este checkpoint.
- No se documentan capacidades multimodales reales pese al pipeline `image-text-to-text` declarado.
- La licencia apache-2.0 permite uso comercial, pero la ausencia de evaluaciones de calidad hace desaconsejable su uso en produccion sin validacion previa.
- El modelo base Qwen3-4B-Instruct-2507 puede imponer condiciones adicionales derivadas de su propia licencia y de sus datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-gemma4e2b
- Repositorio de origen de las filas emitidas: https://huggingface.co/Tonic/halo-ws-f-ab
- Demo y resultados de la competicion: https://huggingface.co/Tonic/halo-demo-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
