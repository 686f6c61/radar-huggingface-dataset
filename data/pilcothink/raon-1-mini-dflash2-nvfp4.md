# Pilcothink/Raon-1-mini-dflash2-nvfp4

## Resumen

Raon-1-mini-dflash2-nvfp4 es una cuantizacion comunitaria del modelo borrador (draft) DFlash2 de cinco capas que KRAFTON AI desarrollo como acompanante de su modelo objetivo Raon-1-mini. Lo publica Pilcothink bajo licencia Apache 2.0 y su funcion es servir como modelo de decodificacion especulativa junto al checkpoint objetivo `KRAFTON/Raon-1-mini-nvfp4`. No es un modelo de chat autonomo: es un componente de aceleracion de inferencia.

La innovacion principal es la cuantizacion NVFP4 en formato W4A4 (4 bits en pesos y activaciones) aplicada tanto al cuerpo del modelo borrador como a su cabeza de salida, realizada con NVIDIA Model Optimizer. El checkpoint contiene 36 proyecciones cuantizadas del cuerpo mas una cabeza de salida cuantizada, mientras que el selector de candidatos, las convoluciones y las normalizaciones conservan sus valores originales en precision completa.

Con 413.994.240 parametros reales y un repositorio de 1,0 GB, el modelo esta pensado para entornos con aceleracion Blackwell: DGX Spark y RTX 5090 aparecen como plataformas de referencia en la model card. Su relevancia actual radica en que combina decodificacion especulativa con cuantizacion de 4 bits en un stack de vLLM 0.34, logrando incrementos de throughput medidos de hasta +100,85% en decodificacion en RTX 5090 con 5 peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador DFlash2 de cinco capas (draft model para decodificacion especulativa), derivado de Qwen3 |
| Parametros totales | 413.994.240 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor configurado en el comando de servicio de referencia) |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos y activaciones a 4 bits); cabeza de salida tambien NVFP4; se menciona un `lm_head` MXFP8 en el checkpoint objetivo de KRAFTON |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index), etiquetado como 8-bit y `modelopt_fp4` |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de cinco capas, disenado para predecir varios tokens futuros que el modelo objetivo verifica despues. La model card indica que deriva de la familia Qwen3 (tag `qwen3`) y que incorpora un selector de candidatos, convoluciones y normalizaciones que no se cuantizan. La cuantizacion afecta a la proyeccion de caracteristicas objetivo (`fc`), las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) y la cabeza de salida (`lm_head`).

El proceso de calibracion se ejecuto en dos pasadas: la primera midio los rangos de entrada de las proyecciones del cuerpo; la segunda utilizo el cuerpo ya cuantizado para medir las entradas de la cabeza de salida. Los pesos de la cabeza provienen del `lm_head` MXFP8 del checkpoint objetivo NVFP4 de KRAFTON. No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo original ni sobre si hubo RLHF o DPO en el borrador; esos datos corresponden a la model card de KRAFTON, no incluida en la informacion proporcionada.

## Capacidades

- Decodificacion especulativa: genera tokens candidatos que el modelo objetivo `KRAFTON/Raon-1-mini-nvfp4` verifica y acepta o rechaza, acelerando la inferencia del modelo grande.
- Integracion con vLLM: se configura mediante `speculative_config.method` con valor `dflash` y `num_speculative_tokens` ajustable (4 en la receta de referencia).
- Muestreo probabilistico del borrador con rechazo por bloques (`draft_sample_method: probabilistic`, `rejection_sample_method: block`).
- Compatibilidad con el parser de razonamiento `raon_1` y el parser de tool calling `raon_1` del stack de servicio, aunque estas capacidades pertenecen al modelo objetivo, no al borrador.
- Soporte de plantilla de chat con `enable_thinking` y `truncate_history_thinking` en la configuracion de referencia.
- No es un modelo de generacion autonoma: no tiene capacidades propias de vision, audio ni agentes; su unica funcion es asistir al modelo objetivo.

## Casos de uso

- Aceleracion de servidores de inferencia con Raon-1-mini: desplegar este borrador junto al objetivo NVFP4 en vLLM 0.34 para reducir la latencia de decodificacion en produccion, con incrementos medidos de hasta +91,55% en contextos de 100K en DGX Spark.
- Despliegue en DGX Spark: usar la receta Docker publicada por Pilcothink para servir el par objetivo-borrador en un unico dispositivo, con throughput de decodificacion de 72,89 tok/s en peticiones individuales frente a 49,77 tok/s del DFlash2 original.
- Estaciones de trabajo con RTX 5090: aprovechar el backend B12X y la cuantizacion NVFP4 para servir el modelo en una GPU de consumo con `gpu-memory-utilization` de 0,6 y cache KV de 4 GB.
- Escenarios de alta concurrencia: con 50 peticiones concurrentes en DGX Spark, el borrador NVFP4 alcanza 256,33 tok/s de decodificacion agregada frente a 135,27 tok/s del DFlash2 original, adecuado para APIs con multiples usuarios.
- Investigacion en decodificacion especulativa: comparar el impacto de NVFP4 W4A4 frente a Marlin con 7 tokens borrador y 4 tokens borrador en terminos de tasa de aceptacion y throughput.
- Evaluacion de cuantizacion de modelos borrador: estudiar como afecta la cuantizacion de la cabeza de salida a la calidad de las propuestas, dado que la calibracion en dos pasadas es un caso poco documentado.
- Pipelines de CI/CD para validacion de cuantizaciones: usar el par de checkpoints como referencia reproducible en pruebas de regresion de rendimiento con vLLM.

## Benchmarks y rendimiento

La model card publica comparativas de throughput entre la configuracion DFlash2 original (Marlin, 7 tokens borrador) y NVFP4 Flash (B12X, 4 tokens borrador), ambas con el mismo objetivo Raon-1-mini NVFP4.

| Dispositivo | Carga | Decode | Prefill |
|---|---|---:|---:|
| DGX Spark | Peticion individual | +34,25% | +14,47% |
| DGX Spark | 10 peticiones concurrentes | +48,66% | -3,33% |
| DGX Spark | 50 peticiones concurrentes | +89,50% | +17,43% |
| DGX Spark | Peticion individual, contexto 100K | +91,55% | -5,71% |
| RTX 5090 | Peticion individual | +19,54% | +5,64% |
| RTX 5090 | 5 peticiones concurrentes | +100,85% | +404,39% |

Throughput medido en DGX Spark (original → NVFP4, tok/s, prompt de 2.048 tokens):

| Contexto | Tokens salida | Concurrentes | Decode | Prefill |
|---:|---:|---:|---|---|
| Default | 128 | 1 | 49,77 → 72,89 | 4.862,06 → 5.958,28 |
| Default | 1.024 | 1 | 51,26 → 67,58 | 5.250,20 → 5.859,84 |
| 1.024 | 128 | 1 | 51,93 → 71,18 | 5.889,72 → 6.654,76 |
| 1.024 | 1.024 | 1 | 56,26 → 70,20 | 5.936,91 → 6.492,97 |
| 4.096 | 128 | 1 | 52,33 → 69,92 | 6.293,96 → 7.230,28 |
| 4.096 | 1.024 | 1 | 49,84 → 66,14 | 6.256,57 → 7.249,53 |
| 1.024 | 256 | 10 | 117,56 → 174,76 | 5.994,12 → 5.794,68 |
| 1.024 | 256 | 50 | 135,27 → 256,33 | 4.727,37 → 5.551,19 |
| 100.000 | 512 | 1 | 26,40 → 50,57 | no disponible (dato truncado) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un borrador y su calidad se mide por tasa de aceptacion, no por tareas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,0 GB en safetensors; en inferencia se suma el objetivo Raon-1-mini NVFP4 y la cache KV. La receta de referencia reserva 4 GB para cache KV (`kv-cache-memory-bytes 4000000000`) y usa `gpu-memory-utilization` de 0,6.
- GPU de referencia: DGX Spark y RTX 5090, ambas con soporte de NVFP4 y arquitectura Blackwell (`CUTE_DSL_ARCH=sm_120a` en la receta de RTX 5090).
- Cabe en GPU de consumo: si, la RTX 5090 aparece como plataforma validada; no se documenta soporte para generaciones anteriores sin NVFP4.
- Despliegue: vLLM 0.34.0 con imagenes Docker de Pilcothink (`pilcothink/vllm_pc:raon-1-mini` para PC y receta especifica para DGX Spark). Backend lineal y MoE `b12x`, atencion `B12X_MLA`, `kv-cache-dtype fp8_e4m3`, `max-model-len 32768`, `max-num-seqs 5`, `max-num-batched-tokens 2048`.
- Latencia y throughput: decodificacion de 72,89 tok/s en DGX Spark con peticion individual y 256,33 tok/s agregados con 50 peticiones concurrentes; en RTX 5090 con 5 concurrentes el incremento de decode es de +100,85%.
- No se documenta soporte para llama.cpp, Ollama ni TGI; el checkpoint esta atado al stack vLLM con backend B12X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pilcothink/Raon-1-mini-dflash2-nvfp4 | 413.994.240 | 32.768 | NVFP4 W4A4 | Apache 2.0 | Hugging Face, 56 descargas |
| KRAFTON/Raon-1-mini-dflash2 (original) | no disponible | no disponible | Marlin, 7 tokens borrador | no disponible | Hugging Face |
| KRAFTON/Raon-1-mini-nvfp4 (objetivo) | no disponible | no disponible | NVFP4, `lm_head` MXFP8 | no disponible | Hugging Face |

La comparativa se limita a los checkpoints citados en la informacion proporcionada; no se dispone de datos de otros borradores de decodificacion especulativa comparables (por ejemplo, EAGLE o Medusa) en este contexto.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el checkpoint objetivo `KRAFTON/Raon-1-mini-nvfp4` y el stack vLLM 0.34 con backend B12X; no funciona de forma aislada.
- Dependencia de hardware Blackwell: la cuantizacion NVFP4 y el backend B12X estan validados en DGX Spark y RTX 5090; no se documenta compatibilidad con GPUs Ampere o Hopper.
- La cuantizacion W4A4 puede degradar la tasa de aceptacion de tokens borrador frente al original en Marlin; la model card no publica metricas de tasa de aceptacion ni de calidad, solo throughput.
- La calibracion en dos pasadas y el uso de un `lm_head` MXFP8 procedente de otro checkpoint introducen una dependencia cruzada entre repositorios que puede complicar la reproducibilidad.
- Los datos de benchmarks de la model card estan parcialmente truncados (fila de contexto 100K en prefill) y no cubren calidad linguistica ni multilingue.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo objetivo; estos deben consultarse en la model card de KRAFTON.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el objetivo de KRAFTON pueden tener condiciones adicionales no verificadas en la informacion disponible.
- El tag `8-bit` y `modelopt_fp4` conviven con la descripcion W4A4; conviene verificar la configuracion exacta de cuantizacion antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Pilcothink/Raon-1-mini-dflash2-nvfp4
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini-dflash2
- Checkpoint objetivo NVFP4: https://huggingface.co/KRAFTON/Raon-1-mini-nvfp4
- Receta de servicio para DGX Spark: https://github.com/gpdev-Pilcothink/DGX_Spark_vllm_Dockerfile/tree/main/0.34/Raon1-mini
- Licencia: https://huggingface.co/Pilcothink/Raon-1-mini-dflash2-nvfp4/blob/main/LICENSE
