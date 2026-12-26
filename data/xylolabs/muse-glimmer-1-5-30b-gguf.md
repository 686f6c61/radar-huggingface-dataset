# Xylolabs/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Muse Glimmer 1.5 30B original de Meta Superintelligence Labs, publicada por Xylolabs para su uso con llama.cpp. Permite ejecutar localmente un modelo de unos 29.600 millones de parametros (27.854.794.240 en los metadatos del Hub) con soporte nativo de imagenes y video mediante un encoder de percepcion dedicado, ademas de decodificacion especulativa mediante un drafter DFlash-2 incluido en el repositorio.

El modelo esta disenado para flujos de trabajo agenticos y de programacion, con una ventana de contexto declarada de mas de 1M de tokens, trazas de razonamiento mas cortas que la version 1.0 y secuencias de llamadas a herramientas mas concisas. El repositorio incluye hasta catorce cuantizaciones distintas (desde IQ2_XXS de 7,955 GB hasta Q8_0 de 29,613 GB), una proyeccion multimodal `mmproj` de 2,055 GB y un drafter de decodificacion especulativa de 1,697 GB en Q4_K_M.

Su relevancia actual reside en que combina capacidades agenticas y multimodales con una licencia Apache 2.0 y opciones de despliegue que caben en GPU de consumo (Q4_K_M ocupa 16,935 GB), algo poco habitual en modelos de esta escala. Se trata de una cuantizacion, no de un modelo nuevo: la arquitectura, los datos de entrenamiento y las capacidades son las del checkpoint base `meta-models/Muse-Glimmer-1.5-30B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (multimodal imagen y video) |
| Parametros totales | ~29,6B (27.854.794.240 segun metadatos del Hub), incluyendo el encoder de vision |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens (objetivo declarado del modelo base) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyeccion mmproj en Q8_0; drafter en Q4_K_M |
| Idiomas soportados | no disponible (referencias a ingles, coreano y codigo en los benchmarks de decodificacion especulativa) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el checkpoint base |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Muse Glimmer 1.0: un transformer causal denso al que se anade un encoder de percepcion dedicado para entradas de imagen y video. El modelo card del checkpoint base indica una dimension oculta de 6656 y ~29,6B de parametros totales, incluyendo el encoder de vision. Meta describe mejoras frente a la version 1.0 en capacidad agentica y de codigo, razonamiento mas eficiente (trazas mas cortas), uso mas conciso de herramientas, manejo de contexto largo (entrenamiento con contexto extendido para superar 1M de tokens) y destilacion con conciencia de cuantizacion orientada a inferencia local.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron etapas de RLHF o DPO. Tampoco se documenta la arquitectura interna del encoder de percepcion.

La aportacion especifica de esta ficha (repositorio de Xylolabs) es la produccion de cuantizaciones GGUF con calibracion `imatrix`. Los autores publican metricas de divergencia frente al BF16 (Mean KL y Top-1) medidas con `llama-perplexity` sobre WikiText-2, chat y texto retenido:

| Build | Tamano (GB) | Mean KL | Top-1 |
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

Los builds por debajo de 4,5 bits por peso (marcados con asterisco en la model card) estan destinados a entornos con memoria limitada. Ademas, el repositorio distribuye `dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf` (1,697 GB), el drafter DFlash-2 de Meta cuantizado, con sus dos tablas de seleccion de tokens en Q8_0 para no perder tokens aceptados. Segun los autores, su tasa de aceptacion es equivalente a la del drafter Q4_K de Meta (1,884 GB) siendo un 10% mas pequeno. Con longitud de borrador 7 en `llama-server` con CUDA, el objetivo GSQ-RCO Q3_K_XL acelero 1,49x en ingles, 1,43x en coreano, 1,30x en codigo y 1,55x en chat.

## Capacidades

- Generacion de texto conversacional y finalizacion de instrucciones de forma nativa, con soporte de plantilla de chat Jinja (`--jinja`).
- Comprension de imagen y video mediante el pipeline `image-text-to-text` y el proyector `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` (2,055 GB), necesario para cualquier entrada visual.
- Programacion y tareas agenticas complejas: la model card destaca mejoras en coding y en tareas de multiples pasos respecto a Muse Glimmer 1.0.
- Uso de herramientas (tool calling / function calling) con secuencias de llamadas mas concisas que en la generacion anterior.
- Razonamiento con trazas reducidas, lo que disminuye el coste computacional en tareas complejas.
- Ventana de contexto de 1M+ tokens, respaldada por entrenamiento con contexto extendido, para flujos agenticos y de codigo de larga duracion.
- Decodificacion especulativa con el drafter DFlash-2 (`--spec-type draft-dflash2 --spec-draft-n-max 7`), compatible con `--no-mmproj` cuando no se necesita entrada visual.
- Capacidades multilingues: no disponible en detalle; los benchmarks del drafter mencionan ingles y coreano.
- Compatible con endpoints de inferencia (`endpoints_compatible` en las etiquetas del Hub).

## Casos de uso

- Asistentes de codigo en local: con 16,9 GB en Q4_K_M y 95,33% de Top-1 frente a BF16, el modelo puede ejecutarse en una estacion de trabajo con una GPU de 24 GB y servir autocompletado y refactorizacion sin enviar codigo propietario a servicios externos.
- Agentes de multiples pasos de larga duracion: la ventana de 1M+ tokens permite mantener el estado de una tarea agentica extensa (historial de herramientas, ficheros leidos, resultados intermedios) sin compactacion agresiva del historial.
- Automatizacion de pipelines CI/CD con tool calling: el modelo puede invocar funciones para consultar logs, abrir issues o lanzar builds, y la reduccion de trazas y llamadas frente a la version 1.0 baja el coste por tarea en ejecuciones repetidas.
- Revision de documentacion tecnica con imagenes: el encoder de percepcion permite analizar diagramas de arquitectura, capturas de paneles de monitorizacion o esquemas adjuntos a incidencias y redactar resumenes o diagnostico.
- Atencion al cliente multimodal multi-turno: las conversaciones con capturas de pantalla de errores o fotos de productos se resuelven en un mismo hilo gracias al contexto largo y a la entrada de imagen, lo que evita derivar el caso a un segundo sistema.
- Generacion aumentada por recuperacion sobre corpus extensos: con mas de 1M de tokens de contexto es viable insertar manuales tecnicos completos o documentacion de API en lugar de trocearlos, manteniendo coherencia global en las respuestas.
- Despliegue en entornos aislados o edge con memoria limitada: los builds IQ2 o Q2_K (7,9-10,7 GB) permiten ejecutar el modelo en equipos de 12-16 GB de VRAM sacrificando precision, una alternativa util cuando no hay conectividad o requisitos de residencia de datos.
- Aceleracion de servidores de inferencia: la combinacion de un build de calidad media (por ejemplo Q3_K_M, 13,6 GB) con el drafter DFlash-2 reduce la latencia percibida, con incrementos documentados de 1,30x en codigo y 1,55x en chat.

## Benchmarks y rendimiento

La informacion disponible solo incluye metricas de fidelidad de la cuantizacion (Mean KL y Top-1 frente a BF16, tabla incluida arriba) y de aceleracion por decodificacion especulativa. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica de fidelidad | Valor Q4_K_M | Valor Q8_0 |
|---|---:|---:|
| Mean KL frente a BF16 | 0,017570 | 0,002327 |
| Top-1 frente a BF16 | 95,33% | 98,68% |

| Metrica de aceleracion (draft 7, CUDA) | Factor |
|---|---:|
| Ingles | 1,49x |
| Coreano | 1,43x |
| Codigo | 1,30x |
| Chat | 1,55x |

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos; sumar KV cache y overhead): IQ2_XXS ~8 GB, Q2_K ~11 GB, Q3_K_M ~14 GB, Q4_K_M ~17 GB, Q5_K_M ~19 GB, Q6_K ~23 GB, Q8_0 ~30 GB. Para entrada visual hay que anadir los 2,055 GB del `mmproj` en Q8_0, y para decodificacion especulativa los 1,697 GB del drafter DFlash-2 Q4_K_M.
- El cache KV crece con la longitud de contexto; con 1M de tokens las necesidades de memoria superan ampliamente el tamano de los pesos, por lo que contextos de ese orden requieren GPU de centro de datos o configuraciones con offload.
- GPU recomendadas: el mecanismo de decodificacion especulativa se ha medido con CUDA; no se indican modelos concretos de GPU en la informacion disponible. Por capacidad, Q8_0 y contextos largos encajan en A100 40/80 GB o H100; Q4_K_M cabe en RTX 4090 (24 GB) y, con margen ajustado, en RTX 3090.
- Cabe en GPU de consumo: si, al menos Q4_K_M y builds inferiores en tarjetas de 24 GB; los builds IQ2 y Q2_K permiten acercarse a tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp mediante `llama-server` (comando de inicio rapido: `llama-server -hf Xylolabs/Muse-Glimmer-1.5-30B-GGUF:Q4_K_M -ngl 99 -fa on --jinja`). Con decodificacion especulativa: `llama-server -hf Xylolabs/Muse-Glimmer-1.5-30B-GGUF:Q4_K_M --no-mmproj --spec-type draft-dflash2 --spec-draft-n-max 7 -ngl 99 -ngld 99 -fa on --jinja`. El repositorio esta etiquetado como compatible con endpoints; no se documentan configuraciones para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo en la informacion disponible; solo los factores de aceleracion de la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-1.5-30B-GGUF | ~29,6B densos (+ encoder de vision) | 1M+ tokens | No disponible en esta ficha; fidelidad Top-1 95,33% en Q4_K_M | Apache 2.0 | GGUF en llama.cpp |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~29,6B | 1M+ tokens | Referencia BF16 (fidelidad 100% respecto a si mismo) | Apache 2.0 | Rutas de ejecucion aun en despliegue segun guia temporal del autor |
| Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | ~29,6B | 1M+ tokens | Usado como objetivo en las mediciones de especulacion (Q3_K_XL) | Apache 2.0 | GGUF en llama.cpp |
| Xylolabs/Muse-Glimmer-1.5-30B-IQ2_XXS.gguf (variante extrema) | ~29,6B | 1M+ tokens | Top-1 78,25% frente a BF16 | Apache 2.0 | GGUF de 7,955 GB |

No se dispone de modelos equivalentes de otros fabricantes con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Se trata de una cuantizacion: los builds por debajo de 4,5 bits por peso (hasta Q3_K_M) degradan la fidelidad frente a BF16, con Top-1 tan bajo como 78,25% en IQ2_XXS. Deben evitarse en tareas sensibles a precision si hay memoria suficiente para Q4_K_M o superior.
- La model card advierte de que las dos tablas de seleccion de tokens del drafter DFlash-2 deben permanecer en Q8_0; bajarlas de precision reduce los tokens aceptados y, por tanto, la aceleracion efectiva.
- No se documentan datos sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo en la informacion disponible; como en cualquier LLM, el riesgo de alucinacion existe y debe mitigarse con verificacion externa, especialmente en flujos agenticos con herramientas.
- El rendimiento con contexto muy largo (cercano a 1M de tokens) no esta cuantificado para este repositorio; se declara soporte, no calidad medida.
- La obtencion de entrada de imagen o video requiere cargar el `mmproj` (2,055 GB) y anade ~2 GB de VRAM a la estimacion de los pesos.
- Las aceleraciones por decodificacion especulativa se midieron en una GPU compartida y con un objetivo concreto (GSQ-RCO Q3_K_XL); los factores pueden variar con otros builds, longitudes de borrador o hardware.
- La guia de inicio del modelo base indica que el soporte nativo de Muse Glimmer 1.5 aun no ha llegado a los motores upstream, por lo que conviene seguir las instrucciones de la guia temporal para configuraciones mas alla de llama.cpp.
- Requisitos de licencia para uso comercial: Apache 2.0 permite uso comercial sin copyleft; deben conservarse los avisos de copyright y la licencia, y atribuirse correctamente el trabajo de Xylolabs y Meta Superintelligence Labs.

## Enlaces

- https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GGUF
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- https://huggingface.co/collections/meta-models/muse-glimmer-15
- https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GGUF/blob/main/BENCHMARKS.md
- https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-gguf/
- https://github.com/ggml-org/llama.cpp
- https://github.com/XylolabsInc/tensix-bfp-gptq
- https://www.apache.org/licenses/LICENSE-2.0
- https://arxiv.org/abs/2504.13181
- https://arxiv.org/abs/2609.19969
