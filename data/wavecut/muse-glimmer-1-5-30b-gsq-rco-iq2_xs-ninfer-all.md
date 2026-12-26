# WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS-NInfer-all

## Resumen
Muse Glimmer 1.5 30B GSQ-RCO IQ2_XS NInfer-all es una conversion cuantizada para el runtime NInfer-all del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por meta-models y distribuido aqui por WaveCut. El modelo base es un transformer denso de 30.000 millones de parametros que procesa texto, imagenes y video mediante una torre de vision propia, e incorpora un drafter DFlash2 para decodificacion especulativa.

El artefacto aplica una cuantizacion mixta GSQ-RCO en formato IQ2_XS que promedia 2,50 bits por peso en el modelo de texto, empaquetado en un unico fichero `.ninfer` de 13,61 GiB junto con la torre de vision y el drafter. Su relevancia practica es que permite servir 65.536 tokens de contexto con borradores especulativos en una GPU de 12 GB bajo Linux, un umbral de memoria que habitualmente obliga a modelos de 7-8B.

Es un artefacto de terceros, no oficial: depende de NInfer-all 2026-12-23.1 o posterior y no es directamente compatible con llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + torre de vision), con drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 30.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens con borradores en GPU de 12 GB (Linux) |
| Tipos de cuantizacion | IQ2_XS con cuantizacion mixta GSQ-RCO, 2,50 bits por peso de media en el modelo de texto |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v4, 13,61 GiB); el GGUF de origen es IQ2_XS |

Datos adicionales: tamano del repositorio de 14,6 GB; 277 descargas; creado el 23 de diciembre de 2026. Peso en GPU de los pesos de texto: 7,72 GiB, mas 2,5 GiB de memoria host para la tabla de tokens.

## Arquitectura y entrenamiento
El modelo subyacente es Muse Glimmer 1.5 30B de Meta, un transformer denso de 30.000 millones de parametros con capacidad image-text-to-text: lee texto, imagenes y video. La liberacion en NVFP4 incluye una torre de vision y un modelo asistente (DFlash2) que actua como drafter para decodificacion especulativa.

Sobre el modelo base, ISTA-DASLab genero una build GGUF GSQ-RCO IQ2_XS y WaveCut realizo la conversion a NInfer v4, empaquetando en un solo fichero los pesos de texto cuantizados, la torre de vision y el drafter. El modelo de texto promedia 2,50 bits por peso. El artefacto exporta tambien un adaptador LoRA OpenUncensored en GGUF de 7,79 MB conmutable por peticion mediante `--lora`.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, y la model card indica entrada de texto, imagenes y video.
- Razonamiento de alto esfuerzo: los benchmarks del autor se midieron con "reasoning effort xhigh", lo que implica niveles de esfuerzo de razonamiento configurables.
- Generacion de codigo: validada con LiveCodeBench v6 en la medicion de ISTA-DASLab.
- Matematicas y conocimiento cientifico: medidas con AIME25 y GPQA-Diamond.
- Decodificacion especulativa integrada mediante el drafter DFlash2, con ganancias de mas del doble en velocidad en el caso de 4.066 tokens.
- Gestion de contexto largo: hasta 65.536 tokens con borradores en 12 GB, y hasta 131.072 tokens con imagenes y borradores en el artefacto IQ3_XXS para 16 GB.
- Adaptador LoRA conmutable en tiempo de peticion para ajuste de comportamiento.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Analisis de video y documentos visuales en GPU consumer: un unico fichero contiene la torre de vision, por lo que se pueden procesar capturas, paginas escaneadas o fotogramas de video en una tarjeta de 12 GB, algo inviable con el modelo BF16 completo.
- Servicio de contexto largo en hardware modesto: 65.536 tokens con borradores en 12 GB permiten ingerir repositorios, contratos extensos o transcripciones largas en un solo prompt sin particionar el documento.
- Asistente de razonamiento en local para investigacion: los datos de AIME25 y GPQA-Diamond del origen indican capacidad matematica y cientifica; con effort `xhigh` sirve para experimentos de razonamiento offline en estaciones de trabajo con una sola GPU.
- Evaluacion de codigo en pipelines internos: la puntuacion de LiveCodeBench v6 del origen lo hace utilizable para revisiones y generacion asistida en entornos sin salida a internet, siempre que el runtime NInfer-all este disponible.
- Experimentacion con cuantizacion extrema: el artefacto esta pensado para comparar IQ2_XS frente a IQ2_S e IQ3_XXS en la misma GPU y medir el impacto de 2,50 frente a 2,75 y 3,00 bits por peso con NLL medio, util para decidir el compromiso calidad-memoria.
- Ajuste de comportamiento sin reentrenar: intercambiando el adaptador LoRA de 7,79 MB por peticion se pueden ofrecer perfiles distintos (por ejemplo, un modo filtrado y otro menos restrictivo) sobre el mismo peso base.
- Aplicaciones de despliegue en escritorio Windows o Linux: el runtime ofrece builds nativos para ambos sistemas ademas de imagen Docker, adecuado para demos locales en portatil con GPU dedicada.

## Benchmarks y rendimiento

Mediciones del modelo origen realizadas por ISTA-DASLab en llama.cpp con reasoning effort `xhigh` (no repetidas en NInfer):

| Benchmark | Muse Glimmer 1.5 30B GSQ-RCO (llama.cpp) | Muse Glimmer 1.5 30B BF16 | Variacion |
|---|---|---|---|
| AIME25 | 97,50 | 100,00 | -2,50 |
| GPQA-Diamond | 86,87 | 90,74 | -3,87 |
| LiveCodeBench v6 | 85,90 | 91,05 | -5,15 |

Calidad y velocidad comparadas entre artefactos IQ de la misma familia:

| Metrica | IQ2_XS | IQ2_S | IQ3_XXS |
|---|---|---|---|
| Bits por peso (media) | 2,50 | 2,75 | 3,00 |
| Tamano de fichero | 13,61 GiB | 14,37 GiB | 15,13 GiB |
| Pesos de texto en GPU | 7,72 GiB | 8,48 GiB | 9,24 GiB |
| Tarjeta minima, Linux headless | 12 GB: 65.536 tokens con borradores | 12 GB: 32.768 tokens con borradores | 16 GB: 131.072 tokens con imagenes y borradores |
| NLL medio en 2.013 tokens (menor es mejor) | 2,1163 | 1,9457 | 1,9242 |
| RTX 4090, 4.066 tokens: decode, con borradores | 87,2 / 178,2 tok/s | 81,0 / 173,8 tok/s | 75,3 / 139,6 tok/s |
| RTX 4090, 63.994 tokens: decode, con borradores | 81,1 / 119,7 tok/s | 83,6 / 139,3 tok/s | 70,8 / 108,8 tok/s |

El degradado de calidad de IQ2_XS frente a IQ2_S es notable (+0,17 de NLL); el autor recomienda IQ2_S cuando la memoria lo permite y el artefacto NVFP4 cuando se dispone de 24 GB.

## Requisitos de hardware
- VRAM: 7,72 GiB para los pesos de texto en GPU, mas 2,5 GiB de memoria host para la tabla de tokens; el fichero completo ocupa 13,61 GiB.
- GPU de 12 GB: suficiente en Linux headless para 65.536 tokens con borradores especulativos.
- GPU de 16 GB: necesaria para el artefacto IQ3_XXS con 131.072 tokens, imagenes y borradores.
- GPU de 24 GB: entorno recomendado para el artefacto NVFP4, que conserva mas calidad del modelo.
- Consumer GPU: si cabe en tarjetas de 12 GB; la tabla de rendimiento usa una RTX 4090.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-23.1 o posterior, con builds para Linux y Windows o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (`cuda12.9` para Pascal y Volta). No hay soporte declarado para llama.cpp, vLLM, Ollama ni TGI, aunque los pesos de origen si son GGUF.
- Throughput medido en RTX 4090: 87,2 tok/s en decode con borradores y 178,2 tok/s con borradores activos a 4.066 tokens; 81,1 y 119,7 tok/s a 63.994 tokens. Sin borradores, 70,8-83,6 tok/s segun contexto y artefacto.
- Latencia: no disponible.

## Comparativa con modelos similares

| Aspecto | IQ2_XS (este artefacto) | IQ2_S | IQ3_XXS | NVFP4 |
|---|---|---|---|---|
| Parametros | 30B densos | 30B densos | 30B densos | 30B densos |
| Bits por peso (texto) | 2,50 | 2,75 | 3,00 | No disponible |
| Tamano de fichero | 13,61 GiB | 14,37 GiB | 15,13 GiB | No disponible |
| Contexto maximo con borradores | 65.536 tokens en 12 GB | 32.768 tokens en 12 GB | 131.072 tokens con imagenes en 16 GB | Mejor calidad en 24 GB |
| NLL medio (menor es mejor) | 2,1163 | 1,9457 | 1,9242 | No disponible |
| Throughput decode en RTX 4090 | 81,1-87,2 tok/s | 81,0-83,6 tok/s | 70,8-75,3 tok/s | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 | Apache-2.0 (modelo base) |

Comparativa frente a modelos de otra familia: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Dependencia de runtime: el fichero `.ninfer` solo funciona en NInfer-all 2026-12-23.1 o posterior; no es portable a otras herramientas de inferencia.
- Perdida de calidad: el NLL medio de 2,1163 es el peor de la familia IQ; el autor recomienda usar IQ2_S siempre que quepa en memoria.
- Degradacion en benchmarks: frente al BF16 se pierden 2,50 puntos en AIME25, 3,87 en GPQA-Diamond y 5,15 en LiveCodeBench v6 en las mediciones del origen.
- Las cifras de benchmarks no se han reproducido en NInfer: provienen de llama.cpp con los mismos pesos, por lo que el rendimiento real en este runtime puede diferir.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada, pero cuantizaciones de 2,5 bits por peso tienden a incrementar errores en tareas largas y de razonamiento encadenado.
- Idiomas soportados: no disponible; no se especifica cobertura multilingue ni calidad por idioma.
- Requisito de memoria host: necesita 2,5 GiB de RAM adicional para la tabla de tokens, ademas de la VRAM.
- Virtualizacion y drivers: para Pascal y Volta hay que usar la imagen Docker con CUDA 12.9 en lugar de CUDA 13.4.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las condiciones del modelo base de Meta.
- El repositorio no declara soporte de tool calling, agentes ni modo de razonamiento configurable; estas capacidades no estan verificadas en NInfer.
- Artefacto de terceros: no cuenta con validacion oficial de Meta ni de ISTA-DASLab, y el proyecto NInfer-all busca patrocinio para cubrir sus pruebas en GPU, lo que afecta a su continuidad.
- 277 descargas y 0 likes: la comunidad de usuarios es muy reducida, con poca validacion externa.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS-NInfer-all
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF de origen: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Version NVFP4 del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Alternativas: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_S-NInfer-all y https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all
- Artefacto NVFP4 de WaveCut: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all
- Adaptador LoRA OpenUncensored: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all y https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-23.1
- Guia de configuracion: https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html#gsq-rco-iq2_xs-and-iq2_s
- Referencias arXiv citadas en las etiquetas: arxiv.org/abs/2604.18556 y arxiv.org/abs/2605.00649
