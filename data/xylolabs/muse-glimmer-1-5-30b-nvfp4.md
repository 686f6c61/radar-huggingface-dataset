# Xylolabs/Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-NVFP4 es una cuantizacion de precision mixta en formato NVFP4 del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs y cuantizado por Xylolabs (Jiyong Youn, hletrd). El modelo base es un transformer causal denso de aproximadamente 29,6B de parametros con un encoder de percepcion dedicado, disenado para flujos de trabajo agenticos y de programacion con enfasis en despliegue local eficiente.

La cuantizacion usa formato ModelOpt con tamano de bloque 16: las capas MLP de texto emplean W4A4 NVFP4, mientras que las capas de atencion y salida usan W4A16 NVFP4. El embedding y el encoder de vision se mantienen en BF16 porque vLLM no puede cargarlos en el layout de 4 y 8 bits del archivo NVFP4 original de Meta. El resultado ocupa 21,45 GB, lo que permite servirlo en una GPU de 32 GB para contexto de 32K tokens.

Es relevante ahora porque reduce el huella de memoria de un modelo de 30B con soporte multimodal a un rango apto para hardware local de gama alta (DGX Spark, GPUs de 32 GB) manteniendo una divergencia KL media del 0,037 (W4A16) y un 93,2% de acuerdo top-1 con respecto a BF16 en las ventanas evaluadas. El modelo base soporta contexto de mas de 1 millon de tokens, aunque la configuracion NVFP4 recomienda 32K por memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (vision) |
| Parametros totales | ~29,6B (incluye encoder de vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens en el modelo base; 32K recomendado en la configuracion NVFP4 |
| Tipos de cuantizacion | NVFP4 W4A4 (MLP de texto), W4A16 (atencion y salida), BF16 (embedding y encoder de vision); formato ModelOpt, block size 16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos upstream); checkpoints y cards cuantizados Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc. |
| Formato de pesos | safetensors (ModelOpt, 8-bit en tags del repo) |

Otros datos de arquitectura del modelo base: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, sliding window de 2048, atencion con compuerta (gated attention), 32 cabezas Q y 2 cabezas KV (GQA ratio 16:1).

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con encoder de percepcion dedicado para entradas de imagen y video. Emplea un patron de atencion hibrido [Local, Local, Local, Global] con ventana deslizante de 2048 tokens y atencion con compuerta, lo que reduce el coste de la atencion global en contextos largos. La relacion GQA es 16:1 (32 cabezas Q, 2 cabezas KV). El modelo fue entrenado con extension de contexto para soportar 1M+ tokens, y segun la model card del modelo base incorpora destilacion con conciencia de cuantizacion (quantization-aware distillation) y decodificacion especulativa para acelerar la inferencia local.

En cuanto a la cuantizacion realizada por Xylolabs: se genero con ModelOpt usando tamano de bloque 16, asignando W4A4 NVFP4 a las capas MLP de texto y W4A16 NVFP4 a atencion y salida. El embedding y el encoder de vision quedan en BF16 por incompatibilidad de vLLM con el layout de 4/8 bits del archivo NVFP4 original de Meta. El 2026-12-22 se publicaron nuevos pesos con el embedding y el encoder de vision en BF16 y una unica escala compartida en las capas que vLLM fusiona. No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Capacidades de programacion y tareas agenticas multi-paso (el modelo base esta optimizado para coding y workflows agenticos).
- Soporte multimodal nativo de imagen y video (pipeline image-text-to-text).
- Soporte de tool calling y function calling, con parsers dedicados en vLLM (`--tool-call-parser muse_glimmer`, `--enable-auto-tool-choice`).
- Razonamiento con parser dedicado (`--reasoning-parser muse_glimmer`), basado en etiquetas think.
- Manejo de contexto largo en el modelo base (1M+ tokens soportados; 32K recomendado en NVFP4).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con gestion de imagenes (capturas, documentos) gracias al encoder de percepcion y al soporte conversacional multimodal del modelo.
- Generacion y refactorizacion de codigo en produccion: el modelo base esta optimizado para coding y expone tool calling con parser dedicado, integrable en pipelines de desarrollo y revision.
- Agentes de automatizacion de tareas multi-paso: la combinacion de tool calling, razonamiento con etiquetas think y ventanas locales de 2048 con atencion global permite trazas agenticas concisas con coste controlado.
- Analisis de documentos e imagenes en local: el pipeline image-text-to-text permite procesar capturas, fotos y diagramas en hardware de 32 GB sin salida a la nube.
- Asistente de programacion en IDE local: el tamano de 21,45 GB y el soporte en vLLM permiten desplegar un copiloto de 30B en una GPU de 32 GB con cuantizacion NVFP4.
- Procesamiento de contexto largo offline: el modelo base soporta 1M+ tokens, util para resumenes de repositorios extensos o analisis de logs, siempre que el despliegue se amplie mas alla de los 32K recomendados.
- Evaluacion e investigacion de cuantizacion: sirve como referencia reproducible de comparativa NVFP4 frente a BF16 con datos de KL y perplexity publicados por el autor.

## Benchmarks y rendimiento

Los benchmarks publicados son metricas de fidelidad de cuantizacion frente a BF16 en vLLM, sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas held-out de 512 tokens:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21,45 GB | 0,02527 | 0,05781 | 0,02778 | 0,03695 | 93,20% |
| Xylolabs NVFP4 (W4A4) | 21,45 GB | 0,05326 | 0,09120 | 0,05533 | 0,06659 | 90,39% |

Perplexity servida en vLLM sobre NVIDIA DGX Spark:

| Configuracion | WikiText-2 perplexity | Held-out perplexity |
|---|---:|---:|
| Xylolabs NVFP4 (pesos y activaciones redondeados) | 10,4 | 12,0 |
| BF16 | 10,1 | 11,7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Los pesos ocupan 21,4 GB; la cache para un contexto de 32K anade 0,8 GB; los buffers de vLLM se suman aparte, por lo que se recomienda planificar con una GPU de 32 GB.
- El comando de referencia del autor esta validado en una NVIDIA DGX Spark (memoria compartida CPU/GPU); en GPU dedicada se puede omitir `--gpu-memory-utilization 0.8`.
- GPU recomendadas: no se listan especificamente en la documentacion; por capacidad de VRAM (32 GB o mas) quedarian dentro de ese rango las de gama alta con al menos 32 GB, y no cabe en GPUs consumer de 24 GB (RTX 4090) en esta configuracion sin reducir contexto o usar otras cuantizaciones.
- Opciones de despliegue: vLLM 0.35.0rc1.dev1031 con `--quantization modelopt`; llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el modelo base menciona decodificacion especulativa y destilacion con conciencia de cuantizacion para acelerar inferencia local, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / motor | Estado |
|---|---|---|---|---|---|---|
| Xylolabs Muse-Glimmer-1.5-30B-NVFP4 | ~29,6B denso | 1M+ (base); 32K recomendado en esta version | NVFP4 W4A4/W4A16 + BF16 | Apache-2.0 (upstream); checksum Xylolabs | safetensors / vLLM (modelopt) | Datos publicados |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~29,6B denso | 1M+ | BF16 | Apache-2.0 | safetensors / guia temporal | Modelo base, referencia en KL/perplexity |
| Otras cuantizaciones NVFP4 de Muse-Glimmer 1.5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos de modelos comparables de otros fabricantes en la informacion disponible; la comparativa se limita al modelo base BF16 que sirve de referencia del autor.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce degradacion medible: perplexity 10,4 frente a 10,1 en WikiText-2 y 12,0 frente a 11,7 en held-out; el acuerdo top-1 con BF16 es del 93,2% (W4A16) y 90,4% (W4A4).
- La variante W4A16 conserva mas fidelidad que W4A4 (mean KL 0,037 frente a 0,067); conviene elegir segun tolerancia a deriva en produccion.
- El embedding y el encoder de vision se mantienen en BF16 por limitacion de vLLM; no es una cuantizacion pura NVFP4 y el repo ocupa 21,5 GB.
- La configuracion validada recomienda 32K de contexto, muy inferior al 1M+ del modelo base; usos de contexto largo requieren mas VRAM y configuracion distinta.
- El modelo base tiene soporte imaging y video, pero no se documenta la calidad multimodal tras cuantizacion ni se publican benchmarks especificos de vision.
- Sesgos conocidos: no disponible. Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia Apache-2.0 en pesos upstream, pero los checkpoints y cards cuantizados incluyen Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc., y existe un USAGE_POLICY.md adicional que conviene revisar antes de uso comercial.
- El despliegue requiere vLLM >= 0.35.0rc1.dev1031 con soporte ModelOpt y parsers `muse_glimmer`; el soporte nativo del modelo base aun no estaba en motores upstream segun la guia temporal de meta-models.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base en Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de miniaturas/activos de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4/blob/main/accuracy-by-size.csv
- Grafica de KL media: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4/resolve/main/accuracy-top1-dark.png
- Politica de uso: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4/blob/main/USAGE_POLICY.md
- Licencia: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4/blob/main/LICENSE
- Paper referenciado en tags (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado en tags (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
