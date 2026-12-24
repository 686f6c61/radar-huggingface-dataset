# Xylolabs/granite-4.2-8b-MLX-4bit

## Resumen

Xylolabs/granite-4.2-8b-MLX-4bit es una cuantizacion en 4 bits para MLX (Apple Silicon) del modelo base ibm-granite/granite-4.2-8b de IBM, publicada por Xylolabs. La ficha corresponde al artefacto cuantizado, no al modelo original: se distribuye como un repositorio de 6,5 GB en formato safetensors con libreria mlx, pensado para ejecucion local en Mac mediante ml-explore/mlx-lm.

El aporte concreto de esta variante es su esquema de cuantizacion mixta (4, 6 y 8 bits con cuantizacion affine por grupos de 64 y normas, escalas y sesgos en BF16), que busca reducir el tamano de pesos manteniendo la fidelidad respecto a la referencia BF16. El autor publica metricas de divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2 y prosa reservada, lo que permite evaluar el coste de la cuantizacion de forma cuantitativa.

Es relevante ahora porque granite-4.2-8b es un modelo de texto de 8.000 millones de parametros, y esta cuantizacion permite ejecutarlo en equipos Apple Silicon con 16 GB de memoria unificada, con la ventaja de tratar sobre arquitectura MLX nativa y con licencia Apache 2.0. La informacion disponible no detalla el numero de tokens de entrenamiento ni los idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base ibm-granite/granite-4.2-8b; detalles no disponibles) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card (en memoria unificada Apple Silicon) |
| Tipos de cuantizacion | 4-bit, 6-bit y 8-bit mixta, cuantizacion affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La model card de la cuantizacion no describe la arquitectura del modelo base; unicamente indica que deriva de ibm-granite/granite-4.2-8b (revision a7042144) y que es una cuantizacion con relacion "quantized". La model card del artefacto documenta el metodo de compresion: cuantizacion mixta de 4, 6 y 8 bits con cuantizacion affine por grupos de 64 elementos y parametros de normalizacion, escalas y sesgos en BF16, orientada a MLX y ejecutable con ml-explore/mlx-lm. Se ofrece una variante paralela de 8 bits (Xylolabs/granite-4.2-8b-MLX-8bit) para comparar fidelidad y tamano.

No hay informacion disponible sobre el corpus de entrenamiento del modelo base, el numero de tokens, ni sobre fases de RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan innovaciones como decodificacion especulativa, atencion lineal o modos de pensamiento.

## Capacidades

- Generacion de texto en modo conversacional (pipeline tag: text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: capacidades atipicas del modelo base, no documentadas en la informacion disponible.
- Soporte de tool calling o function calling: no disponible en la model card del artefacto.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (campos de idiomas vacios).
- Capacidades especiales (vision, audio, modo de pensamiento): no disponibles.
- Ejecucion local en Apple Silicon via MLX con la orden `mlx_lm.generate --model Xylolabs/granite-4.2-8b-MLX-4bit --prompt "Hello"`.

## Casos de uso

- Asistencia de texto local en portatiles Mac: el modelo puede ejecutarse en MacBook Air con 16 GB de memoria unificada y 32K de contexto, lo que permite usarlo para redaccion de correos, resumenes y edicion de documentos sin conexion.
- Prototipado rapido de aplicaciones conversacionales: la variante MLX permite iterar sobre prompts y flujos conversacionales en equipos de desarrollo Apple Silicon sin GPU dedicada ni servidores.
- Chat interno de bajo coste: con licencia Apache 2.0 y 6,55 GB de pesos, se puede desplegar en mac mini o Mac Studio como asistente de soporte en una pequena red interna.
- Procesado de documentos largos: el contexto de 32K documentado en la tabla de hardware permite ingerir contratos o informes largos en una sola llamada en entornos con 16-24 GB de memoria.
- Evaluacion comparativa de cuantizacion: las metricas KL y acuerdo top-1 publicadas permiten usar este modelo como referencia para medir el impacto de cuantizaciones en un pipeline de ML en MAC.
- Generacion de texto en entornos sin GPU NVIDIA: equipos Mac con 16 GB o mas ejecutan el modelo via mlx-lm y sirven de alternativa frente a despliegues CUDA.
- Punto de partida para ajuste fino o destilacion locales: al mantener los pesos en safetensors y MLX, el modelo se puede usar como base en experimentos de investigacion con recursos limitados.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixta, affine g=64, BF16 normas/escalas/sesgos) | 6,55 GB | 0,081666 | 90,02 % | 0,044837 | 91,72 % |
| Xylolabs MLX 8-bit | 9,34 GB | 0,0094806 | 97,12 % | 0,0042579 | 97,50 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- La tabla de hardware de la model card indica que la variante 4-bit cabe en equipos Apple Silicon desde 16 GB de memoria unificada (MacBook Air, Mac mini) con contexto de 32K; tambien se lista en configuraciones de 24, 36, 48, 64, 128 y 256 GB (MacBook Pro, Mac Studio, Mac Studio Ultra).
- Tamano de pesos: 6,55 GB, lo que deja margen para KV cache y contexto de 32K en 16 GB.
- GPU recomendadas: gama Apple Silicon (M1/M2/M3/M4 y derivados); no hay datos de hardware NVIDIA porque el formato es MLX.
- Opciones de despliegue: ml-explore/mlx-lm (orden `mlx_lm.generate` indicada por el autor) y la guia de Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-MLX-4bit | No disponible (8b segun nombre; recuento no verificado) | 32K | KL 0,0817 / top-1 90,02 % en WikiText-2 vs BF16 | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/granite-4.2-8b-MLX-8bit | No disponible (misma base) | No disponible | KL 0,00948 / top-1 97,12 % en WikiText-2 vs BF16 | Apache 2.0 | Hugging Face (MLX) |
| ibm-granite/granite-4.2-8b | No disponible | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo base ni de la cuantizacion; se recomienda realizar una evaluacion propia antes de uso en produccion.
- La cuantizacion 4-bit introduce perdida de fidelidad medible (KL 0,0817 y top-1 90,02 % en WikiText-2 frente a BF16); para tareas sensibles a la precision, la variante 8-bit reduce la divergencia a 0,00948 y el top-1 a 97,12 %.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento correcto en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar la atribucion y el aviso de licencia.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir necesidades de memoria a partir de la etiqueta del nombre.
- La ejecucion esta limitada a Apple Silicon con MLX; en hardware NVIDIA se requiere otra distribucion del modelo base.
- No hay disponible informacion sobre tool calling, agentes ni capacidades multilingues del modelo base en el artefacto publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-8b-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (referencia de assets): https://github.com/XylolabsInc/tensix-bfp-gptq
