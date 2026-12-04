# ws6lou/Qwen4-35B-A3B-NVFP4-Flare

## Resumen

`ws6lou/Qwen4-35B-A3B-NVFP4-Flare` es una cuantizacion NVFP4 del modelo Qwen4-35B-A3B, desarrollada por el usuario ws6lou mediante una herramienta automatizada denominada quant-factory. El modelo base es un transformer de tipo mixture-of-experts (MoE) de Qwen, con 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce de la nomenclatura A3B. La cuantizacion emplea el formato NVFP4 para los expertos enrutados y mantiene en BF16 el resto de modulos criticos (atencion, expertos compartidos, embeddings, cabecera y router), buscando preservar la fidelidad numerica.

El objetivo de esta ficha es evaluar una version comprimida pensada para ejecutarse integramente en una GPU consumer de 32 GB (identificada como "32GB_5090" en la model card). El autor reporta un peso total en VRAM de 25,95 GiB, incluyendo pesos, un drafter de decodificacion especulativa, graficas CUDA y cache KV en FP8 E4M3 a 131.072 tokens de contexto. La verificacion de calidad se realiza mediante divergencia KL forward contra la referencia BF16, con un valor medio de 0,02407 nats y una insignia GOLD.

La relevancia de este artefacto radica en que demuestra un flujo de cuantizacion con verificacion KLD y benchmarks emparejados frente a BF16, algo poco habitual en publicaciones de cuantizaciones comunitarias. Incluye ademas pruebas de compatibilidad con arneses de agente (Claude, Codex, OpenCode) y protocolos wire de OpenAI y Anthropic. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (full attention + linear attention) y modulo MTP; vision encoder integrado |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens verificados con cache KV FP8; hasta 524.288 tokens en configuracion maxima ("squeezed") |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, group size 16 con escalas CSF), FP8 E4M3 (KV cache y embedding ngram), BF16 (resto de modulos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | flare_nvfp4 (Hyperflare/Flare); tambien se mencionan variantes exl3 y gguf_dynamic en las mediciones |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con atencion hibrida: combina capas de atencion completa con capas de atencion lineal, lo que reduce el coste de contexto largo. Incorpora un modulo MTP (multi-token prediction) y un encoder de vision, ademas de un mecanismo de embedding ngram (ple_ngram) que el autor almacena en NVMe SSD por su tamano. La cuantizacion preserva en BF16 los modulos sensibles: atencion completa, atencion lineal, expertos compartidos, proyecciones densas, embeddings, cabecera, router, normas y encoder de vision; solo los expertos enrutados se almacenan en NVFP4.

El proceso de cuantizacion usa calibracion `local_hessian` con 2.048 muestras de 8.192 tokens y enrutamiento MoE natural. El autor reporta verificacion KLD de vocabulario completo sobre una particion de calibracion congelada y disjunta, con cinco arranques independientes y una desviacion estandar de 0,000548 nats, superando la puerta de aceptacion (< 0,06). No se detallan los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (`thinking`) segun los parsers recomendados `qwen4`.
- Generacion de codigo y uso de terminal: el benchmark Terminal-Bench 2.1 se evalua en sandbox `runsc`, lo que sugiere capacidad para tareas de agente en linea de comandos.
- Tool calling / function calling verificado en los protocolos wire `openai_chat`, `openai_responses` y `anthropic_messages`.
- Compatibilidad con arneses de agente: Claude, Codex, OpenCode, omp, pi y agy, todos con estado PASS en las pruebas del autor.
- Capacidades multimodales: incluye `vision_encoder` en BF16, por lo que el modelo base soporta entrada de imagenes.
- Razonamiento matematico (GSM8K) y cientifico (GPQA Diamond) evaluados con degradacion minima frente a BF16.
- Capacidad de contexto largo: AA-LCR a 32k y ajuste verificado hasta 524.288 tokens en la configuracion de 32 GB.
- Decodificacion especulativa mediante un drafter de 2,212 GiB incluido en el paquete.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de terminal y automatizacion DevOps: el modelo supera Terminal-Bench 2.1 con un 70 % en la version cuantizada, y su compatibilidad con sandbox `runsc` y parsers `qwen4` permite integrarlo en pipelines de CI/CD para tareas de shell, edicion de ficheros y diagnostico de errores.
- Asistente de codigo en IDE o CLI: con tool calling verificado en `openai_chat` y `openai_responses`, puede conectarse a herramientas como Codex u OpenCode para generar parches, ejecutar tests y consultar documentacion.
- Analisis de documentos largos: la ventana de 131.072 tokens con cache KV FP8 y el resultado de AA-LCR (72,4 %) lo hacen adecuado para resumir contratos, informes o bases de codigo extensas en una sola pasada.
- Atencion al cliente multi-turno: el contexto largo y el soporte de protocolo `anthropic_messages` permiten desplegar agentes conversacionales con historial extenso y llamadas a herramientas de CRM.
- Razonamiento cientifico asistido: GPQA Diamond al 67,9 % en cuantizado lo situa como candidato para triaje de preguntas tecnicas y generacion de hipotesis en dominios de fisica, quimica y biologia.
- Procesamiento de imagenes y documentos escaneados: el vision encoder en BF16 permite tareas de extraccion de informacion de capturas, diagramas o formularios dentro de flujos de agente.
- Inferencia local en estacion de trabajo: con 25,95 GiB totales cabe en una GPU de 32 GB, lo que habilita prototipado y evaluacion sin depender de la nube.

## Benchmarks y rendimiento

Resultados emparejados BF16 frente a cuantizado, con cache KV FP8 E4M3, reportados por el autor:

| Benchmark | Subset | BF16 referencia | Cuantizado | Delta |
|---|---|---:|---:|---:|
| Terminal-Bench 2.1 | tb21_fast20 | 75,00 % | 70,00 % | -5,00 % |
| GSM8K | 200-det | 94,50 % | 94,00 % | -0,50 % |
| IFBench | full | 81,20 % | 80,50 % | -0,70 % |
| GPQA Diamond | full | 68,40 % | 67,90 % | -0,50 % |
| AA-LCR | long-ctx-32k | 73,10 % | 72,40 % | -0,70 % |

Metricas de fidelidad de la cuantizacion:

| Formato | KV cache | KLD medio (nats) | KLD mediana | P95 KLD | Top-1 agree | PPL BF16 -> Quant | VRAM (GiB) |
|---|---|---:|---:|---:|---:|---|---:|
| flare_nvfp4 | fp8_e4m3 | 0,02407 | 0,02360 | 0,02983 | 78,91 % | 14,355 -> 15,309 | 25,95 |
| flare_nvfp4 | nvfp4 | 0,04474 | 0,04388 | 0,05530 | 74,22 % | 14,355 -> 15,859 | 25,60 |
| exl3 | fp8_e4m3 | 0,03108 | 0,03043 | 0,03852 | 77,34 % | 14,355 -> 15,501 | 28,54 |
| gguf_dynamic | fp8_e4m3 | 0,03108 | 0,03043 | 0,03852 | 77,34 % | 14,355 -> 15,501 | 22,48 |

## Requisitos de hardware

- VRAM estimada: 25,95 GiB en configuracion completa (pesos 20,145 GiB + drafter especulativo 2,212 GiB + graficas CUDA 1,43 GiB + cache KV y estado recurrente). Con cache KV NVFP4 baja a 25,60 GiB.
- GPU objetivo: una GPU consumer de 32 GB (identificada como "32GB_5090" en la model card). Cabe en RTX 5090 de 32 GB; no cabe en GPUs de 24 GB sin reducir contexto o prescindir del drafter.
- Ajuste de contexto verificado: 128k PASS, 256k PASS, 512k PASS (maximo 524.288 tokens); 1M NO.
- Despliegue: Hyperflare (`flare`) mediante `ignition export`; tambien se generan variantes ExLlamaV3 (EXL3) y llama.cpp (GGUF dinamico) segun las mediciones del autor.
- Parsers recomendados en servidor: `--tool-call-parser qwen4` y `--reasoning-parser qwen4`, con sandbox `runsc`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion proporcionada solo permite comparar variantes de cuantizacion del mismo modelo base, no modelos distintos:

| Variante | Formato | VRAM (GiB) | KLD medio | PPL | Licencia |
|---|---|---:|---:|---:|---|
| Este modelo | flare_nvfp4, KV fp8_e4m3 | 25,95 | 0,02407 | 15,309 | Apache 2.0 |
| Este modelo | flare_nvfp4, KV nvfp4 | 25,60 | 0,04474 | 15,859 | Apache 2.0 |
| Variante EXL3 | exl3, KV fp8_e4m3 | 28,54 | 0,03108 | 15,501 | Apache 2.0 |
| Variante GGUF | gguf_dynamic, KV fp8_e4m3 | 22,48 | 0,03108 | 15,501 | Apache 2.0 |

Comparativa con modelos de otros desarrolladores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce degradacion medible: KLD medio de 0,02407 nats y caida de Top-1 agreement al 78,91 % frente a BF16; la perplexity sube de 14,355 a 15,309.
- Terminal-Bench 2.1 pierde 5 puntos porcentuales (75 % a 70 %), la mayor degradacion entre los benchmarks reportados; conviene validar tareas de agente antes de produccion.
- El modelo no cabe en GPUs de 24 GB con la configuracion completa; requiere 32 GB o recortar contexto, drafter o precision de cache KV.
- El contexto maximo verificado es 524.288 tokens; 1M no es viable en el objetivo de 32 GB.
- El embedding ngram se almacena en NVMe SSD, lo que introduce dependencia de almacenamiento local rapido y puede afectar a la latencia en el primer acceso.
- Los benchmarks son autoinformados por el autor de la cuantizacion y no han sido replicados de forma independiente en la informacion disponible.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B y de los componentes de vision.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ws6lou/Qwen4-35B-A3B-NVFP4-Flare
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio o documentacion de quant-factory: no disponible
- Paper o blog tecnico: no disponible
- Demo: no disponible
