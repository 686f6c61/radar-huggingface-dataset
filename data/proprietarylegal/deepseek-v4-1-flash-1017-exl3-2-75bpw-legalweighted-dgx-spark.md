# ProprietaryLegal/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark

## Resumen
DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark es una recuantizacion de 2,75 bits por peso (bpw) en formato EXL3 trellis del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, publicada por PLI Labs (ProprietaryLegal) sobre el trabajo previo de HeNryous. No es un ajuste fino: no se ha entrenado ningun peso, sino que se ha reasignado el presupuesto de bits entre los expertos enrutados del modelo Mixture-of-Experts para reducir el error de cuantizacion sobre texto juridico en ingles, manteniendo el mismo tamano y el mismo formato que la cuantizacion de referencia.

El modelo padre es un transformer MoE multimodal (image-text-to-text) con 327.680 tokens de contexto maximo, soporte de tool calling, torre de vision y decodificacion especulativa DSpark. La variante LegalWeighted reordena el bitrate de 1.414 de los 15.360 expertos enrutados en 16 de las 40 capas: 698 suben de bitrate y 716 bajan, de modo que la media ponderada de los expertos se mantiene en 2,75 bpw (2 bpw: 39,7 %, 3 bpw: 46,1 %, 4 bpw: 13,8 %, 5 bpw: 0,4 %).

Es relevante porque demuestra una tecnica de cuantizacion sensible al dominio a coste nulo de memoria: la divergencia KL contra el modelo nativo baja un 9,0 % en un panel juridico (0,0274 a 0,0249) a cambio de un aumento del 1,5 % en un panel general (0,0201 a 0,0204). El artefacto esta dimensionado para servir con tensor-parallel de grado 2 sobre dos nodos DGX Spark (GB10).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base deepseek_v41; 40 capas, 15.360 expertos enrutados, expertos compartidos, torre de vision y drafter DSpark) |
| Parametros totales | no disponible (199 GB en exql3 a 2,75 bpw en los expertos enrutados) |
| Parametros activos | no disponible |
| Longitud de contexto | 327.680 tokens (320K) |
| Tipos de cuantizacion | EXL3 trellis con codebook `mul1` (exllamav3 1.6.0); expertos enrutados 2/3/4/5 bpw con media de 2,75 bpw; atencion 5 bpw; expertos compartidos 6 bpw; capa de salida densa 5 bpw + expertos 2 bpw; drafter DSpark en BF16; torre de vision sin cambios respecto al baseline |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato EXL3 (exllamav3) |

## Arquitectura y entrenamiento
El modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017 (revision `1bae0e10`) es un transformer MoE multimodal con 40 capas y 15.360 expertos enrutados, acompanado de expertos compartidos, una torre de vision para entrada imagen-texto y un drafter especulativo DSpark en BF16. Esta publicacion no entrena ningun parametro: es una recuantizacion de HeNryous/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-DGX-Spark (revision `86f85253`) con un plan de bits distinto.

La innovacion consiste en un plan de asignacion de bits (plan de bits) ponderado por dominio. El plan del baseline se habia optimizado con una pasada de sensibilidad sobre texto general; PLI Labs midio la importancia de cada experto sobre texto juridico y observo que la mediana de correlacion de Spearman por capa entre importancia juridica y general es de 0,61, con un solapamiento Jaccard de solo 0,29 entre los conjuntos de top-10 %. El resultado es estable (split-half Spearman 0,97): 1.657 expertos son al menos dos veces mas importantes en texto juridico en ambas mitades de los datos, frente a 6.771 que lo son en texto general. Con el mismo presupuesto de bytes se re-codificaron 1.414 expertos (698 hacia arriba, 716 hacia abajo) en `exl3_moe_plan.json` y en las particiones de expertos enrutados de las capas 2-10, 12, 14-18 y 25; el resto de archivos del manifiesto son byte-identicos al baseline. Se uso el conjunto de calibracion propio del baseline (`cal_v3` de sudoingX). No se documento informacion sobre datos de preentrenamiento, tokens, RLHF o DPO del modelo padre.

## Capacidades
- Generacion de texto y razonamiento multi-paso en sesiones de contexto largo, gracias a la ventana de 327.680 tokens.
- Entrada multimodal imagen-texto mediante la torre de vision del modelo base.
- Tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso dentro de bucles de herramienta.
- Decodificacion especulativa DSpark para reducir latencia en inferencia autoregresiva.
- Capacidades multilingues: no especificadas en la documentacion disponible.
- No es un modelo especializado: la ponderacion juridica reduce el error de cuantizacion sobre ese dominio, pero no anade conocimiento juridico que el modelo base no tuviera.

## Casos de uso
- Analisis de contratos y expedientes en despachos: el modelo mantiene el error de cuantizacion mas bajo en texto juridico que la cuantizacion generica a igualdad de bytes, lo que hace viable servir documentos largos (hasta 327.680 tokens) en un cluster de dos DGX Spark sin perder fidelidad frente al modelo nativo.
- Revision de evidencia documental con imagenes: la entrada imagen-texto permite pasar capturas de contratos escaneados, sellos o tablas junto al texto, y el tool calling permite encadenar consultas a un indice de recuperacion.
- Asistente de investigacion jurisprudencial con RAG: integrar el modelo como generador final de un pipeline de recuperacion sobre un corpus jurisprudencial, delegando la recuperacion a herramientas externas mediante function calling.
- Redaccion asistida con validacion humana: generar borradores de escritos o clausulas y pasarlos por un flujo por etapas con revision obligatoria de abogado, aprovechando la tolerancia a prompts largos con el historial del caso.
- Extraccion estructurada de entidades en documentacion legal: usar el modelo para transformar texto libre en JSON con partes, clausulas, plazos y referencias normativas, apoyandose en el modo instructivo y en tool calling para validar el esquema.
- Inferencia on-premise en dos nodos GB10 (DGX Spark): el repositorio esta empaquetado para TP2 en dos DGX Spark con la misma imagen de serving que el baseline, lo que permite desplegar localmente en infraestructura propia sin depender de la nube.
- Evaluacion comparativa de cuantizaciones: usar el manifiesto de release (`RELEASE_MANIFEST.json` con tamano y SHA-256 de cada archivo) para auditoria de reproducibilidad en equipos de evaluacion de modelos cuantizados.

## Benchmarks y rendimiento

| Metrica | Baseline (EXL3 2,75 bpw) | LegalWeighted (este repo) | Variacion |
|---|---|---|---|
| KLD vs. nativo 1017, panel juridico | 0,0274 | 0,0249 | -9,0 % |
| Top-1 agreement, panel juridico | no disponible | 97,16 % | no disponible |
| KLD vs. nativo 1017, panel general | 0,0201 | 0,0204 | +1,5 % |
| Top-1 agreement, panel general | no disponible | 95,91 % | no disponible |
| Tamano del repo | 198,8 GB | 198,8 GB | 0,0 % |
| Bytes de expertos enrutados | referencia | referencia | +0,0000 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks aguas abajo en la informacion disponible; las unicas metricas publicadas son la divergencia KL y la concordancia top-1 descritas arriba, medidas con la implementacion de referencia layer-streamed del recipe de sudoingX (`p4_kld.py`).

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 198,8 GB y requiere ademas dos shards Engram de aproximadamente 203,1 GB tomados del repositorio del modelo base (`deepseek-ai/DeepSeek-V4.1-Flash-1017`), lo que lleva el total a unos 402 GB de pesos.
- Plataforma de referencia: dos nodos DGX Spark (GB10) con tensor-parallel de grado 2; el build que sirvio estos pesos, DGX sPLIce, anadia offload x86 para Engram remoto, un drafter en RTX 3090 y hand-off asincrono.
- GPU consumidora: no cabe en una GPU consumidora (el directo de 199 GB supera los 80 GB de una A100/H100; el peso completo con Engram excede incluso de una configuracion de 8xH100 sin sharding).
- Opciones de despliegue: exllamav3 (formato nativo), con la imagen de serving del build DGX sPLIce; el autor indica que la build actual para dos DGX Spark es DGX Megaspeed Honeypot con el modelo 1214. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI (EXL3 no es compatible con ellas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato y cuantizacion | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Este repo (LegalWeighted EXL3 2,75 bpw) | EXL3, expertos 2/3/4/5 bpw (media 2,75) | 327.680 | KLD legal 0,0249; KLD general 0,0204 | MIT |
| HeNryous/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-DGX-Spark | EXL3, 2,75 bpw (plan general) | 327.680 | KLD legal 0,0274; KLD general 0,0201 | MIT |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (nativo) | BF16 (modelo base) | 327.680 | referencia (KLD 0) | MIT |
| DeepSeek-V4.1-Flash-1214 (build DGX Megaspeed Honeypot) | EXL3 2,75 bpw, TP2 en 2xDGX Spark | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un ajuste fino juridico: no se entreno ningun peso. El modelo no sabe nada nuevo sobre derecho; solo desplaza el error de cuantizacion fuera del texto juridico. La mejora de KLD (9,0 %) es modestia y se mide contra el modelo nativo, no contra calidad del asistente.
- Coste al alza en dominio general: la KLD general empeora un 1,5 % (0,0201 a 0,0204). Si el caso de uso no es juridico, el baseline es estrictamente preferible.
- Evaluacion bajo una sola metodologia: las metricas provienen de la implementacion de referencia de sudoingX (`p4_kld.py`) con top-1 y top-128 de soporte nativo; no hay benchmarks aguas abajo publicados.
- Riesgo de alucinacion heredado del modelo base; no hay datos de evaluacion de alucinacion, sesgo o seguridad para este artefacto.
- Dependencia de ficheros externos: los dos shards Engram no estan en este repositorio y hay que descargarlos aparte del modelo base, verificando su SHA-256 en `RELEASE_MANIFEST.json`.
- Restriccion de despliegue: el formato EXL3 solo funciona con exllamav3 y el build que sirvio estos pesos esta retirado; no hay soporte en vLLM, llama.cpp, Ollama o TGI.
- Licencia MIT en el repo, pero procede de una cuantizacion de un modelo base tambien MIT; se debe verificar que el uso comercial cumple con los terminos de la licencia y attribucion del modelo base y del baseline.
- Idiomas soportados no declarados: el rendimiento en castellano de este plan de bits ponderado por texto juridico (documentado en panel juridico propio, aparentemente en ingles) no esta medido.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Baseline cuantizado: https://huggingface.co/HeNryous/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-DGX-Spark
- Repositorio del build DGX sPLIce: https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- Modelo con offload x86: https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-2xDGX-Spark-x86-offload
- Coleccion de entradas DeepSeek-V4.1-Flash en dos DGX Spark: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-two-dgx-sparks
- Build actual DGX Megaspeed Honeypot: https://huggingface.co/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Recipe de calibracion sudoingX: https://github.com/sudoingX/dgx-spark-deepseek-v41
- Runtime EXL3 (exllamav3): https://github.com/turboderp-org/exllamav3
- Sitio del autor: https://proprietarylegal.ai
- PLI Labs: https://proprietarylegal.ai/labs.html
