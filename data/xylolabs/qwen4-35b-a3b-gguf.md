# Xylolabs/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Qwen (Alibaba), preparada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer hibrido de atencion lineal y atencion dispersa (sparse attention) con arquitectura MoE (Mixture of Experts), disenado para inferencia eficiente en secuencias largas con una ventana de contexto nativa de 1.000.000 de tokens. Segun los metadatos del Hub, los pesos completos suman 20.480.458.752 parametros, lo que sugiere que el sufijo "35B-A3B" de la nomenclatura no coincide con el conteo real de parametros almacenados en el repositorio cuantizado.

El repositorio ofrece 17 niveles de cuantizacion GGUF (desde Q8_0 de 59,89 GB hasta IQ1_S de 21,27 GB), junto con sidecars opcionales: proyectores de vision (`mmproj` en BF16 y Q8_0), borradores MTP para decodificacion especulativa (`mtp` en BF16, Q8_0 y Q4_K_M), tablas de engramas (`ple`) para offload en CPU e `imatrix`. El pipeline declarado es image-text-to-text, por lo que el modelo soporta entrada multimodal de imagen y texto.

Es relevante ahora porque permite ejecutar un modelo de la familia Qwen4 con capacidades agenticas y de contexto extremadamente largo en hardware de consumo (12-16 GB de VRAM mas 32 GB de RAM mediante offload de las tablas de engramas), algo impracticable con los pesos BF16 originales. La licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion lineal + atencion dispersa, MoE con n-gram embeddings (engramas) |
| Parametros totales | 20.480.458.752 (metadatos del Hub); la nomenclatura del modelo indica 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura "A3B"; no confirmado en los metadatos) |
| Longitud de contexto | 1.000.000 tokens (nativa, segun la model card del modelo base) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecars mmproj, MTP drafter, PLE e imatrix |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal con atencion dispersa, lo que reduce el footprint de la cache KV y acelera la inferencia en secuencias largas, habilitando una ventana de contexto nativa de 1.000.000 de tokens. Incorpora n-gram embeddings (engramas, referidos en el repositorio como `--ple` / `per_layer_token_embd`) que mejoran la calidad del modelo sin incrementar el coste computacional ni la memoria del acelerador. La nomenclatura "A3B" indica un diseno MoE con aproximadamente 3.000 millones de parametros activos por token.

La model card del modelo base menciona que Qwen4 se desarrollo con tecnicas de entrenamiento orientadas a capacidades agenticas de largo horizonte, incluyendo flujos de trabajo de trabajo intelectual, y que la serie open se construye sobre la misma arquitectura y tecnicas que el modelo insignia Qwen4-Max. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO. El repositorio cuantizado incluye un borrador MTP (Multi-Token Prediction) para decodificacion especulativa con llama.cpp, lo que acelera la generacion mediante `--spec-type draft-mtp`.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, orientado a tareas agenticas.
- Entrada multimodal image-text-to-text mediante los proyectores `mmproj` (BF16 o Q8_0).
- Soporte de contexto extremadamente largo: hasta 1.000.000 de tokens nativos gracias a la atencion hibrida.
- Decodificacion especulativa mediante sidecars MTP (`mtp-BF16`, `mtp-Q8_0`, `mtp-Q4_K_M`).
- Inferencia eficiente en memoria mediante tablas de engramas (`ple`) con offload a CPU.
- Compatibilidad con el ecosistema llama.cpp (`llama-cli`, `llama-server`) y, para los pesos originales, con Transformers, vLLM, SGLang y TokenSpeed.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible; la model card del modelo base menciona "official built-in tools" en el servicio Qwen Cloud.

## Casos de uso

- Despliegue local de un asistente agentico en estacion de trabajo: con `24GB/32GB-VRAM-FULL` o `24GB/32GB-VRAM-Q8E` se ejecuta el modelo sin offload o con offload minimo, adecuado para agentes multi-paso que mantienen estado durante sesiones largas.
- Analisis de documentos extensos: la ventana de 1.000.000 de tokens permite procesar libros completos, expedientes o bases de codigo enteras sin troceado, con una cache KV reducida gracias a la atencion lineal.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y baja latencia gracias a la decodificacion especulativa MTP y a los 3B parametros activos del MoE.
- Procesamiento de imagenes con texto asociado: el pipeline image-text-to-text y los proyectores `mmproj` permiten extraer informacion de capturas, diagramas o documentos escaneados en flujos de automatizacion.
- Generacion de codigo asistida en IDE: el modelo puede servir como backend local de llama-server para autocompletado y refactorizacion, integrandose en pipelines de desarrollo sin enviar codigo a la nube.
- Investigacion en entornos con recursos limitados: las cuantizaciones IQ2/IQ1 (21-27 GB) permiten experimentar con el modelo en GPUs de 24 GB o incluso configuraciones VRAM+RAM de 12-16 GB, a costa de mayor degradacion KL.
- Servicio de inferencia self-hosted con vLLM o SGLang usando los pesos originales BF16 del modelo base, para cargas de produccion que requieran maxima fidelidad.

## Benchmarks y rendimiento

La model card del repositorio cuantizado publica metricas de fidelidad frente a BF16 medidas en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto retenido:

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 (2 partes) | 59,89 GB | 0,028744 | 0,013705 | 0,030294 | 94,05% |
| Q6_K (2 partes) | 51,75 GB | 0,031585 | 0,013721 | 0,032931 | 93,73% |
| Q5_K_M | 42,37 GB | 0,034533 | 0,018050 | 0,039316 | 93,39% |
| Q4_K_M | 35,17 GB | 0,045978 | 0,024647 | 0,058253 | 91,85% |
| Q4_K_S | 34,00 GB | 0,051783 | 0,025724 | 0,063460 | 91,49% |
| IQ4_NL | 32,96 GB | 0,053540 | 0,027098 | 0,066892 | 91,07% |
| IQ4_XS | 31,95 GB | 0,060692 | 0,032506 | 0,075309 | 91,17% |
| Q3_K_M | 30,85 GB | 0,068516 | 0,033526 | 0,082097 | 90,22% |
| IQ3_S | 29,77 GB | 0,080187 | 0,038845 | 0,097043 | 89,48% |
| IQ3_XXS | 28,70 GB | 0,094902 | 0,041497 | 0,111441 | 89,01% |
| Q2_K | 27,65 GB | 0,117958 | 0,053734 | 0,139842 | 87,29% |
| IQ2_M | 26,58 GB | 0,134092 | 0,064952 | 0,161943 | 86,28% |
| IQ2_S | 25,52 GB | 0,160142 | 0,076956 | 0,186577 | 85,14% |
| IQ2_XS | 24,45 GB | 0,198857 | 0,092359 | 0,219902 | 83,70% |
| IQ2_XXS | 23,40 GB | 0,244090 | 0,117616 | 0,279945 | 81,63% |
| IQ1_M | 22,32 GB | 0,298541 | 0,151069 | 0,350763 | 79,54% |
| IQ1_S | 21,27 GB | 0,372381 | 0,189064 | 0,413606 | 77,12% |

Las cuantizaciones por debajo de 4,5 bpw (marcadas con asterisco en la model card) estan destinadas a entornos con memoria limitada. Las 17 variantes superan 7/7 prompts; top-1 corresponde al split retenido. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- 12-16 GB de VRAM + 32 GB de RAM: ejecuta `12GB/16GB-VRAM-Q8E` con las tablas de engramas en CPU (`-ot per_layer_token_embd=CPU`).
- 24-32 GB de VRAM: ejecuta `24GB/32GB-VRAM-FULL` sin offload o `24GB/32GB-VRAM-Q8E`.
- 48 GB de VRAM: ejecuta `Q4_K_M` (35,17 GB).
- 80 GB o mas de VRAM, o 128 GB+ de memoria unificada: ejecuta `Q8_0` (59,89 GB).
- GPUs recomendadas: la model card cita NVIDIA H200 para las mediciones; por tamano, encajan A100 80GB, H100 y configuraciones de 48 GB para Q4_K_M. En consumer, una RTX 4090 (24 GB) ejecutaria las variantes `24GB-VRAM` con offload; GPUs de 16 GB y 32 GB de RAM del sistema usarian las variantes `12GB/16GB-VRAM-Q8E`.
- Opciones de despliegue: llama.cpp b12969 o superior (`llama-cli`, `llama-server`), con soporte de `--jinja`, `--spec-type draft-mtp` para decodificacion especulativa y `--mmproj` para vision. Los pesos originales del modelo base son compatibles con Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; la model card menciona Qwen4-Max como modelo insignia de la misma familia y Qwen3.8-Flash-Next como generacion anterior, pero sin cifras de rendimiento que permitan una comparativa cuantitativa. La comparativa con alternativas de otros desarrolladores queda como no disponible.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bpw (IQ2, IQ1 y Q2_K) degradan notablemente la fidelidad: IQ1_S alcanza 0,372 de KL en WikiText-2 y 77,12% de top-1, frente a 0,029 y 94,05% de Q8_0. No son recomendables para tareas sensibles a la precision.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingue concreto sin evaluacion propia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es un modelo de pesos abiertos de Qwen; conviene revisar los terminos del modelo base por si anaden condiciones adicionales no reflejadas en el repositorio cuantizado.
- El conteo de parametros de los metadatos (20.480.458.752) no coincide con la nomenclatura "35B-A3B"; verificar la configuracion real antes de dimensionar infraestructura.
- El repositorio ocupa 806,2 GB por incluir todas las cuantizaciones y sidecars; descargar solo la variante necesaria.
- Requiere llama.cpp b12969 o superior; versiones anteriores no soportaran las tablas de engramas ni la decodificacion especulativa MTP.
- El offload de engramas a CPU (`-ot per_layer_token_embd=CPU`) reduce el uso de VRAM pero incrementa la latencia; validar el impacto en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Repositorio de herramientas de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del repositorio: BENCHMARKS.md (en el repositorio de Hugging Face)
- CSV de precision por tamano: accuracy-by-size.csv (en el repositorio de Hugging Face)
