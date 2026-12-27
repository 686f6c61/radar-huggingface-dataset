# Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit

## Resumen

Sophon-Realtime-32B-Flash-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Sophon-Realtime-32B-Flash-BF16, desarrollado originalmente por adventists-ai y cuantizado por Xylolabs. El modelo está construido sobre la arquitectura Qwen3, con 32.000 millones de parámetros nominales según el nombre y el modelo base, y está pensado para generación de texto y conversación en tiempo real sobre hardware Apple Silicon mediante la librería mlx-lm.

Su relevancia actual radica en que permite ejecutar un modelo de 32B en Macs con 36 GB de memoria unificada o superiores, reduciendo el tamaño de los pesos de los 34,81 GB de la versión MLX 8-bit a 18,98 GB en esta cuantización mixta de 4 bits. El autor publica métricas de fidelidad frente a la referencia BF16 en WikiText-2 y texto reservado, lo que facilita evaluar el compromiso entre ahorro de memoria y degradación de la calidad antes de desplegarlo en producción local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tag del repositorio y modelo base); detalles internos no disponibles |
| Parametros totales | 32B (según nombre del modelo y del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32K según la tabla de hardware de la model card |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixta affine con grupo g=64 (OBS); normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint BF16 `adventists-ai/Sophon-Realtime-32B-Flash-BF16` (revisión `9a08b689`). La cuantización emplea una combinación mixta de 4, 6 y 8 bits con cuantización affine por grupos de 64 y corrección tipo OBS (Optimal Brain Surgeon), manteniendo en BF16 las capas de normas, escalas y sesgos. El resultado es un repositorio de 19,0 GB que se ejecuta con la librería mlx-lm de Apple.

No se dispone en la información proporcionada de datos sobre el entrenamiento original del modelo base: número de tokens, composición del dataset, métodos de alineación (RLHF, DPO) ni innovaciones técnicas concretas. Los únicos datos cuantitativos publicados son las métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16.

## Capacidades

- Generación de texto y conversación multiturno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta contextual hasta 32K tokens según la tabla de hardware del autor.
- Ejecución local en Apple Silicon mediante MLX y mlx-lm.
- Se menciona la posibilidad de ser usado por agentes de programación mediante un prompt de inicio rápido, aunque no se detallan capacidades específicas de tool calling o función de llamada en la información disponible.
- Capacidades multilingües: no disponibles.
- Vision, audio o modos de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Generación de texto local en Mac: uso de `mlx_lm.generate` o `mlx_lm.server` para servir un modelo 32B en un MacBook Pro de 36 GB con contexto de hasta 32K, evitando depender de servicios en la nube.
- Asistente conversacional offline: integración en aplicaciones de escritorio macOS para conversaciones multiturno sin conexión, aprovechando el 95,30 % de acuerdo top-1 frente al BF16 en el conjunto reservado.
- Prototipado de agentes de programación: el autor propone lanzar el modelo desde un agente que ejecute mlx-lm con el prompt de la model card, útil para pruebas de pipelines de generación de código en local antes de pasar a producción.
- Evaluación comparativa de cuantizaciones: el par 4-bit y 8-bit del mismo repositorio permite medir en un entorno controlado el impacto de la cuantización sobre tareas propias usando las métricas de KL y top-1 como referencia.
- Despliegue en Mac mini o Mac Studio: entrenamiento ligero, resumen de documentos extensos o clasificación con hasta 32K tokens de contexto en equipos con 48 a 256 GB de memoria unificada.
- Investigación sobre cuantización OBS: la mezcla de 4/6/8 bits con grupos de 64 sirve como referencia reproducible para estudiar técnicas de compresión de modelos Qwen3 de gran tamaño.

## Benchmarks y rendimiento

Métricas de fidelidad publicadas por el autor frente a la referencia BF16 (WikiText-2 y texto reservado):

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixta affine g=64, normas en BF16) | 18,98 GB | 0,019234 | 94,64 % | 0,013142 | 95,30 % |
| Xylolabs MLX 8-bit | 34,81 GB | 0,001346 | 98,54 % | 0,000927 | 98,88 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- Memoria unificada necesaria según el autor: 36 GB en MacBook Pro, 48 GB en MacBook Pro o Mac mini, 64 GB en MacBook Pro o Mac Studio, 128 GB en Mac Studio y 256 GB en Mac Studio Ultra, en todos los casos con contexto de 32K.
- Tamano de pesos: 19,0 GB de repositorio (18,98 GB según la tabla de cuantización).
- No es compatible con CUDA ni con GPU discretas NVIDIA; está diseñado para Apple Silicon (MLX).
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.server` de mlx-lm. No se indica soporte para vLLM, TGI, llama.cpp ni formatos GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out | Licencia | Plataforma |
|---|---|---:|---:|---:|---:|---:|---|---|
| Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit | 4/6/8-bit mixta OBS | 18,98 GB | 0,019234 | 94,64 % | 0,013142 | 95,30 % | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit | 8-bit | 34,81 GB | 0,001346 | 98,54 % | 0,000927 | 98,88 % | Apache 2.0 | Apple Silicon (MLX) |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | BF16 | No disponible | Referencia | Referencia | Referencia | Referencia | No disponible | No disponible |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 4-bit introduce degradación medible: la divergencia KL es aproximadamente 14 veces mayor que en la versión 8-bit y el acuerdo top-1 baja unos 4 puntos porcentuales (94,64 % frente a 98,54 % en WikiText-2). Para tareas sensibles a la precisión conviene usar la versión 8-bit o la BF16.
- El recuento de parámetros de 32B se toma del nombre y del modelo base; el repositorio advierte de que el recuento de parámetros no está verificado, por lo que no debe inferirse el tamano de pesos ni la VRAM a partir de él.
- Requiere hardware Apple Silicon y la librería MLX; no hay pesos GGUF ni soporte indicado para GPUs NVIDIA.
- No se especifican idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación intrínseco a los modelos de lenguaje; no se han publicado evaluaciones de veracidad ni de robustez.
- Aunque la licencia es Apache 2.0, el modelo base no tiene información de licencia explícita en la fuente consultada.
- No se han publicado resultados de benchmarks de tarea, solo métricas de fidelidad de cuantización frente al BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Versión 8-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-mlx-4bit/
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
