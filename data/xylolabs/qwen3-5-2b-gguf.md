# Xylolabs/Qwen3.5-2B-GGUF

## Resumen

Qwen3.5-2B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen3.5-2B, publicado por Xylolabs para su uso con llama.cpp en CUDA, Metal y CPU. El modelo base lo desarrolla el equipo Qwen (Alibaba) y este repositorio ofrece el decodificador de texto sin la torre de vision ni el bloque MTP, con un conjunto de 22 ficheros de cuantizacion que van desde BF16 (3,78 GB) hasta IQ2_XXS (0,77 GB), ademas de proyecciones multimodales opcionales (mmproj) para entrada de imagen.

El modelo cuenta con 1.881.825.088 parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos pequenos optimizados para despliegue en hardware de consumo. La ventana de contexto soportada en las configuraciones documentadas es de 32.768 tokens. El repositorio incluye tablas de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, chat y texto reservado, lo que permite elegir la cuantizacion segun el compromiso entre tamano y fidelidad.

La relevancia de esta publicacion radica en la disponibilidad de cuantizaciones verificadas con metricas de degradacion explicitas y en la posibilidad de ejecutar el modelo en GPUs consumer como la RTX 4090 o incluso en CPU, con soporte de llama.cpp b12343 o posterior. La licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (modelo base Qwen3.5-2B; sin torre de vision ni bloque MTP en los GGUF de texto) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun configuracion documentada) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros .imatrix para cuantizacion; mmproj BF16 y Q8_0 para multimodal |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer decoder de 1.881.825.088 parametros. Los ficheros GGUF publicados por Xylolabs contienen unicamente el decodificador de texto: la model card indica explicitamente que el modelo "runs in llama.cpp on CUDA, Metal or CPU without the vision tower and MTP block". Esto implica que la torre de vision del modelo original no esta incluida en los GGUF de texto, aunque se ofrece por separado mediante los ficheros `mmproj-Qwen3.5-2B-BF16.gguf` (0,671 GB) y `mmproj-Qwen3.5-2B-Q8_0.gguf` (0,365 GB) para entrada multimodal a traves de `llama-mtmd-cli`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card del repositorio de cuantizacion no detalla el proceso de entrenamiento original. La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion con matrices de importancia (imatrix) y la publicacion de metricas de fidelidad (divergencia KL y acuerdo top-1) frente a BF16 para cada nivel de cuantizacion, lo que permite una seleccion informada del fichero.

## Capacidades

- Generacion de texto conversacional y de proposito general, con pipeline `text-generation` y tag `conversational`.
- Entrada multimodal (imagen) mediante los ficheros `mmproj` opcionales, ejecutables con `llama-mtmd-cli`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub), lo que facilita su integracion en servicios de inferencia.
- Ejecucion en llama.cpp sobre CUDA, Metal y CPU, con soporte de contexto de 32K tokens.
- Soporte de plantillas de chat mediante `--jinja` en `llama-server`.
- No se documentan en la informacion disponible capacidades especificas de tool calling, function calling, agentes, modo thinking ni soporte de audio.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un portatil o estacion de trabajo con llama.cpp y un fichero Q4_K_M (1,34 GB), gestionando conversaciones multi-turno con hasta 32K tokens de contexto sin conexion a servicios externos.
- Prototipado rapido de aplicaciones de chat: gracias a su tamano reducido y a la licencia Apache 2.0, es adecuado para iterar sobre prompts y plantillas Jinja en entornos de desarrollo sin coste de API.
- Procesamiento de documentos con imagen: usando `llama-mtmd-cli` con el fichero `mmproj-Qwen3.5-2B-Q8_0.gguf`, se pueden extraer descripciones o responder preguntas sobre capturas y documentos escaneados.
- Despliegue en dispositivos con recursos limitados: la cuantizacion IQ2_XXS (0,77 GB) permite ejecutar el modelo en CPU o en GPUs con poca VRAM, util para demos y entornos embebidos.
- Generacion de texto por lotes en servidor: con `llama-server` y `-ngl 99` en una RTX 4090, se puede servir el modelo BF16 con contexto completo de 32K para tareas de resumen o clasificacion por lotes.
- Base para fine-tuning o experimentacion: al ser una cuantizacion del modelo original, sirve como referencia de fidelidad para comparar el impacto de distintas tecnicas de cuantizacion en tareas downstream.
- Evaluacion de cuantizaciones: las tablas de KL y top-1 permiten a investigadores medir el compromiso tamano-fidelidad antes de elegir un fichero para produccion.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar, publica metricas de fidelidad de cuantizacion frente a BF16 sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 2,012 GB | 0,001003 | 98,201% | 0,001141 | 98,676% | 0,001221 | 97,804% |
| Q6_K | 1,575 GB | 0,003011 | 96,922% | 0,003318 | 97,657% | 0,003675 | 96,775% |
| Q5_K_M | 1,435 GB | 0,004360 | 96,142% | 0,005393 | 97,010% | 0,005634 | 95,990% |
| Q4_K_M | 1,340 GB | 0,008638 | 95,000% | 0,010258 | 95,931% | 0,010763 | 94,382% |
| Q3_K_M | 1,111 GB | 0,040729 | 89,637% | 0,058417 | 90,275% | 0,057588 | 88,225% |
| Q2_K | 1,005 GB | 0,083120 | 85,740% | 0,113319 | 87,324% | 0,108705 | 84,294% |
| IQ2_M | 0,863 GB | 0,154919 | 81,422% | 0,198754 | 82,510% | 0,213733 | 77,735% |
| IQ2_XXS | 0,772 GB | 0,344426 | 71,966% | 0,491696 | 72,716% | 0,497966 | 66,716% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1 GB para IQ2_XXS hasta 3,78 GB para BF16, segun el fichero elegido.
- GPUs recomendadas por el autor: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB), Mac Studio M5 Max (128 GB), B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB), B300 (288 GB); todas con BF16 y contexto de 32K.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4 GB de VRAM usando BF16, y en GPUs con 1-2 GB usando cuantizaciones bajas; tambien en CPU.
- Opciones de despliegue: llama.cpp b12343 o posterior (`llama-server`, `llama-mtmd-cli`), con soporte de `-ngl 99` para offload completo a GPU y `--jinja` para plantillas de chat.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GGUF (este) | 1.881.825.088 | 32K | Apache 2.0 | GGUF | Hugging Face, llama.cpp |
| Qwen3.5-2B (base) | 1.881.825.088 | no disponible | Apache 2.0 | safetensors (previsiblemente) | Hugging Face |
| Otras cuantizaciones de Qwen3.5-2B | 1.881.825.088 | 32K | Apache 2.0 | GGUF | no disponible |

No se dispone de datos de rendimiento de benchmarks estandar para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los GGUF de texto no incluyen la torre de vision ni el bloque MTP; para entrada multimodal es necesario cargar los ficheros `mmproj` por separado.
- La fidelidad se degrada de forma notable en cuantizaciones por debajo de Q3: IQ2_XXS alcanza solo un 71,966% de acuerdo top-1 en WikiText-2 y un 66,716% en texto reservado, con divergencia KL de 0,344426, lo que puede provocar salidas incoherentes en produccion.
- No se documentan los idiomas soportados ni sesgos conocidos del modelo base en la informacion disponible.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de veracidad o factualidad.
- La licencia Apache 2.0 permite uso comercial, pero se debe consultar el fichero `NOTICE` del repositorio para posibles avisos adicionales.
- El repositorio tiene 0 likes y fue creado el 2026-11-27, con la ultima actualizacion el 2026-12-14; se recomienda verificar la integridad de los ficheros antes de usarlos en produccion.
- Requiere llama.cpp b12343 o posterior para cargar el conjunto completo de ficheros; versiones anteriores pueden no soportar la arquitectura Qwen3.5.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF/blob/main/BENCHMARKS.md
- Codigo de llama.cpp para Qwen3.5: https://github.com/ggml-org/llama.cpp/blob/b12343/src/models/qwen35.cpp#L81-L94
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
