# Xylolabs/Qwen3-4B-GGUF

## Resumen

Qwen3-4B-GGUF es una colección de cuantizaciones GGUF del modelo Qwen3-4B de Alibaba Qwen, publicada por Xylolabs para su uso con llama.cpp en CPU, CUDA y Metal. El modelo base es un transformer denso de 4.022.468.096 parámetros (aproximadamente 4B), pensado para generación de texto y conversación, y esta ficha se centra en los ficheros cuantizados que permiten ejecutarlo en hardware de consumo.

La relevancia de esta publicación no está en el modelo base sino en el trabajo de cuantización: Xylolabs proporciona ocho ficheros GGUF (desde Q8_0 hasta IQ3_XXS), dos imatrix y una tabla de precisión comparativa frente a cuantizaciones de Unsloth, bartowski, llama.cpp y Qwen. Esa tabla permite elegir el fichero con criterio medido (KL divergence y top-1 agreement) en lugar de por tamaño, algo poco habitual en repos de cuantización.

El repo ocupa 21,6 GB en total y acumula 5.578 descargas. La licencia es Apache 2.0, heredada del modelo base, y los idiomas declarados son inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K segun la tabla de hardware del autor; el flag de ejemplo usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_XS-imat, IQ3_XXS |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos de referencia en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer denso de 4.022 millones de parámetros. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base Qwen/Qwen3-4B, que no se incluye en la información proporcionada.

La aportación técnica de este repo está en la cuantización. Xylolabs publica dos ficheros imatrix (`Qwen3-4B-2m.imatrix` y `Qwen3-4B-imat.imatrix`, 7,75 MB cada uno) para cuantización con matrices de importancia, y declara que los pesos IQ3_XXS se optimizaron con una implementación propia de GSQ (Gumbel-softmax code search) del IST Austria, con la escala de salida calibrada. Los pesos de referencia para medir la divergencia fueron BF16. El autor fija como versión mínima de llama.cpp el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8`.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat aplicada mediante `--jinja` en llama.cpp.
- Ejecución en CPU, CUDA y Metal a través de llama.cpp (`llama-cli` y `llama-server`).
- Cuantización con matrices de importancia (imatrix) para preservar calidad en bitrates bajos.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del repo).
- Idiomas: inglés y coreano según los metadatos del autor.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo thinking específicas de esta cuantización.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de 24 GB: cargar `Qwen3-4B-Q8_0.gguf` (4,3 GB) con `-ngl 99` y contexto de 32K, dejando el resto de VRAM para el KV cache y otras tareas.
- Servicio de inferencia ligero con `llama-server`: exponer el modelo como API HTTP para prototipos internos, usando Q5_K_M (2,89 GB) si se quiere reducir huella sin bajar de un top-1 de aproximadamente 94,5 % en WikiText-2.
- Ejecución en portátil sin GPU dedicada: usar IQ3_XXS (1,67 GB) o Q4_K_S (2,38 GB) en CPU, aceptando la pérdida de calidad documentada (top-1 de 82,76 % para IQ3_XXS frente a 98,4 % de Q8_0).
- Evaluación comparativa de cuantizaciones: emplear las tablas de KL y top-1 del autor para seleccionar el fichero según el presupuesto de memoria, en lugar de asumir que Q4_K_M es siempre el punto óptimo.
- Generación de texto en inglés y coreano: el modelo declara soporte para ambos idiomas, útil para prototipos de contenido bilingüe.
- Integración en pipelines de CI para pruebas de regresión de prompts: al ser un GGUF de 4B, se puede ejecutar en runners con CPU y comparar salidas entre versiones del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a los pesos BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,280 GB | 0,001566 | 98,407 % | 0,001625 | 98,147 % |
| Q6_K | 3,306 GB | 0,006034 | 96,887 % | 0,006976 | 96,676 % |
| Q5_K_M | 2,890 GB | 0,019311 | 94,554 % | 0,018949 | 95,039 % |
| Q4_K_M | 2,497 GB | 0,042454 | 91,598 % | 0,041984 | 91,676 % |
| Q4_K_S | 2,383 GB | 0,048107 | 91,152 % | 0,048118 | 91,020 % |
| IQ4_XS | 2,286 GB | 0,073782 | 89,804 % | 0,067601 | 89,324 % |
| IQ4_XS-imat | 2,271 GB | 0,058079 | 90,539 % | 0,052823 | 90,931 % |
| IQ3_XXS | 1,670 GB | 0,198634 | 82,760 % | 0,183483 | 82,931 % |

Comparación de Q4_K_M entre proveedores (WikiText-2):

| Proveedor | Tamano | KL | top-1 |
|---|---:|---:|---:|
| Xylolabs | 2,497 GB | 0,042454 | 91,598 % |
| bartowski | 2,497 GB | 0,043407 | 91,735 % |
| Unsloth | 2,497 GB | 0,044043 | 91,569 % |
| llama.cpp | 2,497 GB | 0,066769 | 90,407 % |
| Qwen | 2,497 GB | 0,138106 | 86,127 % |

En el conjunto de chat, Q4_K_M de Xylolabs obtiene KL 0,043744 y top-1 93,980 %, frente a 0,044894/93,765 % de Unsloth y 0,130498/90,098 % de Qwen.

## Requisitos de hardware

- VRAM para Q8_0: 4,3 GB de pesos; el autor indica contexto de 32K en GPU de 24 GB (RTX 4090, RTX 3090) y de 32 GB (RTX 5090).
- VRAM para Q4_K_M: 2,5 GB de pesos; cabe holgadamente en GPU de consumo de 8 GB o más, dejando espacio para KV cache.
- IQ3_XXS: 1,67 GB de pesos; viable en CPU o en GPU con 4 GB.
- GPU recomendadas por el autor: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, configuraciones de 2 x 24 GB y H100.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`) con CUDA, Metal o CPU; el autor no documenta otras opciones como vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-GGUF | 4,02B | 32K (segun autor) | apache-2.0 | GGUF | 8 cuantizaciones, imatrix, tabla de precision publicada |
| Unsloth Qwen3-4B (cuantizaciones) | 4,02B | no disponible | apache-2.0 | GGUF | Referencia de comparacion en las tablas del autor; incluye variantes UD |
| bartowski Qwen3-4B (cuantizaciones) | 4,02B | no disponible | apache-2.0 | GGUF | Solo comparable en Q4_K_M en los datos aportados |
| Qwen/Qwen3-4B (original) | 4,02B | no disponible | apache-2.0 | safetensors/BF16 | Pesos de referencia; su Q4_K_M muestra peor KL en las tablas del autor |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinación del modelo base.
- Idiomas declarados limitados a inglés y coreano; el rendimiento en castellano no está verificado en la información disponible.
- IQ3_XXS presenta una degradación notable: top-1 de 82,76 % en WikiText-2 frente a 98,4 % de Q8_0; no es recomendable para tareas sensibles a la precisión.
- Las métricas de KL y top-1 miden fidelidad respecto a los pesos BF16, no calidad absoluta en tareas downstream.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3-4B deben verificarse en su propia model card.
- El repo requiere una versión concreta o posterior de llama.cpp (`cd959bae99ff4bed22bef2604f45241c09bbb8c8`); versiones anteriores pueden no cargar los ficheros correctamente.
- El flag de ejemplo del autor usa contexto de 8192, mientras que la tabla de hardware indica 32K; conviene validar el contexto real soportado en el despliegue concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF/blob/main/LICENSE
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
