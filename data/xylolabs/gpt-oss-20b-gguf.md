# Xylolabs/gpt-oss-20b-GGUF

## Resumen

Xylolabs/gpt-oss-20b-GGUF es una cuantizacion en formato GGUF del modelo openai/gpt-oss-20b, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 20.914.757.184 parametros totales, y esta cuantizacion preserva los pesos MXFP4 originales de los expertos MoE mientras cuantiza a Q8_0 las tensiones de atencion, embedding y LM head, manteniendo en F32 las normas, sesgos y el router.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local del modelo gpt-oss-20b con un unico archivo de 12,11 GB, compatible con llama-server y con una matriz de importancia (imatrix) incluida para las capas cuantizadas. El repositorio incluye datos de fidelidad (KL divergence y top-1 agreement) frente a los pesos originales, lo que permite evaluar el impacto de la cuantizacion antes de desplegar.

La licencia es Apache 2.0 y el pipeline es text-generation. No se dispone de informacion sobre idiomas soportados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 32768) |
| Tipos de cuantizacion | MXFP4 (expertos MoE), Q8_0 (atencion, embedding, LM head), F32 (normas, sesgos, router) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base openai/gpt-oss-20b emplea una arquitectura de transformer con capas de mezcla de expertos (MoE). En esta cuantizacion GGUF, los expertos MoE conservan los pesos MXFP4 originales, mientras que las tensiones de atencion, embedding y LM head se cuantizan a Q8_0, y las normas, sesgos y el router permanecen en F32. Esta combinacion busca reducir el tamano del archivo a 12,11 GB sin degradar en exceso la fidelidad respecto a los pesos originales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion emplea una matriz de importancia (gpt-oss-20b.imatrix, 56,18 MB) para las capas cuantizadas, y el autor indica que la version MXFP4 fue mejorada con OBS/GPTQ el 2026-12-06. Se recomienda usar llama.cpp en el commit caea914e9d05153aa32b96a846dca543e7cb16be o posterior.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base gpt-oss-20b, aunque no se detallan en la model card de esta cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: el archivo GGUF de 12,11 GB puede ejecutarse con llama-server en CUDA, Metal o CPU, lo que permite inferencia de un modelo MoE de 20.914 millones de parametros sin infraestructura cloud.
- Integracion en pipelines de CI/CD para generacion de texto: al ser compatible con llama.cpp y el formato GGUF, puede embeberse en scripts de automatizacion que generen documentacion, resumenes o respuestas a partir de plantillas.
- Prototipado de asistentes conversacionales: el tag conversational y el pipeline text-generation permiten montar un chatbot local con contexto de hasta 32768 tokens (segun el ejemplo de ejecucion) para pruebas de concepto.
- Evaluacion de impacto de cuantizacion: los datos de KL divergence y top-1 agreement incluidos en la model card permiten comparar esta cuantizacion frente a los pesos originales antes de adoptarla en produccion.
- Inferencia en entornos con GPU consumer: al reducir el tamano a 12,11 GB, el modelo puede cargarse en GPUs con 16 GB o mas de VRAM, facilitando pruebas en hardware no empresarial.
- Servicio de generacion de texto con endpoints compatibles: el tag endpoints_compatible sugiere integracion con APIs compatibles con OpenAI, util para sustituir llamadas a modelos remotos en entornos con requisitos de privacidad.
- Analisis de fidelidad de cuantizaciones: la inclusion de la imatrix y los archivos BENCHMARKS.md permiten a investigadores reproducir y comparar metricas de cuantizacion en WikiText-2, chat y texto held-out.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a los pesos originales (expertos MXFP4, resto en BF16) sobre WikiText-2, chat y texto held-out (40/20/20 chunks de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MXFP4 | 12,11 GB | 0,064593 | 84,72% | 0,084704 | 84,99% | 0,063324 | 87,78% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,11 GB solo para los pesos en MXFP4; con overhead de contexto y KV cache, se recomienda al menos 16 GB de VRAM para contexto moderado (el ejemplo usa -c 32768).
- GPU recomendadas: no disponible en la informacion proporcionada; el autor indica compatibilidad con CUDA, Metal y CPU.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas de VRAM (por ejemplo, RTX 4080/4090), aunque no se especifican modelos concretos en la model card.
- Opciones de despliegue: llama.cpp (llama-server), con el commit caea914e9d05153aa32b96a846dca543e7cb16be o posterior; el tag endpoints_compatible sugiere compatibilidad con APIs de tipo OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. La model card menciona que existe un archivo BENCHMARKS.md con comparaciones externas, pero no se incluyen los valores en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-GGUF | 20.914.757.184 | no disponible | Apache 2.0 | GGUF | Hugging Face |
| openai/gpt-oss-20b (base) | 20.914.757.184 | no disponible | Apache 2.0 | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; el modelo base es de generacion de texto y no se documentan tasas de alucinacion.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto maxima ni los idiomas soportados en los metadatos del Hub; el ejemplo de ejecucion usa 32768 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio incluye archivos USAGE_POLICY y NOTICE que deben revisarse antes de produccion.
- La cuantizacion introduce divergencia respecto a los pesos originales (KL de 0,064593 en WikiText-2 y top-1 de 84,72%), por lo que tareas sensibles a la precision pueden requerir validacion adicional.
- Se recomienda usar llama.cpp en el commit caea914e9d05153aa32b96a846dca543e7cb16be o posterior; versiones anteriores pueden no soportar correctamente el formato.
- El archivo BF16 completo (13,79 GB) fue eliminado el 2026-12-17; solo esta disponible la version MXFP4.
- No se dispone de informacion sobre parametros activos del MoE, lo que limita la estimacion de coste computacional por token.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/blob/main/BENCHMARKS.md
- Imagen de fidelidad (KL): https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Imagen de fidelidad (top-1): https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/resolve/main/accuracy-top1-dark.png
