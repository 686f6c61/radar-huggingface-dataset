# netprojects/Muse-Glimmer-1.5-30B-GGUF

## Resumen
Muse Glimmer 1.5 30B · GGUF es la version cuantizada en formato GGUF del modelo denso Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects para su uso con llama.cpp. El modelo base cuenta con 30.000 millones de parametros (27.854.794.240 segun los metadatos del Hub), una ventana de contexto de 1 millon de tokens, esfuerzo de razonamiento ajustable y capacidades multimodales de imagen a texto, ademas de soporte de llamadas a herramientas.

El repositorio distribuye mas de una docena de cuantizaciones (desde IQ2_XXS de 10,7 GB hasta Q8_0 de 29,6 GB), incluyendo recetas LayerFit e imatrix propias del publicador, junto con tres ficheros mmproj para el codificador visual. La relevancia practica reside en que permite ejecutar un modelo de 30B con vision y contexto muy largo en hardware de consumo: la variante LayerFit-Q4_K_M ocupa 16,9 GB y cabe en equipos con 32 GB de memoria unificada, con una fidelidad declarada del 98,89 % respecto al modelo original.

La licencia Apache 2.0 facilita el uso comercial, y las metricas de fidelidad publicadas (comparacion token a token y divergencia KL frente a BF16) permiten elegir la cuantizacion segun el presupuesto de memoria disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B de Meta) |
| Parametros totales | 27.854.794.240 (30B nominales, metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | IQ2_XXS, IQ2_M, IQ3_XXS, Q3_K_XL, IQ4_XS, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q6_K_XL, Q8_0, en variantes LayerFit; codificador visual mmproj en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 258,6 GB (todas las variantes) |
| Receta de cuantizacion | LayerFit, imatrix, dflash |
| Etiquetas de pipeline | image-text-to-text, conversational |

## Arquitectura y entrenamiento
Muse Glimmer 1.5 es un modelo denso de 30B parametros orientado a programacion y tareas de agente, con razonamiento de esfuerzo ajustable y ventana de contexto de 1.000.000 de tokens. El modelo integra un codificador visual que convierte el pipeline en image-text-to-text; en llama.cpp se carga como fichero mmproj separado del fichero de pesos. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens empleados ni si hubo fases de RLHF o DPO.

La innovacion principal de esta publicacion es la receta de cuantizacion LayerFit, que produce ficheros mas cercanos al modelo BF16 a igual tamano: LayerFit-IQ4_XS (15,7 GB) y LayerFit-Q4_K_XL (15,7 GB) ofrecen, respectivamente, un 94,1 % y un 93,6 % de coincidencia en el siguiente token sobre las propias respuestas del modelo, frente a variantes que comparten tamano. Las etiquetas indican soporte de decodificacion especulativa con dflash. Las comparaciones se realizaron en llama.cpp (commit `f35cbcac`) sobre 24 ventanas de 512 tokens de documentos y 9 ventanas de respuestas propias del modelo.

Las variantes de mas calidad alcanzan un 99,4 % de coincidencia en el siguiente token sobre documentos (Q8_0) con una divergencia KL de 0,0003. Los ficheros tienen capacidades de imagen y de llamadas a herramientas verificadas: el codificador mmproj Q8_0 (2,1 GB) y el Q4_K_M (1,3 GB) responden correctamente 14 de 14 preguntas de imagen, que cubren conteo, formas, graficos, una factura, codigo y una tarjeta de embarque.

## Capacidades
- Generacion de texto conversacional con razonamiento de esfuerzo ajustable.
- Programacion: el modelo base esta disenado para tareas de codigo segun la model card.
- Matematicas: 47-48 aciertos sobre 50 preguntas fijas de GSM8K a esfuerzo de razonamiento bajo, con decodificacion voraz y hasta 700 tokens por respuesta.
- Vision: entrada de imagenes (image-text-to-text) mediante ficheros mmproj compatibles.
- Llamadas a herramientas y funcionamiento como agente, segun las etiquetas del repositorio.
- Contexto muy largo de hasta 1 millon de tokens, adecuado para documentos extensos.
- Decodificacion especulativa mediante dflash y compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso
- Atencion al cliente automatizada: la ventana de 1M tokens permite arrastrar historiales e informacion de cuenta extensos en conversaciones multi-turno sin truncar.
- Asistente de programacion local: el modelo esta orientado a codigo y soporta llamadas a herramientas, por lo que puede integrarse en flujos de edicion asistida y automatizacion de tareas de desarrollo.
- Analisis de documentos con imagen y texto: un mismo fichero junto con el mmproj procesa facturas, graficos y formularios; el mmproj Q4_K_M de 1,3 GB reduce el coste de memoria.
- Despliegue en portatiles Apple Silicon: LayerFit-IQ2_M (12,3 GB) o LayerFit-Q4_K_M (16,9 GB) caben en equipos de 18 GB y 32 GB respectivamente segun la tabla del autor.
- Agente con acceso a herramientas en entornos sin GPU dedicada: las cuantizaciones IQ2/IQ3 de 10,7 a 14,1 GB pueden ejecutarse en CPU mediante llama.cpp para orquestacion de tareas.
- Evaluacion de cuantizaciones en investigacion: las metricas publicadas de coincidencia de siguiente token y KL permiten reproducir el compromiso tamano-fidelidad como banco de pruebas de metodos de cuantizacion.
- Resumen y busqueda sobre corpus prolongados: el millon de tokens de contexto habilita carga directa de libros, actas o expedientes sin recuperacion por fragmentos.

## Benchmarks y rendimiento
Fidelidad frente al modelo BF16, segun la model card (coincidencia del siguiente token y divergencia KL):

| Fichero | Tamano | Siguiente token (respuestas propias) | Siguiente token (documentos) | KL (propios) | KL (documentos) | Matematicas (de 50) |
|---|---|---|---|---|---|---|
| LayerFit-IQ2_XXS | 10,7 GB | 90,1 % | 88,3 % | 0,1340 | 0,1002 | 47 |
| LayerFit-IQ2_M | 12,3 GB | 91,5 % | 90,0 % | 0,0977 | 0,0709 | 48 |
| LayerFit-IQ3_XXS | 13,1 GB | 92,2 % | 92,0 % | 0,0704 | 0,0453 | 48 |
| LayerFit-Q3_K_XL | 14,1 GB | 92,7 % | 92,3 % | 0,0579 | 0,0387 | 48 |
| LayerFit-IQ4_XS (recomendado) | 15,7 GB | 94,1 % | 94,8 % | 0,0397 | 0,0204 | 47 |
| LayerFit-Q4_K_M | 16,9 GB | 94,5 % | 94,8 % | 0,0383 | 0,0184 | 48 |
| LayerFit-Q5_K_M | 18,5 GB | 96,0 % | 97,0 % | 0,0186 | 0,0070 | 48 |
| Q6_K | 22,9 GB | 98,0 % | 98,2 % | 0,0088 | 0,0021 | 47 |
| Q6_K_XL | 23,5 GB | 98,0 % | 98,5 % | 0,0071 | 0,0017 | 47 |
| Q8_0 | 29,6 GB | 98,8 % | 99,4 % | 0,0032 | 0,0003 | 48 |
| LayerFit-Q4_K_XL (fichero antiguo) | 15,7 GB | 93,6 % | 94,3 % | 0,0427 | 0,0223 | 48 |

Resultados de vision (ficheros mmproj): BF16 (3,9 GB), Q8_0 (2,1 GB) y Q4_K_M (1,3 GB) obtienen 14/14 preguntas de imagen correctas.

No se han publicado resultados de MMLU, HumanEval u otros benchmarks estandar del modelo base en la informacion disponible. El autor advierte que las pruebas propias son pequenas, por lo que diferencias de uno o dos aciertos no son significativas.

## Requisitos de hardware
- VRAM o memoria unificada minima: 10,7 GB para LayerFit-IQ2_XXS, que el autor indica como compatible con equipos de 18 GB, hasta 29,6 GB para Q8_0, que requiere 64 GB o mas.
- Recomendado para consumo: LayerFit-IQ4_XS o LayerFit-Q4_K_M (15,7-16,9 GB) en equipos de 32 GB; Q3_K_XL (14,1 GB) en equipos de 24 GB.
- Codificador visual adicional: entre 1,3 GB (Q4_K_M) y 3,9 GB (BF16) segun el mmproj elegido.
- Cabe en GPUs de consumo con 16 GB solo en cuantizaciones IQ2/IQ3 y con margen limitado para el contexto; en 24 GB caben Q3/Q4; para contexto completo de 1M tokens se necesita memoria adicional para la cache KV.
- Despliegue: llama.cpp es el runtime oficial del formato; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16, Meta) | 30B densos | 1M tokens | Apache 2.0 | Original BF16 | Referencia de fidelidad frente a la que se mide esta publicacion |
| Muse-Glimmer-1.5-30B-LayerFit-Q4_K_M (esta publicacion) | 30B densos | 1M tokens | Apache 2.0 | GGUF 16,9 GB | 94,5-94,8 % de coincidencia de siguiente token |
| Muse-Glimmer-1.5-30B-Q8_0 (esta publicacion) | 30B densos | 1M tokens | Apache 2.0 | GGUF 29,6 GB | 98,8-99,4 % de coincidencia, KL 0,0003 |

No se han identificado modelos comparables de terceros en la informacion disponible.

## Limitaciones y advertencias
- Las metricas de fidelidad del publicador se basan en muestras pequenas (9 ventanas de respuestas propias y 24 de documentos; 50 preguntas de GSM8K), por lo que las diferencias de uno o dos puntos no son concluyentes.
- El autor crea los ficheros entre el 19 y el 24 de diciembre de 2026 y no hay revision independiente de seguridad mas alla de QuantMark.
- El modelo base puede alucinar y no se dispone de informacion sobre sesgos, idiomas soportados ni calidad multilingue.
- La cuantizacion introduce degradacion: por debajo de Q4 la coincidencia de siguiente token cae al 88-92 % y la KL aumenta en un orden de magnitud.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse tambien la del modelo base y la eventual existencia de condiciones adicionales no reflejadas en la informacion disponible.
- El repositorio ocupa 258,6 GB; conviene descargar solo los ficheros necesarios.
- La codificacion especulativa (dflash) puede requerir una version concreta de llama.cpp; la comparativa se hizo con el commit `f35cbcac`.

## Enlaces
- Repositorio GGUF: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Ficheros antiguos: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF/tree/older-files
- QuantMark: https://kindlingai.github.io/quantmark/models/muse-glimmer-30b/
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Web del publicador: https://netprojects.com
- Local LLM Leaderboard: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard
