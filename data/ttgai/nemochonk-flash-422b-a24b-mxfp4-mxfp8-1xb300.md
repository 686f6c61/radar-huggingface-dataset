# TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300

## Resumen

NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300 es un derivado cuantizado y podado del modelo multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por TTGAI. Su objetivo es conseguir que un modelo MoE de 422.000 millones de parametros totales (24.000 millones activos) quepa en una unica GPU NVIDIA B300 de 288 GB, manteniendo el uso de los Tensor Cores FP4 y FP8 nativos de la arquitectura Blackwell sin kernels personalizados ni descompresion software.

El checkpoint reduce la huella de pesos de 240,52 GiB a 196,05 GiB mediante tres tecnicas combinadas: poda de anchura de neuronas muertas en 16 capas MoE tempranas (ReLU² con esparsidad natural), cuantizacion MXFP8 de las lineales densas y una gestion de KV cache extensible que deja 54,96 GiB para cache en contexto de 262.000 tokens. El modelo conserva vision multimodal (Pixtral), razonamiento nativo en tres niveles (low/high/max), tool calling, contexto de hasta 1M de tokens y Multi-Token Prediction con k=3.

Es relevante porque demuestra que un modelo de esta escala puede servirse en un solo acelerador con concurrencia verificada (22 flujos simultaneos a 262K tokens) y velocidades de decodificacion de 127-136 tok/s en modo single-stream, lo que cambia el calculo economico del despliegue de modelos frontera open-weight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 52 bloques (40 capas Gated DeltaNet, 12 capas Sparse MQA con KV cache FP8), 36 capas MoE latentes ReLU² con 512 expertos enrutados, encoder de vision Pixtral de 3,1 GiB y drafter MTP k=3 de 6,1 GiB |
| Parametros totales | 422B (aproximado por el nombre del checkpoint; no se detalla el desglose exacto) |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) verificado; 262.144 tokens con concurrencia de 22 flujos |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (lineales densas: atencion, expertos compartidos, FFN densas, proyecciones latentes y mtp_linear); BF16 para embeddings, lm_head, gates de router, proyecciones de indexer, w_beta/w_decay, normas y torre de vision Pixtral |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight (categoria "other" en Hugging Face) |
| Formato de pesos | Safetensors cuantizados (MXFP4/MXFP8), pensados para vLLM |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de 52 bloques que combina 40 capas Gated DeltaNet (mecanismo de atencion lineal) con 12 capas Sparse MQA que usan KV cache en FP8, mas 36 capas MoE con activacion ReLU² y 512 expertos enrutados por capa. Se anaden un encoder de vision Pixtral de 3,1 GiB y un drafter Multi-Token Prediction de k=3 que ocupa 6,1 GiB. El checkpoint original pesa 240,52 GiB: 200,81 GiB corresponden a expertos enrutados en MXFP4 y 39,71 GiB a componentes densos, vision, embeddings y MTP en BF16.

Este derivado de TTGAI no reentrena el modelo: aplica tres optimizaciones de inferencia sobre el checkpoint base fijado en el commit 418b84aa0a1f4c912fe220f544f515a44b259389. Primero, poda de anchura de neuronas muertas en 16 capas MoE tempranas (L05-L40), donde entre 1.000 y 5.300 de los 7.168 neuronas intermedias por experto tienen magnitudes casi nulas; las 20 capas MoE tardias (L42-L86) y la capa MoE del drafter MTP quedan intactas a 512 x 7168. Segundo, cuantizacion MXFP8 de 409 lineales densas elegibles mediante el kernel FlashInferCutedslMxfp8LinearKernel sobre SM103a. Tercero, presupuesto de CUDA graphs dimensionado para decodificacion y KV cache extensible. No se dispone de informacion sobre datos de entrenamiento del modelo base, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en tres niveles nativos: low, high y max (etiquetas think gestionadas por el propio modelo).
- Comprension de imagenes y texto (pipeline image-text-to-text): el encoder Pixtral permanece en BF16 y se ejecuta integramente en la misma GPU.
- Generacion de codigo y matematicas como capacidades heredadas del modelo base (no se publican benchmarks especificos en la informacion disponible).
- Tool calling y function calling nativos.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 1M de tokens con KV cache FP8 en las capas Sparse MQA.
- Multi-Token Prediction con k=3 para acelerar la decodificacion (precision de aceptacion medida entre 42% y 45% en c=1 y 73% en contexto de 1M).
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo soporta 22 flujos simultaneos de 262K tokens en una sola B300, lo que permite mantener historiales extensos de conversacion y documentos de referencia sin fragmentar el contexto.
- Analisis de documentos extensos y multimodal: con 1M de tokens verificados a 187,49 tok/s, es adecuado para procesar informes, contratos o expedientes completos que incluyan imagenes o graficos junto a texto.
- Agentes autonomos con tool calling: el soporte nativo de function calling y razonamiento multi-paso permite construir pipelines de agentes que consulten APIs, ejecuten calculos y encadenen decisiones.
- Generacion y revision de codigo en pipelines de CI/CD: el modelo puede integrarse mediante vLLM como servicio interno para revision de pull requests, generacion de tests o explicacion de errores, aprovechando el contexto largo para incluir el repositorio relevante.
- Asistente de investigacion con razonamiento profundo: el modo de razonamiento max permite tareas de sintesis, comparacion de hipotesis y analisis de literatura tecnica con trazas de pensamiento mas extensas.
- Despliegue en infraestructura de una sola GPU: organizaciones con una B300 pueden servir un modelo de 422B con concurrencia de 40 a 100 usuarios (39-40 tok/s mediana a c=40; 27-29 tok/s a c=100) sin necesidad de paralelismo tensor.
- Procesamiento batch de imagenes y texto: el pipeline image-text-to-text permite clasificacion, extraccion de informacion estructurada o descripcion de imagenes en volumen con un unico nodo.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de eficiencia y calidad del derivado cuantizado frente al modelo base, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.), que no se han publicado en la informacion disponible.

| Metrica | Modelo base (240,52 GiB, 2x B300) | Este checkpoint (196,05 GiB, 1x B300) |
|---|---|---|
| Huella de pesos en GPU (incl. MTP k=3) | 240,52 GiB | 196,05 GiB (-44,5 GiB) |
| KV cache disponible a 262K contexto | No cabe en 1 tarjeta con KV de servicio | 68,59 GiB disponibles; 54,96 GiB extendida (5,79M tokens) |
| Concurrencia maxima a 262.144 tokens | No disponible | 22,08x (22 flujos simultaneos verificados) |
| Contexto de 1M tokens (1.048.576) | No disponible | Verificado: 187,49 tok/s, 5,92x KV, 73,0% precision MTP, 0 OOM |
| Calidad frente a profesor 8xH200 en precision completa | Linea base | +0,46% PPL agregada, 0,0095 KL, 99,26% Top-1 |
| Decodificacion c=1 | No disponible | 127,7-136,2 tok/s (42-45% precision MTP k=3) |
| Decodificacion c=40 concurrentes | No disponible | 39,1-40,1 tok/s mediana; 26,2-29,9 tok/s peor usuario |
| Decodificacion c=100 / c=108 | No disponible | 28,2-29,4 / 27,2-27,3 tok/s mediana (1.320 tok/s agregados) |

## Requisitos de hardware

- VRAM: 196,05 GiB de pesos en una unica NVIDIA B300 SXM6 AC de 288 GB, mas 54,96 GiB de KV cache extendida en la configuracion verificada.
- GPU recomendada: NVIDIA B300 (Blackwell, SM103a) de 288 GB; imprescindible para ejecutar los kernels MXFP4 y MXFP8 nativos (FlashInferCuteDSLMxfp4Experts w4a8 y FlashInferCutedslMxfp8LinearKernel).
- No cabe en GPUs de consumo (RTX 4090, 5090, etc.) ni en H100/H200: el checkpoint esta disenado para una B300 unica y no se documentan variantes para otras arquitecturas.
- Opciones de despliegue: vLLM con configuracion recomendada `--max-num-seqs=128 --max-num-batched-tokens=8192 --compilation-config='{"max_cudagraph_capture_size":512}'` y sin fijar `--gpu-memory-utilization` para permitir el dimensionado extensible de la KV cache. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 127,7-136,2 tok/s en c=1; 39,1-40,1 tok/s mediana a c=40; 28,2-29,4 tok/s mediana a c=100 (1.320 tok/s agregados); 187,49 tok/s en contexto de 1M tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300 (este) | 422B totales / 24B activos | 1M | 1x NVIDIA B300 (288 GB) | mistral-5-ecosystem-open-weight | Derivado podado y cuantizado; 196,05 GiB de pesos |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | 1M (segun modelo base) | 2x NVIDIA B300 (240,52 GiB de pesos) | mistral-5-ecosystem-open-weight | Checkpoint original sin poda ni cuantizacion MXFP8 |
| Modelos comparables de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se proporcionan alternativas en la informacion disponible |

## Limitaciones y advertencias

- La poda de neuronas muertas en 16 capas MoE tempranas reduce la anchura hasta un 25% en algunos casos (L16, L12); aunque la evaluacion reporta solo +0,46% de PPL agregada frente al profesor, puede degradar tareas especificas no cubiertas por esa medicion.
- El checkpoint solo funciona en hardware Blackwell (B300/SM103a) con kernels FlashInfer especificos; no es portable a H100, H200 ni GPUs de consumo sin recompilar o reconvertir pesos.
- La licencia mistral-5-ecosystem-open-weight es de tipo "other": es necesario revisar LICENSE.md para conocer las restricciones de uso comercial antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base o del derivado.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran escala; no se publican tasas de alucinacion ni evaluaciones de fidelidad.
- El modelo base esta en estado Preview, por lo que su comportamiento puede cambiar en versiones posteriores.
- La cuantizacion MXFP8 de lineales densas y MXFP4 de expertos introduce error numerico; la evaluacion KL de 0,0095 y 99,26% Top-1 indica una degradacion pequena pero no nula.
- El soporte de contexto de 1M tokens se verifico con 187,49 tok/s, pero el rendimiento degrada con la longitud de contexto y la concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face del modelo
- Otros enlaces (papers, blogs, repositorios, demos): no disponible en la informacion proporcionada
