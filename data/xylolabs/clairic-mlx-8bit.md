# Xylolabs/clairic-MLX-8bit

## Resumen

Clairic MLX 8-bit es una conversión cuantizada a 8 bits del modelo Cloudflare/clairic, realizada por Xylolabs para su uso con la librería MLX de Apple en hardware con silicio de la compañía. El modelo original es un sistema multimodal de 27B parámetros construido sobre Qwen3.8-27B, disenado especificamente para convertir un estado de entrada (texto o JSON) y un esquema de campos tipados en respuestas estructuradas con valores tipados, confianza de extraccion y probabilidades de nulo. Esta variante elimina la torre de vision y la cabeza de scoring del modelo original, por lo que es exclusivamente de texto.

La relevancia de esta ficha radica en que ofrece una via de despliegue local en Mac para un modelo de extraccion estructurada de gran tamano, con una fidelidad de cuantizacion documentada: 98,23% de acuerdo top-1 en WikiText-2 y 97,86% en el conjunto de chat frente al modelo BF16 de referencia, con una divergencia KL media de 0,001003. El repo ocupa 28,6 GB y se distribuye bajo licencia Apache 2.0.

Es importante senalar que esta variante MLX no conserva las capacidades multimodales ni la funcionalidad de estimacion y pronostico del modelo original, ya que la model card indica explicitamente que se ha convertido "text only without the vision tower or scoring head".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), decodificador denso |
| Parametros totales | 27B (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe variante 4-bit mixta del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clairic es un transformer denso de 27B parametros derivado de Qwen3.8-27B, adaptado mediante entrenamiento especifico para la tarea de extraccion estructurada. Su funcionamiento consiste en recibir un "estado" (texto libre o JSON), imagenes opcionales y un mapa de nombres de campo a especificaciones tipadas, y devolver valores tipados (texto, numeros, fechas, listas, nulos), estimaciones y rutas de pronostico, junto con informacion de confianza de extraccion, probabilidades de nulo y cuantiles opcionales. El modelo original utiliza PyTorch y Transformers, con `xgrammar` proporcionando restricciones de esquema a traves de un procesador de logits de Transformers.

La conversion de Xylolabs aplica cuantizacion a 8 bits para MLX, preservando unicamente la parte de texto del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original, mas alla de lo indicado en la model card. La innovacion tecnica destacable de esta variante es la cuantizacion de alta fidelidad documentada con metricas de divergencia KL y acuerdo top-1 frente al BF16, que permite ejecutar un modelo de 27B en hardware Apple con perdida de calidad muy reducida.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Extraccion estructurada: transforma texto o JSON en campos tipados segun un esquema definido por el usuario.
- Tipos de campo soportados en el modelo original: texto, numeros, fechas, listas y nulos.
- Estimacion numerica y pronostico con horizontes e intervalos (solo en el modelo original; esta variante MLX no incluye la cabeza de scoring).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidad especial del modelo original: vision (entrada de imagenes) y scoring de confianza; esta variante MLX no las conserva.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas y recibos en local: el modelo recibe el texto de una factura y un esquema con campos como proveedor, total, fecha y lista de items, devolviendo valores tipados listos para insertar en una base de datos. Adecuado por su entrenamiento especifico en extraccion estructurada y por ejecutarse en Mac sin enviar datos a la nube.
- Procesamiento de documentos en flujos de oficina: conversion de correos, contratos o partes de trabajo en JSON estructurado mediante el esquema de campos, con validacion de tipos integrada.
- Normalizacion de datos para pipelines de analitica: dado un estado en texto libre, generar registros con tipos consistentes (fechas, importes con decimales) que alimenten un ETL.
- Asistente conversacional de consulta documental: el tag conversational y el pipeline text-generation permiten mantener dialogos multi-turno sobre el contenido de documentos ya extraidos.
- Prototipado en Mac para equipos de investigacion: el formato MLX y la integracion con `mlx-lm` permiten probar rapidamente un modelo de 27B en un portatil o estacion de trabajo Apple sin GPU dedicada.
- Extraccion de campos en entornos con requisitos de privacidad: al ejecutarse localmente en silicio Apple, los datos sensibles no salen del dispositivo, lo que lo hace apto para sectores regulados.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de 8 bits frente a 4 bits en tareas de extraccion, usando las metricas KL y top-1 publicadas.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente al modelo BF16 de texto, a 512 tokens de contexto:

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,001003 | 98,230% | 0,009460 | 97,858% | 0,001054 | 98,451% |
| Xylolabs MLX 4-bit mixed | 17,83 GB | 0,012139 | 94,765% | 0,079188 | 91,510% | 0,028625 | 94,412% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio unificado estimado: el repo ocupa 28,6 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible para cargar los pesos en 8 bits.
- GPU recomendadas: hardware Apple con silicio (series M1, M2, M3, M4) con memoria unificada suficiente; no aplica a GPU NVIDIA/AMD por el formato MLX.
- Cabe en consumer GPU: si, en equipos Apple con 32 GB o mas de memoria unificada; en configuraciones de 16 GB no es viable por el tamano de los pesos.
- Opciones de despliegue: `mlx-lm` version 0.32.2 (comandos `mlx_lm.generate` y `mlx_lm.chat`); no compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-MLX-8bit | 27B | no disponible | MLX safetensors 8-bit | Apache 2.0 | Solo texto, sin vision ni scoring |
| Xylolabs/clairic-MLX-4bit | 27B | no disponible | MLX safetensors 4-bit mixto | Apache 2.0 | Menor tamano (17,83 GB), menor fidelidad (top-1 94,76% en WikiText-2) |
| Cloudflare/clairic | 27B | no disponible | PyTorch/Transformers | Apache 2.0 | Modelo original multimodal con vision y scoring |
| Cloudflare/clairic-flash | no disponible | no disponible | no disponible | no disponible | Otro modelo de la familia Clairic, segun la model card |

## Limitaciones y advertencias

- Esta variante MLX elimina la torre de vision y la cabeza de scoring: no procesa imagenes ni devuelve confianza de extraccion ni probabilidades de nulo.
- No incluye las capacidades de estimacion y pronostico con cuantiles del modelo original, al no conservar la cabeza de scoring.
- Solo funciona en hardware Apple con MLX; no es desplegable en infraestructura NVIDIA ni en servidores x86 convencionales.
- Requiere al menos 32 GB de memoria unificada para cargar los 28,6 GB de pesos en 8 bits.
- Riesgo de alucinacion en la extraccion de campos no presentes en el estado de entrada; el modelo original mitiga esto con probabilidades de nulo, que esta variante no ofrece.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; la model card no detalla cobertura linguistica.
- Longitud de contexto: no disponible; las metricas de fidelidad se midieron a 512 tokens, lo que no implica que ese sea el limite.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE del repo, que registra la revision de origen y los cambios de pesos.
- La fecha de creacion del repo (2026-11-28) y las actualizaciones (hasta 2026-12-14) indican un proyecto reciente con pocas descargas (207) y sin likes, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Variante 4-bit: https://huggingface.co/Xylolabs/clairic-MLX-4bit
- Modelo Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio tensix-bfp-gptq (assets de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/clairic-MLX-8bit/blob/main/BENCHMARKS.md
