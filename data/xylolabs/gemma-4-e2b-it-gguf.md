# Xylolabs/gemma-4-E2B-it-GGUF

## Resumen

Gemma 4 E2B IT GGUF es la version cuantizada en formato GGUF del modelo google/gemma-4-E2B-it, preparada por Xylolabs para su uso con llama.cpp. Se trata de una conversion de los pesos de texto del modelo instructivo de Google, con las torres de vision y audio omitidas en la mayoria de ficheros, pensada para ejecucion local en hardware de consumo y estaciones de trabajo.

El repositorio ofrece un amplio abanico de cuantizaciones (desde Q8_0 hasta IQ1_S), con ficheros que van de 1,98 GB a 4,95 GB, e incluye ficheros mmproj separados (BF16 y Q8_0) para habilitar entrada multimodal cuando se usa con llama-mtmd-cli. Los pesos completos del modelo base suman 4.647.450.147 parametros segun los metadatos del Hub.

Su relevancia actual radica en que permite desplegar un modelo de la familia Gemma 4 en GPUs consumer (RTX 4090, RTX 3090) con contextos de hasta 128K, con metricas de fidelidad frente a BF16 publicadas por el autor (KL divergence y top-1 agreement) para cada cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles concretos no disponibles) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj BF16 y Q8_0 para multimodal) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B-it, un modelo instructivo de la familia Gemma 4 de Google. La model card del repositorio no detalla la arquitectura interna (tipo de atencion, capas, dimensiones), ni el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO. Los metadatos del Hub indican 4.647.450.147 parametros totales.

La contribucion de Xylolabs es la conversion a GGUF y la cuantizacion con imatrix (se incluye el fichero gemma-4-E2B-it.imatrix de 5,66 MB). Los ficheros de pesos de texto omiten las torres de vision y audio, que se distribuyen por separado como mmproj (BF16 de 0,987 GB y Q8_0 de 0,557 GB). Requiere llama.cpp release b12531 o posterior. Las cuantizaciones por debajo de 4,5 bits por peso estan marcadas como "pending" y orientadas a entornos con memoria limitada.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Modo de razonamiento controlable: la plantilla de chat admite el parametro enable_thinking (desactivandolo se obtienen respuestas directas).
- Entrada multimodal (vision y audio) cuando se combina con los ficheros mmproj mediante llama-mtmd-cli.
- Compatible con endpoints (tag endpoints_compatible) y con llama-server.
- Soporte de plantilla de chat con --jinja.
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles o coreano: el modelo puede gestionar dialogos multi-turno con ventanas de hasta 128K tokens, lo que permite mantener contexto extenso en aplicaciones de escritorio o embebidas.
- Inferencia en GPU consumer: con la cuantizacion Q4_K_M (3,11 GB) cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB, permitiendo servir el modelo en local sin infraestructura cloud.
- Procesamiento de documentos largos: la ventana de 128K permite resumir o extraer informacion de documentos extensos en una sola pasada, siempre que el hardware disponga de memoria suficiente.
- Analisis de imagenes y audio en local: usando los ficheros mmproj con llama-mtmd-cli se pueden procesar entradas multimodales sin depender de APIs externas.
- Despliegue en servidor con llama-server: el repositorio es compatible con endpoints, lo que facilita integrarlo como backend de texto en aplicaciones web o pipelines internos.
- Prototipado y evaluacion de cuantizaciones: las metricas KL y top-1 frente a BF16 publicadas por el autor permiten elegir el equilibrio entre tamano y fidelidad para cada caso de uso.
- Ejecucion en Apple Silicon: con Mac Studio M5 Max o Ultra (memoria unificada de 128 GB o superior) se puede ejecutar la cuantizacion Q6_K con contexto de 128K.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a BF16 (KL divergence y top-1 agreement) sobre WikiText-2, conversaciones held-out y un conjunto held-out adicional:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 2,325 GB | 0,110754 | 87,946% | 0,086295 | 91,814% | 0,112531 | 89,471% |
| IQ3_M | 2,373 GB | 0,099355 | 88,196% | 0,076995 | 92,255% | 0,099136 | 90,275% |
| IQ4_XS | 2,983 GB | 0,033687 | 93,103% | 0,024051 | 95,608% | 0,029111 | 94,657% |
| Q4_K_S | 3,044 GB | 0,029542 | 93,706% | 0,019518 | 96,284% | 0,024407 | 95,118% |
| Q4_K_M | 3,107 GB | 0,025646 | 94,147% | 0,016835 | 96,225% | 0,020722 | 95,569% |
| Q5_K_M | 3,356 GB | 0,014401 | 95,515% | 0,011227 | 97,118% | 0,013787 | 96,382% |
| Q6_K | 4,384 GB | 0,008152 | 96,76% | 0,005417 | 98,049% | 0,00721 | 97,422% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 2 GB (IQ1_S, 1,98 GB) y 5 GB (Q8_0, 4,95 GB) para los pesos de texto; anadir aproximadamente 0,6-1 GB si se usa multimodal con mmproj.
- GPU recomendadas segun el autor: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), GPU de datacenter de 141 GB, B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB unificadas), B300 (288 GB HBM3e).
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4-6 GB de VRAM usando cuantizaciones Q4 o inferiores; el autor recomienda Q6_K (4,4 GB) para GPUs de 24 GB o mas con contexto de 128K.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama-mtmd-cli) a partir de la release b12531; el repositorio es compatible con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-GGUF | 4,65B | 128K | apache-2.0 | GGUF | Cuantizaciones de 1,98 a 4,95 GB; metricas KL/top-1 publicadas |
| google/gemma-4-E2B-it | 4,65B | no disponible | no disponible | safetensors | Modelo base original; incluye torres de vision y audio |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas en la model card.
- Limitaciones de idioma: solo se declaran ingles y coreano; el rendimiento en castellano no esta evaluado.
- Contexto: el autor indica 128K en la tabla de hardware, pero no se detalla si el modelo base soporta esa longitud de forma nativa o con tecnicas de extension.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con la obligacion de conservar el aviso de licencia.
- Las cuantizaciones por debajo de 4,5 bits por peso estan marcadas como "pending" y orientadas a entornos con memoria limitada; su fidelidad frente a BF16 es menor (KL de 0,099 en IQ3_M y 0,111 en Q2_K).
- Los ficheros de pesos de texto omiten las torres de vision y audio; para multimodal es obligatorio usar los ficheros mmproj correspondientes.
- Requiere llama.cpp b12531 o posterior; versiones anteriores pueden no cargar correctamente la plantilla de chat o el modo thinking.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documento de benchmarks del autor: BENCHMARKS.md (en el propio repositorio)
