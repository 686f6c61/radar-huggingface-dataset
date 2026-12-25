# Xylolabs/EXAONE-4.5-33B-GGUF

## Resumen

EXAONE-4.5-33B-GGUF es la version cuantizada en formato GGUF del modelo multimodal EXAONE 4.5 33B, desarrollado originalmente por LG AI Research y convertido por Xylolabs mediante cuantizacion con imatrix. El modelo base es el primer modelo de vision-lenguaje de pesos abiertos de LG AI Research, e integra un codificador visual de 1,29B de parametros sobre la arquitectura de EXAONE 4.0, alcanzando un total de 33B de parametros (31,7B de lenguaje y 1,29B de vision).

Este repositorio resuelve el problema de desplegar un modelo multimodal de 33B en hardware local: ofrece cuantizaciones desde Q8_0 (35,14 GB) hasta Q3_K_M (16,08 GB), junto con un proyector visual `mmproj` en Q8_0 (1,38 GB), permitiendo ejecucion via `llama.cpp` o `llama-mtmd-cli` en GPUs de consumo y estaciones de trabajo. Es relevante porque combina una ventana de contexto de 262.144 tokens con atencion hibrida (sliding window de 4096 + atencion global sin RoPE), capacidades de comprension de documentos y razonamiento contextual en coreano, y una licencia restringida a uso de investigacion y educativo.

La arquitectura es un transformer causal con atencion hibrida y un cabezal de prediccion multi-token (MTP), lo que permite decodificacion especulativa nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion hibrida (3 capas de sliding window + 1 global), Norm reordenada, MTP layer y codificador visual con GQA y RoPE 2D |
| Parametros totales | 33.063.614.784 (31,7B lenguaje + 1,29B vision) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (sliding window de 4.096) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M (imatrix) |
| Idiomas soportados | No disponible (el modelo base destaca en coreano e ingles) |
| Licencia | EXAONE AI Model License Agreement 1.2 - NC (uso de investigacion y educativo) |
| Formato de pesos | GGUF (safetensors en el modelo base), mas mmproj Q8_0 |

## Arquitectura y entrenamiento

El modelo base emplea 64 capas principales mas 1 capa MTP, dimension oculta de 5.120, tamano intermedio de 27.392 y vocabulario de 153.600 tokens. La atencion sigue un patron hibrido de 16 repeticiones de (3 capas de sliding window de 4.096 tokens + 1 capa de atencion global), con 40 cabezas de query y 8 de KV de dimension 128. Las capas globales usan NoPE (sin Rotary Positional Embedding), lo que habilita extrapolacion de contexto sin reentrenar posiciones. Aplica normalizacion despues de atencion y MLP, antes de la conexion residual. El codificador visual usa Grouped Query Attention y RoPE 2D para embeddings de vision.

La model card de la cuantizacion no detalla el corpus de entrenamiento, numero de tokens, ni si hubo RLHF, DPO u otras etapas de alineamiento; esos datos corresponden al informe tecnico del modelo base (arXiv:2604.08644). La innovacion destacable es la inclusion de una capa MTP que permite decodificacion especulativa, y la combinacion de sliding window con capas globales NoPE para contexto largo. Las cuantizaciones se generaron con imatrix y se evaluaron en una NVIDIA DGX Spark (GB10) con llama.cpp b13270 y `-ngl 99`, midiendo divergencia KL frente a BF16.

## Capacidades

- Generacion de texto conversacional y razonamiento en contextos largos de hasta 262.144 tokens.
- Comprension de imagen y texto (image-text-to-text) mediante el codificador visual de 1,29B y el proyector `mmproj` en Q8_0.
- Comprension de documentos, con rendimiento destacado en el informe del modelo base.
- Razonamiento contextual en coreano, donde el modelo supera a modelos similares segun LG AI Research.
- Capacidad de decodificacion especulativa mediante la capa MTP, acelerando la generacion.
- Soporte de conversacion multi-turno (pipeline `conversational`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo procesa hasta 262.144 tokens, por lo que puede ingerir contratos, informes o expedientes completos junto con imagenes escaneadas y responder preguntas sobre ellos sin trocear el contenido.
- Atencion al cliente multimodal en coreano e ingles: las capas globales NoPE y el contexto largo permiten mantener hilos de conversacion extensos con historial de imagenes y texto.
- Digitalizacion y comprension de formularios o facturas: combinando la entrada de imagen con la generacion de texto, el modelo puede extraer informacion estructurada de documentos escaneados.
- Prototipado e investigacion en vision-lenguaje: la cuantizacion Q4_K_M (20,05 GB) permite ejecutar el modelo en una estacion de trabajo con 24 GB de VRAM para experimentos academicos.
- Razonamiento contextual en coreano: aplicaciones de analisis legal, financiero o administrativo en coreano donde el modelo base destaca sobre alternativas de tamano similar.
- Inferencia local con `llama.cpp`: integrable en pipelines de escritorio o servidores sin GPU de datacenter gracias a las opciones Q3_K_M (16,08 GB) e IQ4_XS (18,19 GB) para entornos con memoria limitada.
- Generacion asistida por imagen en entornos sin API: el codificador visual incluido evita depender de servicios externos de vision.

## Benchmarks y rendimiento

La model card reporta divergencia KL frente a BF16 en WikiText-2, chat y texto reservado, ejecutado en NVIDIA DGX Spark (GB10) con llama.cpp b13270 y `-ngl 99`:

| Cuantizacion | Fichero | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | EXAONE-4.5-33B-Q8_0.gguf | 35,14 GB | 0,00043 | 0,00388 | 0,00036 | 0,00156 | 98,97% | 6/7 |
| Q6_K | EXAONE-4.5-33B-Q6_K.gguf | 28,09 GB | 0,00140 | 0,00528 | 0,00115 | 0,00261 | 98,42% | 6/7 |
| Q5_K_M | EXAONE-4.5-33B-Q5_K_M.gguf | 24,84 GB | 0,00403 | 0,01052 | 0,00331 | 0,00595 | 97,19% | 7/7 |
| Q4_K_M | EXAONE-4.5-33B-Q4_K_M.gguf | 20,05 GB | 0,01826 | 0,03105 | 0,01496 | 0,02142 | 94,19% | 7/7 |
| IQ4_NL | EXAONE-4.5-33B-IQ4_NL.gguf | 19,59 GB | 0,02032 | 0,03236 | 0,01762 | 0,02344 | 94,24% | 5/7 |
| IQ4_XS | EXAONE-4.5-33B-IQ4_XS.gguf | 18,19 GB | 0,02253 | 0,03531 | 0,01973 | 0,02585 | 94,02% | 6/7 |
| Q3_K_M | EXAONE-4.5-33B-Q3_K_M.gguf | 16,08 GB | 0,05661 | 0,07363 | 0,05180 | 0,06068 | 90,22% | 7/7 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K para este modelo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: ~36 GB con Q8_0 (35,14 GB de pesos), ~29 GB con Q6_K, ~25,5 GB con Q5_K_M, ~21 GB con Q4_K_M, ~18,5 GB con IQ4_XS y ~16,5 GB con Q3_K_M, mas el overhead de contexto KV (segun longitud de contexto y sliding window) y 1,38 GB del `mmproj`.
- GPUs recomendadas: NVIDIA A100 40GB, H100 80GB o DGX Spark (GB10) para las cuantizaciones altas; RTX 4090 24GB o A6000 48GB para Q4_K_M y Q5_K_M; GPUs de 16-20GB solo para IQ4_XS y Q3_K_M.
- En GPU de consumo: cabe en RTX 4090 (24 GB) con Q4_K_M, IQ4_NL o cuantizaciones menores; Q5_K_M resulta justo y Q6_K/Q8_0 no caben en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (formato GGUF) y cualquier backend compatible con GGUF; vLLM/TGI requieren el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada (la evaluacion se hizo en DGX Spark con llama.cpp b13270, sin cifras publicadas de tokens por segundo).

## Comparativa con modelos similares

No se dispone de resultados comparativos publicados en la informacion disponible para modelos equivalentes de vision-lenguaje de ~33B en cuantizacion GGUF. Los modelos base y sus cuantizaciones rivales solo se referencian en la tabla `BENCHMARKS.md` del repositorio, sin cifras concretas en la model card.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| EXAONE-4.5-33B-GGUF (este) | 33B (31,7B LM + 1,29B vision) | 262.144 | EXAONE 1.2 - NC | GGUF |
| EXAONE-4.5-33B (base) | 33B | 262.144 | EXAONE 1.2 - NC | safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia EXAONE AI Model License Agreement 1.2 - NC: restringida a uso de investigacion y educativo; el uso comercial puede requerir permiso de LG AI Research.
- La licencia exige conservar el prefijo EXAONE en cualquier nombre derivado.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible, pero presente como en cualquier modelo generativo.
- Idiomas soportados no disponibles; el rendimiento fuera de coreano e ingles no esta verificado.
- Las cuantizaciones por debajo de ~4,5 bpw (IQ4_XS, Q3_K_M) muestran mayor divergencia KL frente a BF16 (Mean KL 0,02585 y 0,06068) y menor acuerdo Top-1 (94,02% y 90,22%), con degradacion perceptible.
- IQ4_NL solo respondio 5 de 7 preguntas de la evaluacion de respuestas (frente a 7/7 en Q4_K_M), lo que indica mayor riesgo de respuestas incorrectas.
- El contexto total de 262.144 tokens requiere gestionar la memoria KV; el sliding window de 4.096 solo aplica a 3 de cada 4 capas.
- No hay informacion sobre tool calling ni comportamiento en agentes, por lo que su uso en pipelines automatizados debe validarse.
- Repositorio con 0 likes y 2.544 descargas en el momento de la consulta: cuantizacion de terceros, no oficial de LG AI Research.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/EXAONE-4.5-33B-GGUF
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-4.5-33B
- Coleccion EXAONE 4.5: https://huggingface.co/collections/LGAI-EXAONE/exaone-45
- Informe tecnico: http://arxiv.org/abs/2604.08644
- Blog de LG AI Research: https://www.lgresearch.ai/blog/view?seq=641
- GitHub EXAONE 4.5: https://github.com/LG-AI-EXAONE/EXAONE-4.5
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantizacion: https://huggingface.co/Xylolabs/EXAONE-4.5-33B-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/EXAONE-4.5-33B-GGUF/blob/main/accuracy-by-size.csv
