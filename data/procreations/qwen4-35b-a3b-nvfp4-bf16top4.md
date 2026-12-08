# ProCreations/Qwen4-35B-A3B-NVFP4-BF16Top4

## Resumen

Qwen4-35B-A3B-NVFP4-BF16Top4 es una cuantizacion mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario ProCreations. El modelo base es un transformer de tipo MoE (mixture of experts) con 41.469 millones de parametros totales y 3.000 millones de parametros activos por token (de ahi el sufijo A3B), disenado para tareas de razonamiento, codigo y agentes. Esta version cuantizada reduce el peso en VRAM de los 72,7 GB del BF16 original a 31,0 GB, manteniendo una fidelidad muy alta respecto al modelo de referencia.

La innovacion principal de esta ficha es el uso de cuantizacion NVFP4 (FP4 de 4 bits con escalas FP8) en 36 de las 40 capas MoE, mientras que las 4 capas mas sensibles (0, 2, 7 y 15) se conservan en BF16 sin perdida. La seleccion de capas se basa en un barrido de sensibilidad KLD capa por capa sobre el modelo completo. El resultado es una reduccion del 8,3% en KLD de coding agentico y del 12,7% en KLD de coding respecto a otras cuantizaciones NVFP4 publicadas del mismo modelo base.

El modelo es relevante porque permite desplegar un MoE de 41.000 millones de parametros en GPUs Blackwell con 32 GB o mas de VRAM, manteniendo una calidad cercana al BF16 en tareas de codigo y agentes. Incluye pesos MTP (multi-token prediction) en BF16 y una tabla PLE (probabilistic lookup embedding) de n-gramas en FP8 que se mantiene en disco o RAM de host, lo que reduce aun mas la presion sobre la VRAM. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion QSA y MTP |
| Parametros totales | 41.469.122.416 |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, block_size=16) en 36 capas MoE; BF16 en 4 capas MoE (0, 2, 7, 15); MTP en BF16; PLE en FP8-E4M3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mixed-precision, ModelOpt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 40 capas, de las cuales las capas 0, 2, 7 y 15 son las mas sensibles a la cuantizacion segun el barrido KLD realizado por el autor. La arquitectura incorpora atencion QSA (probablemente una variante de atencion con sesgo de consulta o query-side attention) en las capas tempranas, y utiliza prediccion multi-token (MTP) como cabeza auxiliar de decodificacion especulativa. El modelo tambien emplea una tabla PLE (probabilistic lookup embedding) de n-gramas en FP8 que actua como memoria externa de contexto.

El proceso de cuantizacion utiliza ModelOpt con `local_hessian` y `fp8_scale_sweep=True` para las 36 capas NVFP4, con escalas de entrada por capa calibradas en BF16 (`input_scale = amax / 2688`). Las 4 capas criticas se mantienen en BF16 integro. Los pesos MTP se conservan en BF16 sin perdida, y la tabla PLE se distribuye en 128 shards FP8-E4M3 con `weight_scale` de forma `(1,)`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del modelo base Qwen4-35B-A3B.
- Generacion de codigo y tareas de coding agentico, con KLD de 0,02677 frente al BF16 de referencia.
- Razonamiento matematico, con KLD de 0,02387 en el conjunto de evaluacion del autor.
- Manejo de contexto largo: el benchmark LongCtx 8K reporta KLD de 0,01896.
- Soporte de tool calling y function calling (heredado del modelo base, no verificado en esta cuantizacion).
- Capacidades de agente y razonamiento multi-paso (agentic coding evaluado via KLD).
- Prediccion multi-token (MTP) para decodificacion especulativa, con pesos en BF16.
- Tabla PLE de n-gramas en FP8 para memoria externa de contexto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de agentes de coding en produccion: el modelo mantiene un KLD de coding agentico de 0,02677, un 8,3% inferior a otras cuantizaciones NVFP4, lo que lo hace adecuado para pipelines de generacion y revision de codigo donde la fidelidad al BF16 es critica.
- Servidores de inferencia en GPUs Blackwell con 32 GB: al ocupar 31,0 GB de VRAM en pesos, cabe en una sola B200 o en GPUs consumer de 32 GB (RTX 5090), permitiendo servir un MoE de 41.000 millones de parametros en una unica GPU.
- Razonamiento matematico asistido: con KLD de 0,02387 en el conjunto de matematicas, es util para tutoria automatica y resolucion de problemas paso a paso.
- Procesamiento de contexto largo (8K tokens): el KLD de 0,01896 en LongCtx 8K lo hace apto para analisis de documentos extensos y resumen de conversaciones multi-turno.
- Backend de agentes con tool calling: la arquitectura MoE con 3.000 millones de parametros activos reduce el coste computacional por token, adecuado para agentes que realizan muchas llamadas a herramientas.
- Investigacion en cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de mantener capas sensibles en BF16 dentro de un esquema NVFP4, con datos KLD por dominio publicados.
- Despliegue en vLLM o SGLang: el autor indica compatibilidad con ambos motores, lo que facilita su integracion en infraestructuras existentes de serving.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre kernels reales de SGLang en Blackwell B200. KLD menor es mejor; Acc mayor es mejor.

| Checkpoint | Formato | Pesos VRAM | Agentic KLD | Coding KLD | Math KLD | General KLD | LongCtx 8K KLD | Media 4 dominios | Acc 48 prompts | Long. token vs BF16 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16 ref) | BF16 | 72,7 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B-FP8 (oficial) | FP8 | 39,7 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk NVFP4 | NVFP4 W4A4 | 26,4 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| ProCreations NVFP4 | NVFP4 W4A4 | 26,4 GB | 0,02797 | 0,02855 | 0,02324 | 0,07763 | 0,01948 | 0,03935 | 58,33% (28/48) | 0,997x |
| **ProCreations NVFP4-BF16Top4** | **NVFP4 + 4 capas BF16** | **31,0 GB** | **0,02677** | **0,02710** | **0,02387** | **0,07598** | **0,01896** | **0,03843** | **56,25% (27/48)** | **1,063x** |
| ProCreations NVFP4-W4A8 | W4A8 NVFP4_FP8 | 26,4 GB | 0,01865 | 0,01902 | 0,01552 | 0,06633 | 0,01284 | 0,02988 | 52,08% (25/48) | 0,782x |
| ProCreations EXL3 3,05bpw | EXL3 | 17,3 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| ProCreations EXL3 4,5bpw | EXL3 | 23,3 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087x |
| ProCreations EXL3 5,05bpw | EXL3 | 25,4 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) | 1,026x |
| ProCreations EXL3 6,05bpw | EXL3 | 29,4 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas KLD y de exactitud de prompt del autor, no comparables directamente con benchmarks academicos.

## Requisitos de hardware

- VRAM para inferencia: 31,0 GB (28,9 GiB) para los pesos en GPU, mas 20,5 GB (19,1 GiB) de tabla PLE FP8 en disco o RAM de host. Total del repo: 51,5 GB.
- GPU recomendadas: Blackwell B200 (usada en los benchmarks del autor), y cualquier GPU con 32 GB o mas de VRAM para los pesos. La tabla PLE puede residir en RAM de host.
- GPU consumer: cabe en RTX 5090 (32 GB) y en GPUs profesionales con 32 GB o mas. En GPUs de 24 GB no cabe sin offload adicional.
- Opciones de despliegue: SGLang y vLLM (indicados por el autor como compatibles con ModelOpt NVFP4). No se menciona soporte de llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor reporta una longitud de token de 1,063x respecto al BF16, lo que sugiere una ligera sobrecarga en la generacion.

## Comparativa con modelos similares

Comparacion con otras cuantizaciones del mismo modelo base Qwen4-35B-A3B, todas con licencia Apache 2.0 y pesos safetensors.

| Modelo | Parametros | Formato | Pesos VRAM | Agentic KLD | Coding KLD | Acc 48 prompts |
|---|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16) | 41,5B | BF16 | 72,7 GB | 0,00000 | 0,00000 | 60,42% |
| Qwen4-35B-A3B-FP8 (oficial) | 41,5B | FP8 | 39,7 GB | 0,01487 | 0,01617 | 58,33% |
| RadixArk NVFP4 | 41,5B | NVFP4 W4A4 | 26,4 GB | 0,02920 | 0,03105 | 58,33% |
| **Esta ficha (NVFP4-BF16Top4)** | **41,5B** | **NVFP4 + 4 capas BF16** | **31,0 GB** | **0,02677** | **0,02710** | **56,25%** |
| ProCreations EXL3 4,5bpw | 41,5B | EXL3 | 23,3 GB | 0,01220 | 0,01355 | 64,58% |

No se dispone de comparacion con modelos de otros fabricantes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La exactitud de prompt (48 prompts) es del 56,25% (27/48), inferior al BF16 (60,42%) y a otras cuantizaciones EXL3 de mayor bitrate, lo que indica una degradacion medible en tareas de respuesta exacta.
- El KLD general (0,07598) sigue siendo alto en comparacion con el FP8 oficial (0,04396) y con EXL3 4,5bpw (0,05079), lo que sugiere perdida de fidelidad en dominios generales.
- La longitud de token es 1,063x respecto al BF16, ligeramente superior a otras cuantizaciones NVFP4, lo que puede afectar al throughput en produccion.
- Requiere GPU Blackwell o con soporte de NVFP4 para aprovechar el formato; en hardware sin soporte nativo puede no funcionar o degradarse.
- La tabla PLE FP8 necesita 20,5 GB adicionales en disco o RAM de host, lo que complica el despliegue en entornos con memoria limitada.
- Sesgos conocidos: no disponibles en la informacion proporcionada. Al heredar del modelo base, puede presentar los sesgos de Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el KLD elevado en dominio general sugiere mayor desviacion respecto al BF16.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue de esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- El checkpoint tiene 75 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-04) sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-BF16Top4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion NVFP4 del mismo autor: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- Cuantizacion W4A8 del mismo autor: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-W4A8
- Cuantizacion EXL3 3,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Cuantizacion EXL3 4,5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Cuantizacion EXL3 5,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Cuantizacion EXL3 6,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- Cuantizacion NVFP4 de referencia (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
