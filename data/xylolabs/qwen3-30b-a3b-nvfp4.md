# Xylolabs/Qwen3-30B-A3B-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-NVFP4 es una version cuantizada del modelo Qwen/Qwen3-30B-A3B (arquitectura MoE de 30.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del modelo base). La cuantizacion utiliza el formato NVFP4 (FP4 de NVIDIA) con el metodo OBS/GPTQ a traves de NVIDIA ModelOpt, generando pesos etiquetados como `W4A16_NVFP4`. El resultado ocupa 18,09 GB en cuatro shards, lo que permite servir el modelo con un uso de memoria notablemente inferior al del base en BF16.

El modelo base es un MoE de Qwen3 disenado para generacion de texto conversacional y razonamiento, con soporte nativo de tool calling y modo de razonamiento extendido (el base lo implementa mediante etiquetas think). Esta variante mantiene intactos en BF16 los 48 routers MoE (`mlp.gate`), los embeddings, las normalizaciones y el `lm_head`, y solo cuantiza a FP4 las 192 capas de atencion y las 18.432 lineales expertas.

Su relevancia actual radica en que reduce el peso del modelo a 18,1 GB con una degradacion medida de 0,0313 de divergencia KL media frente a BF16 y un 93,50 % de acuerdo top-1, lo que hace viable el despliegue en GPUs unicas de 24-32 GB o en plataformas como NVIDIA DGX Spark ejecutando vLLM con la cuantizacion `modelopt_fp4`. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_moe`), 48 capas MoE, 192 lineales de atencion y 18.432 lineales de expertos |
| Parametros totales | 30B segun nomenclatura del base (dentro de Qwen3-30B-A3B); recuento exacto no disponible |
| Parametros activos | 3B segun nomenclatura del base (dentro de Qwen3-30B-A3B); recuento exacto no disponible |
| Longitud de contexto | 32.768 tokens hasta donde puede arrancarse con `--max-model-len 32768`; maximo nativo del base no verificado |
| Tipos de cuantizacion | NVFP4 (`W4A16_NVFP4`, FP4) con ModelOpt + OBS/GPTQ; routers, embeddings, norms y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 18,09 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a `qwen3_moe`: un transformer con expertos mezclados en las 48 capas del decodificador. Cada capa expone 192 lineales de atencion y 18.432 lineales de expertos, todos cuantizados a FP4. Los 48 routers (`mlp.gate`) se mantienen en BF16 al igual que las embeddings, las normalizaciones y el `lm_head`, lo cual reduce el riesgo de perdida de senal de enrutamiento y de colapso de los expertos en tareas generativas. Los pesos provienen del checkpoint Qwen/Qwen3-30B-A3B con hash `ad44e777bcd1`. El modelo usa el esquema de cuantizacion `modelopt_fp4`, compatible con vLLM 0.35.0rc1.dev1031 y NVIDIA ModelOpt.

La cuantizacion se aplica con OBS/GPTQ, un metodo post-entrenamiento de segundo orden basado en la hessiana y la diagonal de sensibilidad. El 22-12-2026 se reemplazaron los pesos para que las capas que vLLM fusiona compartan una unica escala, eliminando discrepancias de escala al servir el modelo. La evaluacion de fidelidad publicada mide divergencia KL y top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas reservadas de 512 tokens, obteniendo KL medios de 0,03297 / 0,03133 / 0,02961 y un KL medio global de 0,03130 con top-1 del 93,50 %.

No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; dichos detalles pertenecen al base y no estan recogidos en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y razonamiento, heredadas del base Qwen/Qwen3-30B-A3B.
- Soporte de tool calling y function calling segun las capacidades del base (no verificado en la card de esta cuantizacion).
- Soporte de agentes y razonamiento multi-paso, con modo de razonamiento extendido; el base implementa dicho modo mediante etiquetas think.
- Capacidades multilingues: no disponibles en la informacion de esta cuantizacion.
- Capacidad de servir contexto de hasta 32.768 tokens con vLLM `--max-model-len 32768`.
- Compatible con el esquema de cuantizacion `modelopt_fp4` de vLLM, que usa escalas globales del peso.
- Vision, audio o multimodal: no disponibles.

## Casos de uso

- Servicio de chat conversacional en produccion con una GPU de 24-32 GB: el modelo cabe en 18,1 GB de pesos, por lo que puede servirse con vLLM `modelopt_fp4` en un solo dispositivo, reduciendo el coste de infraestructura frente a la version BF16.
- Razonamiento multi-paso y agentes en produccion: el base soporta tool calling y reasoning extendido, y la cuantizacion FP4 permite mantener latencia baja al no tener que descargar expertos desde multiples GPUs.
- Despliegue en plataformas con memoria compartida CPU-GPU, como NVIDIA DGX Spark, donde la configuracion recomendada es `--max-model-len 32768 --gpu-memory-utilization 0.8`.
- Pipelines de analisis de documentos largos con ventana de hasta 32.768 tokens: util para resumen jerarquico, extraccion de campos o QA sobre informes extensos en una sola pasada.
- Asistentes de codigo autocontenidos: al no cuantizar routers, embeddings ni `lm_head`, mantiene la estabilidad de generacion necesaria en tareas de autocompletado y generacion de parches, siempre que la perdida de precision FP4 no afecte a su uso (no hay benchmark HumanEval publicado).
- Evaluacion comparativa de cuantizaciones: la card publica KL y top-1 frente a BF16 en WikiText-2, chat y conjuntos reservados, lo que la hace útil como referencia para decidir entre NVFP4, FP8 y BF16 en una arquitectura de servicio dada.
- Backend de generacion de texto de bajo coste en entornos de desarrollo y prototipado: con 18,1 GB en 4 shards y soporte de vLLM, es adecuado para clusters con GPUs A100/H100/L40S en configuracion single-GPU.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,09 GB | 0,03297 | 0,03133 | 0,02961 | 0,03130 | 93,50 % | 7/7 (BF16 7/7) |

| Motor y modelo | Escalado | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| NVFP4 Xylolabs en NVIDIA DGX Spark | solo pesos | 12,8 | 10,2 |
| BF16 en NVIDIA DGX Spark | - | 12,5 | 10,1 |

Las metricas de calidad se calculan con las escalas de peso que aplica vLLM sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas de held-out de 512 tokens. No se han publicado resultados de benchmarks de tareas agente, codigo o matematicas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para los pesos: 18,09 GB en FP4 (4 shards).
- VRAM total en inferencia: no disponible un numero exacto; la configuracion de referencia en NVIDIA DGX Spark emplea `--gpu-memory-utilization 0.8`, lo que sugiere un margen de memoria para KV cache y buffers de ejecucion.
- GPU recomendadas: NVIDIA DGX Spark (entorno probado en la card); para GPUs con memoria dedicada, las tarjetas que soportan NVFP4 de forma nativa (Boletines de NVIDIA, p. ej. H100/H200, L40S, B200 y GPU de la serie RTX 50) son las candidatas naturales para `modelopt_fp4`; la lista completa no esta verificada en la card.
- GPU consumer: no hay confirmacion en la card de que quepa en RTX 4090 (24 GB) o similares; con 18,1 GB de pesos mas KV cache y overhead de ejecucion es probable que requiera al menos 24 GB, pero no se ha probado de forma documentada.
- Opciones de despliegue: vLLM 0.35.0rc1.dev1031 con `--quantization modelopt_fp4` (comando de referencia documentado). No se mencionan llama.cpp, Ollama ni TGI; NVFP4 requiere kernels compatibles con cuantizacion `modelopt_fp4`, por lo que el motor esperado es vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-NVFP4 | 30B totales / 3B activos (nombres del base) | 32.768 (config de arranque) | NVFP4, safetensors, 18,09 GB | Apache 2.0 | Cuantizacion FP4 via ModelOpt/GPTQ |
| Qwen/Qwen3-30B-A3B | 30B totales / 3B activos (nombres del base) | no disponible en la informacion | BF16 safetensors | Apache 2.0 | Modelo base; punto de referencia para las metricas KL y top-1 |
| Otras cuantizaciones del mismo base (FP8, AWQ, GPTQ) | mismas segun base | segun base | segun cuantizacion | Apache 2.0 | No documentadas en la informacion |

No se han proporcionado datos de otros modelos distintos del base; la comparativa se limita a la version cuantizada y su modelo de origen.

## Limitaciones y advertencias

- La precision FP4 supone una perdida de calidad medible: KL medio de 0,03130 y 93,50 % de acuerdo top-1 frente a BF16. En tareas de codigo o matematicas de precision, el impacto real no esta documentado.
- Los routers, embeddings, norm y `lm_head` permanecen en BF16; no es una cuantizacion FP4 integral, por lo que el ahorro maximo depende del modelo base y no de esta variante.
- La cuantizacion esta ligada al esquema `modelopt_fp4` de vLLM; puede no ser portable a otros motores o formatos sin una conversion adicional.
- El 22-12-2026 se reemplazaron los pesos para compartir escala entre capas fusionadas por vLLM; versiones descargadas antes de esa fecha pueden presentar discrepancias de escala al servirse.
- No se documentan sesgos ni cobertura de idiomas en esta variante; dicha informacion debe consultarse en la card del modelo base Qwen/Qwen3-30B-A3B.
- Riesgo de alucinacion no evaluado en la card de esta cuantizacion.
- El contexto maximo del modelo base no esta verificado; la configuracion documentada usa 32.768 tokens.
- Licencia Apache 2.0: permite uso comercial, pero obliga a mantener avisos de licencia y atribucion, incluyendo el aviso de NVIDIA ModelOpt y Qwen.
- El uso de NVFP4 depende de GPU con soporte nativo; no hay verificacion de ejecucion en hardware consumer o no-NVIDIA.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-30b-a3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion de Xylolabs (logotipos y assets referenciados): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/blob/main/BENCHMARKS.md
- CSV de exactitud por tamano: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/blob/main/accuracy-by-size.csv
- Grafico de KL medio por tamano: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafico de top-1 por tamano: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/resolve/main/accuracy-top1-dark.png
