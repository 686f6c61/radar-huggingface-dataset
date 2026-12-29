# Xylolabs/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la distribucion en formato GGUF del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta Superintelligence Labs (segun la model card del checkpoint base) y cuantizado por Xylolabs para su uso con llama.cpp. Se trata de un modelo de lenguaje causal denso de unos 29,6B parametros (27.854.794.240 pesos segun los metadatos del Hub) con un codificador de percepcion dedicado que acepta entradas de imagen, texto y video. Su pipeline declarado es image-text-to-text.

El modelo esta disenado para flujos de trabajo agenticos y de programacion, con enfasis en despliegue local eficiente. Respecto a Muse Glimmer 1.0 mantiene el mismo tamano pero mejora las tareas agenticas y de codigo, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, y amplia la ventana de contexto hasta mas de 1M de tokens segun la documentacion del modelo base.

La relevancia de esta publicacion concreta radica en que ofrece 13 variantes de cuantizacion (desde IQ2_XXS de 7,955 GB hasta Q8_0 de 29,613 GB) con metricas de fidelidad frente a BF16 medidas con llama-perplexity sobre WikiText-2, texto de chat y texto reservado, ademas de un drafter de decodificacion especulativa (DFlash-2) y un proyector multimodal mmproj independiente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (vision) |
| Parametros totales | 27.854.794.240 (~29,6B incluyendo el codificador de vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M+ tokens segun la model card del modelo base; 32K a 256K segun la tabla de memoria del repositorio GGUF |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el repositorio incluye mmproj Q8_0 y un drafter DFlash-2 en Q4_K_M |

Datos adicionales: tamano del repositorio 196,3 GB; descargas 41.263; likes 3; creado el 2026-12-19 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso con un codificador de percepcion dedicado que habilita el procesamiento de imagenes y video. La dimension oculta indicada en la model card es 665. El modelo se publica con fecha de diciembre de 2026 por Meta Superintelligence Labs y se presenta como evolucion de la arquitectura Muse Glimmer 1.0, sin aumento de tamano.

De la informacion disponible se destacan dos tecnicas de entrenamiento e inferencia: la destilacion con conciencia de cuantizacion (quantization-aware distillation), que mejora el comportamiento de las versiones de baja precision, y el soporte de decodificacion especulativa mediante el drafter DFlash-2 de Meta publicado como Muse-Glimmer-1.5-30B-assistant. El numero exacto de tokens de entrenamiento, la composicion del dataset y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada. La model card menciona entrenamiento con contexto extendido que respalda la ventana de 1M+ tokens.

## Capacidades

- Generacion de texto y razonamiento, con trazas de razonamiento mas concisas que en la version 1.0.
- Programacion y tareas de codigo complejas, segun la model card del modelo base.
- Flujos agenticos multi-paso, con secuencias de llamadas a herramientas mas breves y, por tanto, menor coste computacional.
- Entrada multimodal: imagen y video nativamente, tratados mediante el codificador de percepcion y el proyector mmproj Q8_0 (2,055 GB).
- Manejo de contexto largo: hasta 1M+ tokens declarados en la documentacion del modelo base, con entrenamiento de contexto extendido.
- Inferencia local acelerada mediante decodificacion especulativa con el drafter DFlash-2 (incrementos de 1,30x en codigo a 1,55x en chat con longitud de borrador 7, medidos por el autor de la cuantizacion).
- Compatibilidad con endpoints y con llama.cpp mediante plantilla Jinja (`--jinja`).
- Soporte de function calling y tool use: no se detalla de forma explicita en la informacion proporcionada mas alla de la mencion a secuencias de llamadas a herramientas.

## Casos de uso

- Asistente de programacion en local: el modelo puede ejecutarse con llama-server y `--jinja` en una GPU consumer, gestionando tareas de edicion y refactorizacion de codigo con ventanas de 32K a 256K tokens segun el presupuesto de memoria disponible.
- Agentes autonomos de varios pasos: las trazas de razonamiento y las llamadas a herramientas mas breves declaradas por el modelo base reducen el coste de cada bucle agentico y lo hacen viable en hardware de 24 GB con cuantizaciones Q4_K_M o Q5_K_M.
- Analisis de documentos extensos: con la variante Q6_K (22,9 GB) y hasta 256K de contexto, el modelo puede resumir repositorios completos, expedientes o libros tecnicos en una sola pasada sin troceado manual.
- Comprension de imagenes y video: mediante el proyector mmproj, puede describir capturas de pantalla, diagramas o fotogramas de video, lo que es util para extraer informacion de interfaces o documentacion visual en pipelines locales.
- Despliegue en estaciones de trabajo sin GPU de datacenter: con IQ2_XXS (8,0 GB) el modelo cabe en GPUs de 12 GB con 32K de contexto, lo que permite automatizacion de tareas de oficina sobre hardware modesto.
- Servicio de chat multi-turno con baja latencia: la decodificacion especulativa DFlash-2 acelera entre 1,30x y 1,55x la generacion, lo que mejora la experiencia en asistentes conversacionales desplegados con llama-server.
- Evaluacion y prototipado de investigacion: las 13 cuantizaciones con valores de KL y Top-1 frente a BF16 permiten estudiar el impacto de la compresion en distintas tareas sin acceso a GPUs de gran memoria.

## Benchmarks y rendimiento

La model card del repositorio GGUF no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.); publica unicamente metricas de fidelidad de la cuantizacion frente a BF16 medidas con llama-perplexity sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Fichero (GB) | En tarjeta (GB) | KL medio | Top-1 |
|---|---:|---:|---:|---:|
| IQ2_XXS | 7,955 | 7,43 | 0,480199 | 79,06% |
| IQ2_XS | 8,714 | 8,19 | 0,420845 | 81,36% |
| IQ2_S | 9,131 | 8,60 | 0,397351 | 82,36% |
| IQ2_M | 9,844 | 9,32 | 0,161240 | 87,63% |
| IQ3_XXS | 11,142 | 10,41 | 0,122332 | 89,63% |
| IQ3_S | 12,511 | 11,78 | 0,101049 | 91,65% |
| Q3_K_M | 13,680 | 12,95 | 0,077930 | 92,74% |
| IQ4_XS | 15,218 | 14,45 | 0,052114 | 94,35% |
| Q4_K_S | 15,686 | 14,75 | 0,084956 | 93,90% |
| Q4_K_M | 16,935 | 16,00 | 0,063996 | 94,48% |
| Q5_K_M | 19,194 | 18,26 | 0,035879 | 96,17% |
| Q6_K | 22,864 | 21,75 | 0,020462 | 97,51% |
| Q8_0 | 29,613 | 28,17 | 0,012813 | 98,30% |

Las variantes marcadas con asterisco en la model card estan por debajo de 4,5 bpw. Segun el autor, sobre doce tipos de texto fuera del entrenamiento el KL descendio un 36% en IQ2_M, 31% en IQ3_XXS, 25% en IQ3_S, 24% en Q3_K_M, 14% en IQ4_XS y 11% en Q4_K_S. El aleman, el ruso y el coreano son los idiomas que mas rendimiento pierden. No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada por el autor para cada cuantizacion: 12 GB con IQ2_XXS (8,0 GB) y 32K de contexto; 16 GB con IQ3_XXS (11,1 GB) y 64K; 24 GB con Q5_K_M (19,2 GB) y 64K; 32 GB con Q6_K (22,9 GB) y 256K; 48 GB o mas con Q8_0 (29,6 GB) y 256K.
- Cabe en GPU consumer: las cuantizaciones hasta Q5_K_M se ajustan a tarjetas de 16 a 24 GB (por ejemplo, RTX 4090 de 24 GB o GPUs de 16 GB), y las de 48 GB o mas permiten Q8_0.
- Opciones de despliegue: llama.cpp, fundamentalmente `llama-server` con `-ngl 99 -fa on --jinja`; soporte de endpoints compatible declarado en los tags del Hub. Los motores de inferencia de servidor de alto rendimiento y otras plataformas no se detallan en la informacion disponible.
- Componentes adicionales: el proyector multimodal `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` (2,055 GB) es necesario para imagenes; el drafter `dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf` (1,697 GB) se usa para decodificacion especulativa con `--spec-type draft-dflash2 --spec-draft-n-max 7`.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo los factores de aceleracion con decodificacion especulativa (1,30x en codigo y 1,55x en chat con longitud de borrador 7) sobre el objetivo GSQ-RCO Q3_K_XL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (Xylolabs) | ~29,6B (27,85B en metadatos) | 1M+ declarado; 32K-256K segun cuantizacion | GGUF (13 variantes) | Apache 2.0 | Hugging Face, llama.cpp |
| meta-models/Muse-Glimmer-1.5-30B | ~29,6B | 1M+ declarado | BF16 (safetensors) | Apache 2.0 | Hugging Face |
| Muse Glimmer 1.0 | ~30B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos con modelos de la misma categoria distintos de las versiones de Muse Glimmer citadas, por lo que la comparativa de rendimiento se limita a las metricas de fidelidad de cuantizacion ya presentadas.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni la composicion de los datos de entrenamiento; no pueden evaluarse riesgos especificos de sesgo con la informacion disponible.
- Riesgo de alucinacion: no se proporcionan tasas ni evaluaciones de veracidad; en tareas agenticas con llamadas a herramientas conviene validar las acciones antes de ejecutarlas.
- Idiomas: la lista de idiomas soportados no esta disponible. El autor indica que el aleman, el ruso y el coreano son los idiomas que mas fidelidad pierden con la cuantizacion.
- Las cuantizaciones por debajo de 4,5 bpw (IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS) degradan la precision de forma apreciable: IQ2_XXS presenta un KL medio de 0,480199 y un Top-1 del 79,06%.
- La fidelidad depende del texto: los valores publicados se midieron sobre WikiText-2, chat y texto reservado, y pueden variar en dominios no cubiertos.
- Q4_K_S tiene peor KL medio (0,084956) que IQ4_XS (0,052114) pese a ocupar mas espacio; el autor recomienda IQ4_XS frente a Q4_K_S y Q4_K_M para texto de chat.
- El repositorio se ha actualizado el 2026-12-29 con reconstruccion de IQ2_M, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS y Q4_K_S; es necesario redescargar esas variantes para obtener las metricas publicadas.
- Q2_K ha sido eliminada del repositorio; el autor recomienda usar IQ3_XXS en su lugar.
- La model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream es temporalmente parcial y remite a una guia de inicio del repositorio base.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio incluye un `USAGE_POLICY.md` y un `NOTICE` que deben revisarse antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 (asistente): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Objetivo GSQ-RCO Q3_K_XL: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmark detallado del repositorio: BENCHMARKS.md (en el propio repositorio)
- Articulos citados en los tags: arxiv:2504.13181 y arxiv:2609.19969
