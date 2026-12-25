# Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF

## Resumen

RLDX-1.1-FT-GR1-Backbone-GGUF es una cuantizacion en formato GGUF de los pesos "backbone-only" del modelo RLWRLD/RLDX-1.1-FT-GR1, publicada por Xylolabs. Se trata de la parte troncal de una politica robotica multimodal construida sobre Qwen3-VL: un decodificador de 18 capas y una torre de vision de 27 bloques, sin las cabezas especificas de politica. El modelo esta pensado para extraccion de caracteristicas con llama.cpp, concretamente para obtener embeddings de la capa 17.

El modelo base agrupa 4.732.314.112 parametros y la familia de ficheros GGUF cubre cuantizaciones desde Q2_K (2,010 GB) hasta Q8_0 (5,035 GB), con variantes de calibracion mediante imatrix. La metodologia es una cuantizacion tipo BFP-GPTQ de Xylolabs aplicada sobre el checkpoint BF16, con evaluacion en una H200 mediante llama.cpp frente al backbone BF16 sobre WikiText-2, chat, texto reservado y 12 sondas de embeddings de la capa 17.

Es relevante en el momento actual porque permite ejecutar un backbone visio-linguistico de Qwen3-VL en infraestructura sencilla con llama.cpp (`llama-server --embeddings`), obteniendo fidelidad casi exacta en Q8_0 (coseno de 0,99997) con una reduccion de tamano sustancial respecto al BF16. La licencia RLWRLD Model License v2.0 restringe el uso comercial sin permiso escrito, mientras que los componentes heredados de Qwen3-VL permanecen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3-VL: decodificador de 18 capas y torre de vision de 27 bloques (backbone-only, sin cabezas de politica) |
| Parametros totales | 4.732.314.112 (metadatos del Hub) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS, Q2_K; calibracion con imatrix |
| Idiomas soportados | No disponible |
| Licencia | RLWRLD Model License v2.0 (no comercial sin permiso escrito); componentes Qwen3-VL heredados bajo Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con sidecars mmproj GGUF Q8_0/BF16 e imatrix GGUF |
| Tamano del repositorio | 31,6 GB |
| Pipeline declarado | feature-extraction |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL, con un decodificador de 18 capas y una torre de vision de 27 bloques. Esta publicacion conserva unicamente el backbone, de modo que los tensores asociados a las cabezas no troncales se han omitido (documentados en `OMITTED-TENSORS.tsv`). El uso previsto es la extraccion de caracteristicas en llama.cpp, tomando los embeddings de la capa 17 con pooling mean.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO y detalles del fine-tuning GR1 sobre el modelo base) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es el proceso de cuantizacion de Xylolabs (pipeline tensix-bfp-gptq), con fichero de calibracion imatrix y evaluacion cuantitativa del impacto en el backbone BF16. La validacion publicada se realizo en una NVIDIA H200 con llama.cpp (`-ngl 99`), midiendo divergencia KL media y similitud coseno de los embeddings de la capa 17.

## Capacidades

- Extraccion de embeddings de texto e imagen procedentes de la capa 17 del decodificador.
- Procesamiento multimodal visio-linguistico mediante la torre de vision de 27 bloques y los sidecars `mmproj`.
- Generacion de texto en modo conversacional (tag `conversational` y compatibilidad con endpoints).
- Integracion con llama.cpp: `llama-server --embeddings --pooling mean` y compatibilidad con la familia de herramientas LLM en formato GGUF.
- No incluye las cabezas de politica robotica, por lo que no puede ejecutar la politica completa sin el modelo complementario.
- Capacidades de tool calling, agentes, razonamiento multi-paso o thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Indexacion semantica y busqueda vectorial: extraer embeddings de la capa 17 con `llama-server --embeddings --pooling mean` y almacenarlos en una base vectorial para recuperacion de documentos o imagenes.
- Filtrado y deduplicacion near-duplicate a escala: usar la similitud coseno de embeddings con Q4_K_M (2,957 GB), cuya fidelidad de embeddings es 0,99976 frente al BF16, como umbral de duplicidad.
- Re-ranking multimodal: puntuar pares texto-imagen con las representaciones del backbone antes de pasar por un modelo generador mas grande.
- Prototipado sobre hardware de consumo: ejecutar expeirmientos de extraccion de caracteristicas en una GPU consumer con cuantizaciones Q3_K_M o IQ3_M (2,3-2,5 GB) en escenarios con restriccion de memoria.
- Sustituir el backbone original en un pipeline de investigacion sobre politicas roboticas: alimentar la capa 17 al modelo completo `Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix` o a cabezas de politica propias.
- Clasificacion de bajo coste por k-NN sobre embeddings: etiquetar imagenes o textos usando vecinos mas cercanos en el espacio de la capa 17 sin necesidad de fine-tuning.
- Base para distillation o probing: entrenar sondas lineales sobre las representaciones extraidas para tareas concretas en el dominio de robotica.

## Benchmarks y rendimiento

Evaluacion del backbone GGUF frente al backbone BF16 en NVIDIA H200 con llama.cpp (`-ngl 99`), sobre WikiText-2, chat, texto reservado y 12 sondas de embeddings de la capa 17:

| Cuantizacion | Tamano | KL media | Coseno embeddings capa 17 (nRMSE) |
|---|---:|---:|---:|
| Q8_0 | 5,035 GB | 0,00789 | 0,99997 (0,0081) |
| Q6_K | 3,888 GB | 0,01063 | 0,99997 (0,0078) |
| Q5_K_M | 3,409 GB | 0,01758 | 0,99993 (0,0115) |
| Q4_K_M | 2,957 GB | 0,04786 | 0,99976 (0,0212) |
| IQ4_NL | 2,840 GB | 0,05968 | 0,99967 (0,0245) |
| IQ4_XS | 2,714 GB | 0,06125 | 0,99968 (0,0243) |
| Q3_K_M | 2,464 GB | 0,14137 | 0,99924 (0,0373) |
| IQ3_M | 2,349 GB | 0,20126 | 0,99889 (0,0451) |
| IQ3_XXS | 2,044 GB | 0,38057 | 0,99785 (0,0631) |
| Q2_K | 2,010 GB | 0,42027 | 0,99728 (0,0718) |

Las variantes por debajo de 4,5 bits por peso (marcadas con asterisco en la model card) estan indicadas para entornos con memoria limitada. No hay resultados publicados de benchmarks tipo MMLU, HumanEval o GSM8K, ya que el modelo es un backbone de extraccion de caracteristicas. Detalle por split en `BENCHMARKS.md` y `accuracy-by-size.csv`.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente igual al tamano del fichero GGUF mas el overhead de contexto y del sidecar `mmproj` (0,75 GB en Q8_0 o 1,16 GB en BF16). Rango de pesos de 2,010 GB (Q2_K) a 5,035 GB (Q8_0).
- GPU recomendadas: H200 o A100/H100 para evaluacion de referencia; RTX 4090 o similares de 24 GB para cuantizaciones altas con contexto amplio y `mmproj`.
- GPU consumer: cabe en tarjetas de 8 GB con Q4_K_M o inferior (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB con Q3_K_M/IQ3_M); en 6 GB, limitarse a Q2_K o IQ3_XXS y reducir el contexto.
- Despliegue: llama.cpp con soporte `qwen3vl` (por ejemplo `llama-server -m RLDX-1.1-FT-GR1-Backbone-Q4_K_M.gguf --embeddings --pooling mean --port 8080`). No se documentan recetas para vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; las mediciones publicadas son de precision (KL y coseno), no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso previsto |
|---|---|---|---|---|---|
| RLDX-1.1-FT-GR1-Backbone-GGUF | 4.732.314.112 | No disponible | GGUF (llama.cpp) | RLWRLD Model License v2.0 + Apache-2.0 en componentes Qwen3-VL | Extraccion de caracteristicas (capa 17) |
| RLWRLD/RLDX-1.1-FT-GR1 | No disponible | No disponible | No disponible | No disponible | Modelo base completo |
| Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix | No disponible | No disponible | No disponible | No disponible | Politica robotica completa (Tenstorrent Tensix) |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de Qwen3-VL cuantizadas de terceros ni con backbones de extraccion similares en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Los pesos son "backbone-only": faltan las cabezas no troncales listadas en `OMITTED-TENSORS.tsv`. No es posible ejecutar la politica robotica completa solo con este repositorio; se necesita `Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix`.
- Licencia RLWRLD Model License v2.0: uso no comercial sin permiso escrito del titular. Verificar los terminos completos en `LICENSE.md` antes de cualquier despliegue en produccion. Los componentes Qwen3-VL heredados son Apache-2.0.
- Las cuantizaciones por debajo de 4,5 bits por peso degradan notablemente el KL medio (Q2_K: 0,42027; IQ3_XXS: 0,38057), lo que afecta a la fidelidad de la extraccion de caracteristicas.
- La evaluacion de precision se ha hecho en una unica GPU (H200) con llama.cpp; no se han medido latencia, throughput ni comportamiento en otras plataformas.
- La longitud de contexto, los idiomas soportados y los sesgos conocidos no estan documentados.
- Riesgo de alucinacion: el modelo es un backbone de extraccion; el riesgo aparece si se usa para generacion de texto sin la cabecera o el pipeline adecuado. No dispone de informacion sobre politicas de seguridad o alineado.
- Requiere una version de llama.cpp con soporte `qwen3vl`; versiones anteriores no cargaran los ficheros.
- El repositorio ocupa 31,6 GB, por lo que conviene descargar solo la cuantizacion necesaria y los sidecars `mmproj` correspondientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-FT-GR1
- Checkpoint base usado (revision): https://huggingface.co/RLWRLD/RLDX-1.1-FT-GR1/tree/f239edbf3330573660af136295a5476c0db6df6c
- Politica robotica completa: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix
- Pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF/blob/main/LICENSE.md
- Licencia Apache-2.0 de componentes heredados: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF/blob/main/LICENSE-APACHE-2.0
- Avisos de licencia: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF/blob/main/NOTICE
- Tensores omitidos: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF/blob/main/OMITTED-TENSORS.tsv
- Benchmarks detallados: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF/blob/main/accuracy-by-size.csv
