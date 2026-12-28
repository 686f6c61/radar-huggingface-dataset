# Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF

## Resumen

RLDX-1.1-FT-GR1-Backbone-GGUF es una version cuantizada en formato GGUF del backbone de RLWRLD/RLDX-1.1-FT-GR1, una politica de robot basada en la arquitectura Qwen3-VL. La publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent, y su proposito concreto es permitir la extraccion de caracteristicas de la capa 17 en llama.cpp, no la generacion de texto libre ni el control completo del robot.

El modelo base cuenta con 4.732.314.112 parametros (unos 4,7 mil millones) y el repositorio ocupa 31,6 GB en total, incluyendo las distintas variantes de cuantizacion. Se ofrece como backbone aislado, lo que significa que los cabezales de politica del robot no estan incluidos: para la politica completa el autor remite a una version aparte. La relevancia inmediata es practica: permite ejecutar en hardware modesto el extractor de caracteristicas de un modelo multimodal orientado a robotica, con metricas de fidelidad frente al backbone en BF16.

La licencia es RLWRLD Model License v2.0, de uso no comercial sin permiso escrito, mientras que los componentes heredados de Qwen3-VL permanecen bajo Apache-2.0. Es, por tanto, una ficha orientada a investigacion y evaluacion, no a despliegue comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3-VL (transformer multimodal con soporte de vision), etiquetado como backbone-only para extraccion de caracteristicas |
| Parametros totales | 4.732.314.112 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la model card; la documentacion de hardware menciona 32K de contexto para Q8_0 en 12 GB de VRAM |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | RLWRLD Model License v2.0 (no comercial sin permiso escrito); componentes Qwen3-VL bajo Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecars mmproj en Q8_0 y BF16 e imatrix |

## Arquitectura y entrenamiento

El modelo es un backbone de Qwen3-VL, es decir, un transformer multimodal que procesa entradas de texto y vision y produce representaciones internas. En esta publicacion se exporta como modelo de extraccion de caracteristicas con pesas cuantizadas en GGUF, pensadas para ejecutarse en llama.cpp con soporte `qwen3vl`. El autor especifica que la extraccion de caracteristicas se realiza en la capa 17 y que existen 12 sondas de embedding evaluadas en esa capa para medir fidelidad frente al modelo en BF16.

La cuantizacion se apoya en una matriz de importancia (`RLDX-1.1-FT-GR1-Backbone.imatrix.gguf`) y se acompana de sidecars multimodales `mmproj-RLDX-1.1-FT-GR1-Backbone-{Q8_0,BF16}.gguf` de 0,75 GB y 1,16 GB respectivamente. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo original paso por RLHF o DPO; el refinamiento fino (FT) corresponde al modelo base y no se describe en esta ficha. Tampoco consta el uso de decodificacion especulativa ni de atencion lineal.

## Capacidades

- Extraccion de caracteristicas de la capa 17 mediante llama.cpp con `--embeddings --pooling mean`.
- Procesamiento multimodal: los sidecars `mmproj` permiten incorporar entradas de imagen al backbone.
- Compatibilidad con el servidor de llama.cpp (`llama-server`) y con endpoints compatibles.
- Doble cuantizacion de las propias representaciones y pooling configurable (mean pooling indicado en el ejemplo oficial).
- Base para sistemas de robotica: el backbone alimenta una politica de robot publicada por separado, no incluida en este repositorio.
- Generacion conversacional: la model card incluye la etiqueta `conversational`, pero el repositorio se distribuye como backbone-only para extraccion de caracteristicas; no se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Extraccion de embeddings en local para pipelines de investigacion: el modelo puede generar representaciones de la capa 17 y ejecutarse con `llama-server --embeddings --pooling mean`, lo que permite integrarlo en scripts propios de analisis sin depender de APIs externas.
- Evaluacion de fidelidad de cuantizaciones: las tablas de KL y de similitud coseno de embeddings permiten elegir el nivel de cuantizacion adecuado a la memoria disponible y replicar los experimentos de precision contra BF16.
- Recuperacion visual para robotica de bajo consumo: al combinar el backbone con los sidecars `mmproj`, se pueden obtener representaciones de imagenes de camara y usarlas como entrada de heuristicas o controladores ligeros en laboratorios sin GPU de gran formato.
- Prototipado de politicas de robot en entornos simulados: el backbone preentrenado sirve como extractor congelado sobre el que entrenar cabezales de accion propios, antes de pasar a un modelo de politica completo.
- Sistemas de busqueda multimodal sobre corpus propios: usando los embeddings de capa 17 y almacenes vectoriales locales, es posible indexar imagenes y textos y consultar por similitud sobre una GPU de 12 GB.
- Experimentacion en servidores de bajo presupuesto: con `Q4_K_M` (2,957 GB) o `IQ4_XS` (2,714 GB) se puede levantar un servidor de embeddings equilibrado para pruebas de integracion y evaluaciones internas, aceptando la perdida de precision documentada (KL medio de 0,04776 y 0,06108 respectivamente).

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion medidas en NVIDIA H200 con llama.cpp (`-ngl 99`) frente al backbone en BF16 sobre WikiText-2, chat, texto reservado y 12 sondas de embedding de capa 17.

| Cuantizacion | Tamano | Mean KL | Capa 17 cos (nRMSE) |
|---|---:|---:|---:|
| Xylolabs Q8_0 | 5.035 GB | 0.00783 | 0.99997 (0.0081) |
| Xylolabs Q6_K | 3.888 GB | 0.01061 | 0.99997 (0.0078) |
| Xylolabs Q5_K_M | 3.409 GB | 0.01753 | 0.99993 (0.0115) |
| Xylolabs Q4_K_M | 2.957 GB | 0.04776 | 0.99976 (0.0212) |
| Xylolabs IQ4_NL | 2.840 GB | 0.05943 | 0.99967 (0.0245) |
| Xylolabs IQ4_XS | 2.714 GB | 0.06108 | 0.99968 (0.0243) |
| Xylolabs Q3_K_M | 2.464 GB | 0.14103 | 0.99924 (0.0373) |
| Xylolabs IQ3_M | 2.349 GB | 0.20062 | 0.99889 (0.0451) |
| Xylolabs IQ3_XXS | 2.044 GB | 0.37935 | 0.99785 (0.0631) |
| Xylolabs Q2_K | 2.010 GB | 0.41908 | 0.99728 (0.0718) |

Las variantes por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS y Q2_K) estan indicadas para entornos con memoria limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 2,0 GB de pesos con Q2_K hasta 5,035 GB con Q8_0, mas el sidecar `mmproj` de 0,75 GB (Q8_0) o 1,16 GB (BF16) y el margen de contexto.
- El autor indica que Q8_0 cabe en una GPU de 12 GB con contexto de 32K.
- GPU recomendadas: no se publica una lista oficial; las pruebas de precision se hicieron en NVIDIA H200. Por tamano, las variantes Q4_K_M e IQ4_XS son las mas adecuadas para GPU de consumo de 8 a 12 GB.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con cuantizaciones de 4 bits o inferiores, y en 12 GB con Q8_0 segun la model card.
- Opciones de despliegue: llama.cpp (`llama-server --embeddings --pooling mean`) y variantes compatibles; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso documentado |
|---|---|---|---|---|---|
| Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF | 4,73 B | no disponible (32K mencionado en notas de hardware) | GGUF | RLWRLD Model License v2.0 (no comercial) | Extraccion de caracteristicas de capa 17 en llama.cpp |
| RLWRLD/RLDX-1.1-FT-GR1 | no disponible | no disponible | no disponible | RLWRLD Model License v2.0 | Modelo base completo del backbone |
| Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix | no disponible | no disponible | no disponible | RLWRLD Model License v2.0 | Politica de robot completa |
| Qwen3-VL (componentes heredados) | no disponible | no disponible | no disponible | Apache-2.0 | Componentes base originales |

Los datos de parametros, contexto y rendimiento de los modelos comparables no estan publicados en la informacion disponible. No se dispone de comparativas de rendimiento con otras familias de backbone multimodal.

## Limitaciones y advertencias

- Licencia: RLWRLD Model License v2.0, no comercial sin permiso escrito; verificar el alcance antes de cualquier uso en produccion o comercial.
- El repositorio contiene solo el backbone para extraccion de caracteristicas; no incluye los cabezales necesarios para la politica completa de robot.
- No se documentan los idiomas soportados ni datos de sesgo o alucinacion para este backbone.
- Requiere una version de llama.cpp con soporte `qwen3vl` y los sidecars `mmproj` e `imatrix`; sin ellos la ejecucion puede fallar o degradarse.
- Las cuantizaciones por debajo de 4,5 bpw pierden bastante fidelidad (KL medio de 0,14 a 0,42), lo que se traslada a embeddings menos precisos.
- Los datos de evaluacion se limitan a fidelidad de cuantizacion; no hay evidencia publicada de calidad de tarea aguas abajo.
- El proyecto es comunitario e independiente; las marcas de Tenstorrent no implican afiliacion ni respaldo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-FT-GR1
- Version de politica de robot: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/rldx-1.1-ft-gr1-backbone-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de habilitadores de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia y avisos: LICENSE.md, LICENSE-APACHE-2.0, NOTICE, BENCHMARKS.md y accuracy-by-size.csv (en el repositorio del modelo)
