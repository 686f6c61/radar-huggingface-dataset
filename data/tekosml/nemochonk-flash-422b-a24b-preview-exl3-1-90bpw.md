# tekosML/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.90bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview-EXL3-1.90bpw es una cuantización nativa en formato ExLlamaV3 (EXL3 v2.1) del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, un transformer MoE de la familia Mistral 5 con 422.000 millones de parámetros totales y 24.000 millones activos por token. La cuantización la publica el usuario tekosML y reduce el peso en disco a 111,134 GiB en 14 shards, con una tasa media de 1,9028 bits por peso (bpw) en las capas MoE enrutadas, lo que permite que el modelo quepa en una única DGX Spark con aproximadamente 107,5 GiB residentes.

El interés técnico de esta ficha es doble: por un lado, es un ejemplo de cuantización extrema (por debajo de 2 bpw) sobre un MoE de gran escala sin colapsar las capas críticas, que se mantienen en 6,0 bpw o en BF16/FP32; por otro lado, documenta una asignación de bits por capa guiada por telemetría de enrutamiento (entropía e HHI), con dos configuraciones distintas de (K_up, K_down) según la capa. El modelo base no tiene ficha de pipeline, licencia ni idiomas declarados en el repositorio, y la información disponible procede casi exclusivamente de la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Mistral 5, layout Megatron nativo) |
| Parametros totales | 422B (según nombre del modelo base) |
| Parametros activos | 24B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 v2.1 (`mul1`), 1,90 bpw medio en MoE enrutado; 3,0 bpw en expertos enrutados MTP; 6,0 bpw en atención, FFN densas, expertos compartidos y proyecciones latentes; BF16/FP32 en embeddings, torre de visión, routers, normas y conexiones residuales anchas |
| Idiomas soportados | no disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (según LICENSE.md del modelo base) |
| Formato de pesos | safetensors EXL3 (`*.trellis`, `*.suh`, `*.svh`, `*.mul1`), 14 shards, 111,134 GiB en disco |
| Libreria | exllamav3 |
| Tamaño del repo | 119,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Mistral 5 con 422B parámetros totales y 24B activos. La model card del cuantizador describe 36 capas MoE en el tronco, 40 bloques de atención GDP, 12 bloques de Sparse MQA con indexadores DSA, 4 FFN densas, 36 expertos compartidos, proyecciones latentes y una cabeza MTP (multi-token prediction) de profundidad 3 con 512 expertos enrutados. Se preservan routers y `router_biases` en precisión completa, así como las conexiones residuales anchas, las normas y los parámetros `w_decay`, `w_beta`, `conv1d` y `decay.*` de los bloques GDP y `weights_proj` de DSA.

La cuantización se realizó con `exl3-next` v2.1, que combina una descomposición Gauss-Newton Schur-Kronecker con ReLU² acotada en 2D (`ldlq_2hess`), un GPTAQ consistente con el prior, un refit cruzado de Hessian (`w2`) y una calibración RTAQ mixta de dominio Tekken v15 en proporción 80/20 con 4K de contexto, sobre 192 × 4096 = 786.432 tokens. La asignación de bits por capa se resolvió a partir de telemetría de entropía de enrutamiento e HHI en Pass-0 sobre las 36 capas MoE: 22 capas usan (K_up, K_down) = (2, 2) a 2,000 bpw y 14 capas usan (1,5, 2) a 1,750 bpw. No hay información sobre datos de entrenamiento del modelo base, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento autoregresivo en un MoE de 24B activos.
- Capacidad de visión: la torre de visión se preserva en BF16 en disco y se ejecuta en NVFP4 en la variante HyperFlare para DGX Spark.
- Multi-token prediction (MTP) de profundidad 3 con 512 expertos enrutados, orientada a decodificación especulativa.
- Atención GDP y Sparse MQA con indexadores DSA, lo que sugiere soporte de atención dispersa y contexto largo (longitud exacta no disponible).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en una DGX Spark: el checkpoint EXL3 de 111,134 GiB en disco y unos 107,5 GiB residentes con HyperFlare (embedding en FP8 y visión en NVFP4, sin swap) permiten servir un MoE de 422B/24B activos en un único nodo de escritorio con 128 GB de memoria unificada.
- Despliegue con ExLlamaV3: al usar tensores `mul1` estándar de EXL3 y el layout Megatron nativo de Mistral 5 (`params.json`, `tekken.json`, `tokenizer.json`, índice de safetensors), el modelo se carga directamente en exllamav3 sin conversión adicional.
- Evaluación de cuantización extrema en MoE: sirve como referencia para estudiar el impacto de bajar de 2 bpw en capas enrutadas manteniendo routers, normas y conexiones residuales en precisión completa.
- Prototipado de decodificación especulativa: la cabeza MTP de profundidad 3 con 512 expertos enrutados a 3,0 bpw está pensada para acelerar la generación mediante predicción multi-token.
- Investigación sobre asignación de bits guiada por telemetría: la división en 22 capas a 2,000 bpw y 14 capas a 1,750 bpw según entropía e HHI de enrutamiento es un caso reproducible para validar políticas de cuantización por capa.
- Servicio de visión en local: la torre de visión preservada en BF16 (o NVFP4 en HyperFlare) permite tareas de comprensión de imagen en el mismo nodo que el modelo de lenguaje, sin un servidor separado.
- Benchmarking de atención dispersa: los 40 bloques GDP, 12 bloques Sparse MQA y los indexadores DSA permiten evaluar el rendimiento de atención dispersa en contexto largo frente a implementaciones densas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 111,134 GiB en disco (14 shards); aproximadamente 107,5 GiB residentes en la configuración HyperFlare 1× DGX Spark con embedding en FP8, visión en NVFP4 y 0 B de swap.
- GPU recomendadas: DGX Spark (objetivo explícito del cuantizador, con 128 GB de memoria unificada). No hay datos para A100, H100 u otras GPU.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 con 24 GB, etc.); el tamaño residente supera ampliamente cualquier VRAM consumer.
- Opciones de despliegue: ExLlamaV3 (librería declarada, formato EXL3 `mul1`). No hay información sobre vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-EXL3-1.90bpw (este) | 422B totales / 24B activos | no disponible | EXL3 1,90 bpw medio | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 0 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | BF16 (base) | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Otras cuantizaciones EXL3 del mismo base | 422B totales / 24B activos | no disponible | EXL3 con otros bpw | Mistral 5 Ecosystem Open-Weight License | no disponible |

No hay datos de benchmarks ni de modelos comparables de otros fabricantes en la información proporcionada, por lo que no se puede establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Cuantización de 1,90 bpw: la tasa es extremadamente baja en las capas MoE enrutadas (1,750–2,000 bpw), lo que puede degradar la calidad frente al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen la pérdida.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación.
- Licencia: sigue la Mistral 5 Ecosystem Open-Weight License del modelo base; hay que revisar el `LICENSE.md` incluido para conocer las restricciones de uso comercial, que no se detallan en la información disponible.
- Idiomas y contexto no declarados: no se puede confirmar el soporte multilingüe ni la longitud de contexto efectiva.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados.
- Dependencia de ExLlamaV3: el formato EXL3 `mul1` no es portable a otros motores de inferencia sin conversión.
- Hardware: el despliegue práctico requiere una DGX Spark o un nodo con al menos ~108 GiB de memoria; no es viable en GPU de consumo.
- Fecha de creación del repositorio: 2026-12-18, según los metadatos de Hugging Face.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/tekosML/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.90bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
