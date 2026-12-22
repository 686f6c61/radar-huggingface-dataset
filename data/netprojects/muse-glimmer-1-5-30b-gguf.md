# netprojects/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la distribucion cuantizada en formato GGUF del modelo Muse-Glimmer-1.5-30B de Meta, publicada por NetProjects para su uso con llama.cpp. El modelo base es un transformer denso de 30.000 millones de parametros (27.854.794.240 segun los metadatos del Hub) disenado especificamente para tareas de programacion y flujos agente, con un limite de contexto de 1 millon de tokens y esfuerzo de razonamiento ajustable. Esta version GGUF anade soporte de entrada de imagen (pipeline image-text-to-text) y tool calling, y se publica bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que NetProjects ofrece una matriz de cuantizaciones muy granular (desde IQ2_XXS de 10,7 GB hasta Q8_0 de 29,6 GB) con metricas propias de fidelidad frente al BF16 original (porcentaje de mismo siguiente token y divergencia KL sobre documentos), lo que permite elegir el equilibrio entre calidad y memoria para hardware de consumo. Ademas, incluye archivos mmproj para vision y un drafter DFlash-2 para decodificacion especulativa que, segun el autor, casi duplica el throughput en tareas de codigo.

El repositorio ocupa 177,1 GB y acumula 15.301 descargas en el momento de la consulta. No se dispone de datos sobre idiomas soportados ni de resultados de benchmarks estandar publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 27.854.794.240 (30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (limite del modelo base) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_M, IQ3_XXS, Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0; mmproj en BF16, Q8_0 y Q4_K_M; drafter DFlash-2 en Q4_K_M y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros orientado a codigo y trabajo agente, con esfuerzo de razonamiento configurable y ventana de contexto de 1M tokens. Esta publicacion no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO; esos datos corresponderian al modelo base de Meta, no detallados en la model card proporcionada.

La contribucion tecnica de esta publicacion es el proceso de cuantizacion: conversion a BF16 GGUF desde los pesos oficiales (revision `4bc2b40`) con el conversor de llama.cpp, una matriz de importancia propia (`imatrix.gguf`) construida con texto general, codigo y respuestas generadas por el propio modelo, y la receta propietaria "LayerFit" aplicada a las variantes IQ2_XXS, IQ2_M, IQ3_XXS, Q3_K_XL, Q4_K_M y Q4_K_XL. Los layouts de tensor de esas variantes parten de los archivos de Unsloth para este mismo modelo. Se incluye ademas un drafter DFlash-2 (convertido desde `meta-models/Muse-Glimmer-1.5-30B-assistant`, revision `f8417c1`) para decodificacion especulativa, que anade unos 2 GB de memoria adicional.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas.
- Generacion y edicion de codigo, con enfasis declarado en programacion y tareas agente.
- Razonamiento con esfuerzo ajustable (nivel de razonamiento configurable).
- Entrada de imagen: el modelo acepta imagenes junto con texto mediante los archivos mmproj (pipeline image-text-to-text). Las pruebas del autor cubren conteo, formas, graficos, una factura, codigo y una tarjeta de embarque.
- Tool calling / function calling: soportado y verificado en cada archivo cuantizado.
- Flujos agente y razonamiento multi-paso (orientacion declarada del modelo base).
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y repositorios de codigo.
- Decodificacion especulativa mediante el drafter DFlash-2, con ganancias de velocidad de aproximadamente 1,5x a 2,2x segun la tarea.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y editar codigo con tool calling integrado, ejecutandose en llama.cpp sobre un portatil o estacion de trabajo con 32-48 GB de memoria unificada o VRAM. La cuantizacion Q4_K_XL (15,7 GB) es la recomendada por el autor y mantiene un 93,6% de coincidencia de siguiente token respecto al BF16.
- Agente de edicion de repositorios: con 1M tokens de contexto y soporte de tool calling, puede cargar archivos, inspeccionar un proyecto y aplicar cambios multi-paso en pipelines de desarrollo asistido.
- Atencion al cliente con vision: la combinacion de mmproj y contexto largo permite gestionar conversaciones multi-turno donde el usuario adjunta capturas, facturas o formularios; las pruebas del autor muestran 14/14 aciertos en preguntas visuales con todos los proyectores.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar contratos, informes o libros completos en una sola pasada, con decodificacion especulativa para reducir la latencia en tareas de explicacion (47 tok/s frente a 32 tok/s sin drafter).
- Generacion estructurada de JSON y salidas de API: el modelo mantiene 58 tok/s con drafter en tareas JSON, lo que lo hace apto para backends que necesitan respuestas estructuradas con baja latencia.
- Despliegue en hardware de consumo: las variantes IQ2_XXS (10,7 GB) e IQ2_M (12,3 GB) caben en Macs de 18 GB, y Q3_K_XL (14,1 GB) o Q4_K_XL (15,7 GB) en equipos de 24-32 GB, permitiendo inferencia local sin GPU dedicada de datacenter.
- Evaluacion de fidelidad de cuantizaciones: los datos de KL y coincidencia de siguiente token publicados permiten a investigadores comparar recetas de cuantizacion sobre un mismo modelo sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona metricas propias de fidelidad de cuantizacion y de velocidad con decodificacion especulativa:

| Archivo | Tamano | Mac compatible | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL en documentos |
|---|---|---|---|---|---|
| LayerFit-IQ2_XXS | 10,7 GB | 18 GB | 87,8% | 88,0% | 0,1031 |
| LayerFit-IQ2_M | 12,3 GB | 18 GB | 91,5% | 90,0% | 0,0709 |
| LayerFit-IQ3_XXS | 13,1 GB | 24 GB | 91,9% | 91,2% | 0,0451 |
| LayerFit-Q3_K_XL | 14,1 GB | 24 GB | 92,7% | 92,3% | 0,0387 |
| LayerFit-Q4_K_M | 16,9 GB | 32 GB | 94,5% | 94,8% | 0,0184 |
| LayerFit-Q4_K_XL (recomendado) | 15,7 GB | 32 GB | 93,6% | 94,3% | 0,0223 |
| Q5_K_M | 19,2 GB | 36 GB | 95,8% | 96,7% | 0,0070 |
| Q6_K | 22,9 GB | 48 GB | 98,0% | 98,2% | 0,0021 |
| Q8_0 | 29,6 GB | 64 GB o mas | 98,8% | 99,4% | 0,0003 |

Las metricas se comparan con la version BF16 de Meta en llama.cpp sobre texto no usado para crear los archivos; un KL menor indica mayor cercania al original.

Rendimiento con decodificacion especulativa (LayerFit-Q4_K_XL en MacBook Pro M5 Max, drafter Q4_K_M de 1,6 GB):

| Tarea | Sin drafter | Con drafter |
|---|---|---|
| Edicion de codigo | 32 tok/s | 69 tok/s |
| Escritura de codigo | 34 tok/s | 62 tok/s |
| JSON | 32 tok/s | 58 tok/s |
| Relato | 32 tok/s | 48 tok/s |
| Explicacion | 32 tok/s | 47 tok/s |

Vision: los tres proyectores (BF16 3,9 GB, Q8_0 2,1 GB recomendado, Q4_K_M 1,3 GB) obtienen 14/14 en el conjunto de preguntas visuales del autor.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: entre 10,7 GB (IQ2_XXS) y 29,6 GB (Q8_0) para los pesos, mas memoria para el contexto KV (la ventana de 1M tokens requiere planificacion adicional; el ejemplo de ejecucion usa `-c 32768`).
- Vision: anadir 1,3 GB (mmproj Q4_K_M), 2,1 GB (Q8_0 recomendado) o 3,9 GB (BF16).
- Decodificacion especulativa: anadir unos 2 GB para el drafter DFlash-2 Q4_K_M (1,6 GB) o 3,0 GB para Q8_0.
- GPU recomendadas: el autor prueba en MacBook Pro M5 Max con memoria unificada; no se publican pruebas en A100, H100 ni RTX 4090. Por tamano, Q4_K_XL (15,7 GB) cabe en GPUs de 24 GB como RTX 4090 o A5000 con contexto moderado, y las variantes Q6_K/Q8_0 requieren 48-64 GB (A6000, A100 80GB, H100).
- Cabe en GPU de consumo: si, desde IQ2_XXS (10,7 GB) en GPUs de 12-16 GB, hasta Q4_K_XL en GPUs de 24 GB, siempre que el contexto no consuma el margen restante.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `--jinja`, `-ngl 99` y `-fa on`. Requiere llama.cpp del 18 de diciembre de 2026 o posterior (probado con commit `f35cbcac`). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 32-34 tok/s sin drafter y 47-69 tok/s con drafter en MacBook Pro M5 Max segun tarea; no hay datos para otras plataformas.
- Parametros de muestreo recomendados por Meta: temperature 1.0, top-p 0.95, top-k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (NetProjects) | 30B denso | 1M tokens | Si (mmproj) | Si | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B (Meta, base) | 30B denso | 1M tokens | Si (pipeline image-text-to-text) | Si | Apache 2.0 | Pesos oficiales en Hugging Face |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B denso | 1M tokens | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes ni con modelos de otros fabricantes de tamano similar en la informacion proporcionada. La diferencia documentada entre esta publicacion y la de Unsloth es la receta de cuantizacion (LayerFit e imatrix propia) y la inclusion de drafter DFlash-2 y proyectores multimodales cuantizados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en tareas de codigo o datos factuales.
- Limitaciones de contexto o idioma: el limite de 1M tokens es del modelo base, pero el ejemplo de ejecucion usa 32K tokens; contextos muy largos incrementan el consumo de memoria KV. Los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base de Meta y de los archivos derivados de Unsloth (layouts de tensor) antes de redistribuir.
- Dependencia de version: requiere llama.cpp del 18 de diciembre de 2026 o posterior; versiones anteriores pueden no cargar los archivos correctamente.
- Calidad en cuantizaciones bajas: IQ2_XXS e IQ2_M pierden entre un 8% y un 12% de coincidencia de siguiente token y presentan KL de 0,07-0,10, lo que puede degradar tareas de razonamiento o codigo complejo.
- Vision: las pruebas del autor son un conjunto pequeno (14 preguntas); el rendimiento en imagenes reales de produccion no esta validado.
- Decodificacion especulativa: el drafter anade memoria y requiere flags especificos (`--spec-type draft-dflash2`, `--spec-draft-n-max 4`); las ganancias medidas son en Apple Silicon y pueden variar en otras plataformas.
- Repositorio de gran tamano (177,1 GB): la descarga completa es costosa; conviene descargar solo el archivo cuantizado y el mmproj necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente (origen del drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Web del autor: https://netprojects.com
- Archivo recomendado: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-LayerFit-Q4_K_XL.gguf
- Proyector de vision recomendado: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF/blob/main/mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf
- Drafter DFlash-2 recomendado: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF/blob/main/dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf
