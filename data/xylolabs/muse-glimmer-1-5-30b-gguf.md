# Xylolabs/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs y publicada por Xylolabs. Se trata de un transformer causal denso de unos 29,6B parametros (27.854.794.240 pesos segun los metadatos del Hub) con un codificador de percepcion dedicado que habilita entradas de imagen y video junto a texto. El modelo esta disenado para flujos agenticos y programacion, con enfasis en despliegue local eficiente.

La relevancia de esta ficha concreta radica en que ofrece 14 builds GGUF con cuantizaciones desde IQ2_XXS (7,955 GB) hasta Q8_0 (29,613 GB), acompanados de una matriz de importancia (imatrix) y de metricas de degradacion (KL medio y Top-1 frente a BF16 sobre WikiText-2, chat y texto reservado). Ademas, el repositorio incluye un drafter DFlash-2 para decodificacion especulativa y el proyector multimodal `mmproj` necesario para el procesamiento de imagenes. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (perception encoder) |
| Parametros totales | ~29,6B (27.854.794.240 pesos en metadatos del Hub, incluye el codificador de vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector multimodal en Q8_0; drafter en Q4_K_M |
| Idiomas soportados | no disponible (la card menciona evaluaciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint base BF16) |

Datos adicionales del repositorio: tamano total del repo 207,0 GB, dimension oculta 6656, biblioteca `llama.cpp`, pipeline `image-text-to-text`, 16.687 descargas y 1 like.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 29,6B parametros con dimension oculta 6656 y un codificador de percepcion dedicado que permite procesar imagen y video de forma nativa. Segun la model card, Muse-Glimmer 1.5 se construye sobre la arquitectura de Muse Glimmer 1.0 y anade mejoras en capacidad agentica, programacion, eficiencia de razonamiento, manejo de contexto largo y velocidad de inferencia local sin aumentar el tamano del modelo. El contexto declarado supera el millon de tokens, respaldado por entrenamiento con contexto extendido.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se menciona que el modelo emplea destilacion con conciencia de cuantizacion (quantization-aware distillation) combinada con decodificacion especulativa para acelerar la inferencia en hardware de consumo. El repositorio GGUF anade una matriz de importancia (imatrix) propia y un drafter DFlash-2 de Meta cuyas dos tablas de seleccion de tokens se mantienen en Q8_0 para no perder tokens aceptados; con longitud de borrador 7 en `llama-server` con CUDA, el autor reporta aceleraciones de 1,49x en ingles, 1,43x en coreano, 1,30x en codigo y 1,55x en chat frente a decodificacion plana.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Programacion y tareas de codigo, con enfasis declarado en tareas complejas y multi-paso.
- Capacidades agenticas: la card indica secuencias de llamadas a herramientas mas concisas y trazas de razonamiento mas cortas.
- Entrada multimodal nativa de imagen y video (pipeline `image-text-to-text`), mediante el proyector `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` de 2,055 GB.
- Manejo de contexto largo de mas de 1M de tokens para flujos prolongados de codigo y agentes.
- Decodificacion especulativa mediante drafter DFlash-2 (archivo `dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`, 1,697 GB).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingues: no disponibles como lista oficial; solo hay evidencia de evaluacion en ingles y coreano.
- Tool calling / function calling: no se detalla de forma explicita en la informacion disponible, aunque la card menciona secuencias de llamadas a herramientas.

## Casos de uso

- Asistentes de programacion en local: con builds Q4_K_M (16,935 GB) o Q5_K_M (19,194 GB) el modelo cabe en GPUs de consumo de 24 GB y puede integrarse en editores o CLI para autocompletado, refactorizacion y explicacion de codigo, aprovechando su contexto de 1M+ tokens para repositorios completos.
- Agentes autonomos multi-paso: la card destaca trazas de razonamiento mas cortas y llamadas a herramientas concisas, lo que reduce el coste por tarea en bucles agenticos que ejecutan comandos, consultan APIs y verifican resultados.
- Analisis de documentos e imagenes en local: gracias al codificador de percepcion y al `mmproj` en Q8_0, se pueden procesar capturas, diagramas o fotogramas de video junto a texto sin salida a la nube, util en entornos con requisitos de privacidad.
- Revision de codigo en pipelines de CI/CD: el modelo puede analizar diffs y contexto de repositorio con ventanas largas y emitir informes estructurados; el soporte de `llama-server` con `--jinja` facilita plantillas de chat compatibles con herramientas.
- Despliegue en estaciones de trabajo con VRAM limitada: los builds por debajo de 4,5 bpw (IQ2_XXS de 7,955 GB a IQ4_XS de 15,218 GB) permiten ejecutar el modelo en GPUs de 8-16 GB aceptando la degradacion documentada (por ejemplo, IQ2_M con KL medio 0,209236 y Top-1 83,60%).
- Servidores de inferencia con decodificacion especulativa: combinando el target Q4_K_M con el drafter DFlash-2 se obtienen aceleraciones de hasta 1,55x en chat segun el autor, adecuado para servicios interactivos con latencia sensible.
- Procesamiento de video y transcripcion visual: la entrada nativa de video permite resumir grabaciones o extraer eventos en flujos locales de analitica.

## Benchmarks y rendimiento

El repositorio publica metricas de fidelidad de cuantizacion medidas con `llama-perplexity` frente a BF16 sobre WikiText-2, chat y texto reservado:

| Build | Tamano (GB) | KL medio | Top-1 |
|---|---:|---:|---:|
| IQ2_XXS | 7,955 | 0,376293 | 78,25% |
| IQ2_XS | 8,714 | 0,292331 | 80,78% |
| IQ2_S | 9,131 | 0,263456 | 82,01% |
| IQ2_M | 9,845 | 0,209236 | 83,60% |
| Q2_K | 10,687 | 0,149334 | 85,69% |
| IQ3_XXS | 11,142 | 0,127780 | 86,99% |
| IQ3_S | 12,512 | 0,072925 | 90,67% |
| Q3_K_M | 13,680 | 0,048934 | 91,99% |
| IQ4_XS | 15,218 | 0,028041 | 94,15% |
| Q4_K_S | 15,686 | 0,024529 | 94,52% |
| Q4_K_M | 16,935 | 0,017570 | 95,33% |
| Q5_K_M | 19,194 | 0,009057 | 96,76% |
| Q6_K | 22,864 | 0,003972 | 97,99% |
| Q8_0 | 29,613 | 0,002327 | 98,68% |

El autor indica que los builds marcados con asterisco (por debajo de 4,5 bpw) estan pensados para entornos con memoria limitada. No se han publicado en la informacion disponible resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 8 GB con IQ2_XXS hasta unos 30 GB con Q8_0; para uso general se recomienda Q4_K_M (~17 GB) o Q5_K_M (~19 GB). Hay que sumar ~2 GB del `mmproj` en Q8_0 si se procesan imagenes y ~1,7 GB del drafter si se usa decodificacion especulativa.
- GPUs recomendadas: A100/H100 para Q8_0 o contextos muy largos; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M y Q5_K_M; GPUs de 16 GB para IQ4_XS o Q3_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con Q4_K_M/Q5_K_M y en tarjetas de 8-16 GB con builds IQ2/IQ3, con la degradacion de calidad documentada.
- Opciones de despliegue: `llama.cpp` / `llama-server` (biblioteca declarada del repo), con soporte de `-ngl`, `-fa on` y `--jinja`; tambien compatible con `endpoints_compatible`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no se publican cifras absolutas; el autor reporta aceleraciones con decodificacion especulativa (draft length 7, CUDA) de 1,49x en ingles, 1,43x en coreano, 1,30x en codigo y 1,55x en chat sobre un objetivo Q3_K_XL en una GPU compartida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (este) | ~29,6B | 1M+ tokens | Si (imagen y video) | Apache 2.0 | GGUF (14 builds) |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~29,6B | 1M+ tokens | Si | Apache 2.0 | BF16 safetensors |
| Muse Glimmer 1.0 | no disponible | no disponible | no disponible | Apache 2.0 (segun coleccion) | no disponible |

No se dispone en la informacion proporcionada de datos de modelos de terceros comparables (mismo tamano o misma tarea) con parametros, contexto y rendimiento verificables, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Los builds por debajo de 4,5 bpw presentan degradacion medible: IQ2_XXS alcanza un Top-1 de 78,25% frente a BF16, lo que puede afectar tareas de razonamiento y codigo.
- La decodificacion especulativa puede alterar la salida greedy respecto a la decodificacion plana, porque los logits del modelo objetivo cambian con el tamano de lote.
- La lista oficial de idiomas soportados no esta disponible; la evidencia de evaluacion se limita a ingles y coreano.
- La model card advierte de que el soporte nativo de Muse Glimmer 1.5 aun no ha llegado a los motores upstream y remite a una guia temporal de inicio.
- No se detallan sesgos conocidos, tasas de alucinacion ni datos de entrenamiento (tokens, composicion, RLHF/DPO) en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; conviene revisar las obligaciones de distribucion si se redistribuyen los pesos cuantizados.
- El repositorio ocupa 207 GB por incluir todos los builds; en produccion conviene descargar solo el archivo necesario junto con el `mmproj`.
- El copyright del repositorio figura como "2026 Jiyong Youn (hletrd), Xylolabs Inc.".

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Guia de inicio (temporal): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers referenciados en los tags: arxiv:2504.13181 y arxiv:2609.19969 (https://arxiv.org/abs/2504.13181, https://arxiv.org/abs/2609.19969)
