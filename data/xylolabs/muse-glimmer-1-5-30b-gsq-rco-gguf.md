# Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF es una cuantizacion mixta no uniforme en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs y distribuida por Xylolabs para su uso con llama.cpp. El modelo base es un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un codificador de percepcion ViT-G/14 de unos 1,8 mil millones de parametros, disenado para flujos de trabajo agenticos, generacion de codigo y despliegue local eficiente.

La relevancia de esta publicacion radica en que ofrece pesos cuantizados de baja precision (entre 3,09 y 4,09 bits por peso) con un esquema de asignacion por tensor denominado GSQ-RCO, que permite ejecutar un modelo de casi 30B en equipos con memoria limitada manteniendo una fidelidad medida frente a la referencia BF16. Incluye ademas un proyector visual separado (mmproj) de 2,055 GB para entrada de imagenes, y hereda la licencia Apache 2.0 del modelo original.

El modelo soporta contextos superiores a 1 millon de tokens, entrada de texto, imagen y video, y salida exclusivamente de texto, lo que lo situa en la categoria de modelos multimodales de gran contexto orientados a agentes y programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion ViT-G/14 |
| Parametros totales | ~29,6B (incluye codificador visual); 27.854.794.240 segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | GSQ-RCO mixta no uniforme: Q3_K_XL (4,09 bpw), IQ3_XXS (3,60 bpw), IQ2_XS (3,33 bpw), IQ2_XXS (3,09 bpw); proyector visual en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con politica de uso heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea un transformer causal denso de 52 capas con dimension oculta de 6656, atencion con patron repetido [Local, Local, Local, Global], ventana deslizante de 2048 tokens, atencion con compuerta (gated attention) y GQA con 32 cabezas de consulta y 2 de clave-valor (ratio 16:1), dimension de cabeza 128. La FFN es SwiGLU con dimension intermedia de 19.968. El codificador de posiciones es RoPE con theta de 500.000 aplicado solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE mas 2.048 especiales) y admite hasta 4.096 tokens visuales por imagen.

El codificador de percepcion es un ViT-G/14 de 50 capas, anchura 1536 y tamano de parche 14, con aproximadamente 1,8B de parametros. El entrenamiento utiliza datos multimodales de fuentes publicas y de terceros, e incluye destilacion con conciencia de cuantizacion y decodificacion especulativa para acelerar la inferencia local. La model card no detalla el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas concretas de RLHF o DPO.

La cuantizacion GSQ-RCO de Xylolabs asigna precision de forma no uniforme por tensor, con asignaciones documentadas en el directorio `tensor-allocation/`, y se evalua con `llama-perplexity` frente a la referencia BF16 en WikiText-2, chat con plantilla y texto reservado.

## Capacidades

- Generacion de texto y razonamiento en tareas complejas, con trazas de razonamiento mas concisas que la version 1.0.
- Generacion y edicion de codigo, incluyendo tareas de programacion multi-paso.
- Capacidades agenticas: uso de herramientas (tool calling), secuencias de llamadas a herramientas y razonamiento multi-paso.
- Entrada multimodal: texto, imagen y video; salida solo de texto.
- Manejo de contexto largo (1M+ tokens) para flujos de trabajo prolongados.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Modo de razonamiento extendido: no confirmado explicitamente en la informacion disponible.
- Inferencia local acelerada mediante decodificacion especulativa en hardware de consumo compatible.

## Casos de uso

- Agentes de programacion autonomos: el modelo puede mantener tareas de codigo de larga duracion gracias a su contexto de 1M+ tokens y a su soporte de tool calling, lo que permite encadenar edicion de ficheros, ejecucion de pruebas y correccion de errores sin perder el estado de la tarea.
- Asistentes de desarrollo integrados en IDE: con cuantizaciones de 10,7 a 14,1 GB puede ejecutarse en estaciones de trabajo con una sola GPU de consumo, ofreciendo autocompletado, explicacion de codigo y refactorizacion con latencia local.
- Analisis de documentacion tecnica con imagenes: el proyector visual Q8_0 permite procesar diagramas de arquitectura, capturas de pantalla de errores o esquemas junto con texto, util en soporte tecnico y revision de documentacion.
- Automatizacion de atencion al cliente con contexto largo: la ventana de 1M+ tokens permite arrastrar historiales extensos y documentacion de producto en conversaciones multi-turno.
- Procesamiento de video para resumenes y extraccion de informacion: la entrada de video nativa facilita tareas de descripcion, transcripcion de eventos visuales y generacion de informes textuales.
- Pipelines de CI/CD con revision de codigo: el modelo puede integrarse en flujos automatizados para revisar diffs, sugerir parches y validar cambios mediante llamadas a herramientas.
- Despliegue en entornos con memoria restringida: las variantes IQ2_XXS (10,672 GB) e IQ2_XS (11,482 GB) permiten ejecutar el modelo en GPUs de 12-16 GB con perdida controlada de fidelidad (KL medio de 0,138 y 0,110 respectivamente frente a BF16).

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion medidas con `llama-perplexity` en NVIDIA H200 frente a la referencia BF16:

| Cuantizacion | Tamano | bpw | KL medio | Top-1 medio | Respuestas | Fichero |
|---|---:|---:|---:|---:|---:|---|
| GSQ-RCO Q3_K_XL | 14,102 GB | 4,09 | 0,054809 | 93,82% | 6/7 | `Muse-Glimmer-1.5-30B-GSQ-RCO-Q3_K_XL.gguf` |
| GSQ-RCO IQ3_XXS | 12,422 GB | 3,60 | 0,083490 | 91,51% | 6/7 | `Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS.gguf` |
| GSQ-RCO IQ2_XS | 11,482 GB | 3,33 | 0,109842 | 89,93% | 6/7 | `Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS.gguf` |
| GSQ-RCO IQ2_XXS | 10,672 GB | 3,09 | 0,138154 | 88,70% | 6/7 | `Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XXS.gguf` |

Las mediciones se realizaron sobre WikiText-2 (80x512), chat con plantilla (40x512) y texto reservado (40x512) con los parametros `-ngl 99 -fa on -fit off`. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,7 GB (IQ2_XXS) hasta 14,1 GB (Q3_K_XL) para los pesos de texto, mas 2,055 GB del proyector visual Q8_0 si se usa entrada de imagen; el total con vision oscila entre unos 12,7 GB y 16,2 GB.
- GPU recomendadas: NVIDIA H200 para las mediciones de referencia publicadas; para despliegue practico, GPUs con 16 GB o mas de VRAM permiten las variantes IQ2 e IQ3, y GPUs con 24 GB (RTX 4090, RTX 3090) permiten Q3_K_XL con vision.
- Compatibilidad con GPU de consumo: si, en GPUs de 12-16 GB con cuantizaciones IQ2_XXS o IQ2_XS (sin vision o con margen limitado) y en GPUs de 24 GB con Q3_K_XL.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj` para multimodal, `-ngl 99 -fa on --jinja -c 8192`; el repositorio esta etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles; la model card menciona aceleracion mediante decodificacion especulativa en hardware de consumo compatible, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (esta ficha) | ~29,6B | 1M+ | Texto, imagen, video | Apache 2.0 | GGUF |
| Muse-Glimmer-1.5-30B (BF16, modelo base) | ~29,6B | 1M+ | Texto, imagen, video | Apache 2.0 | BF16 |
| Muse-Glimmer-1.0 | No disponible | No disponible | No disponible | Apache 2.0 (segun modelo base) | No disponible |

No se dispone en la informacion proporcionada de datos comparativos frente a modelos de terceros de tamano similar; la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos publicos y de terceros, es esperable la presencia de sesgos no cuantificados.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en contextos muy largos.
- Limitaciones de contexto o idioma: el contexto de 1M+ tokens puede degradar la calidad en los extremos de la ventana; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0, pero los pesos heredan ademas la politica de uso del modelo base (`USAGE_POLICY.md`), que debe revisarse antes de uso comercial.
- Las cuantizaciones por debajo de 4,5 bpw estan pensadas para entornos con memoria limitada y presentan mayor deriva frente a BF16 (KL medio de hasta 0,138 en IQ2_XXS).
- El soporte nativo de Muse Glimmer 1.5 en motores upstream es temporalmente incompleto; la model card remite a una guia de inicio del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper adicional referenciado en tags: https://arxiv.org/abs/2609.19969
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
