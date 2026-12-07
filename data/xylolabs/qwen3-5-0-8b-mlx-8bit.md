# Xylolabs/Qwen3.5-0.8B-MLX-8bit

## Resumen

Qwen3.5-0.8B-MLX-8bit es una cuantizacion en 8 bits del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por Xylolabs. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo de lenguaje y vision de tipo image-text-to-text con 852.985.920 parametros, pensado para tareas conversacionales y de comprension de imagenes. Esta version concreta ha sido convertida al formato MLX (el framework de Apple para inferencia en silicio Apple) y cuantizada a 8 bits mediante una tecnica de Full-Hessian Block-OBS combinada con GPTQ intra-bloque, preservando la torre de vision en BF16.

La relevancia de esta ficha radica en que ofrece una via para ejecutar un modelo multimodal compacto en hardware Apple (Mac con chips M-series) con una perdida de calidad muy reducida respecto al modelo de referencia en BF16. Segun los datos del autor, la cuantizacion a 8 bits mantiene una divergencia KL de 0.001132 en WikiText-2 y un 97.99% de acuerdo top-1, lo que la situa muy cerca del original y muy por encima de las variantes de 4 y 6 bits del mismo autor.

El modelo esta pensado para desarrolladores que necesitan desplegar inferencia multimodal local en Mac sin depender de GPUs dedicadas, con licencia Apache 2.0 que permite uso comercial. El repositorio ocupa 1.0 GB y se distribuye en safetensors con la libreria mlx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta version); el autor publica tambien variantes de 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), torre de vision en BF16 |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Qwen3.5-0.8B (tipo de atencion, capas, cabezas, composicion del dataset de entrenamiento ni si hubo RLHF o DPO). Lo que si se conoce es que se trata de un modelo multimodal image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. La torre de vision se ha preservado en BF16 durante la cuantizacion, mientras que el resto de pesos se han cuantizado a 8 bits.

La innovacion tecnica destacable de esta ficha no esta en el modelo base sino en el proceso de cuantizacion: el autor emplea Full-Hessian Block-OBS junto con GPTQ intra-bloque para minimizar la perdida de calidad. Las metricas publicadas se miden contra la referencia BF16 en GPU completa, con un control de auto-KL de 0.000000, lo que indica rigor en la evaluacion. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento y respuesta a preguntas a partir de imagenes.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking, vision o audio especial: no disponible en la informacion (solo se confirma vision por el pipeline).
- Ejecucion en hardware Apple mediante MLX.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar capturas de pantalla o fotos junto con preguntas de texto directamente en un Mac con chip M-series, sin enviar datos a la nube, gracias al soporte MLX y al tamano reducido de 1.0 GB.
- Descripcion y etiquetado de imagenes en local: util para generar descripciones automaticas o metadatos de imagenes en flujos de trabajo de gestion de fotos, aprovechando la torre de vision preservada en BF16.
- Prototipado rapido de aplicaciones de vision-lenguaje: al ser un modelo de 0.8B con licencia Apache 2.0, es adecuado para experimentar con pipelines image-text-to-text en entornos de desarrollo sin infraestructura GPU.
- Educacion e investigacion: permite estudiar el comportamiento de modelos multimodales cuantizados y comparar la degradacion entre 4, 6 y 8 bits con las metricas KL y top-1 publicadas por el autor.
- Extraccion de informacion de documentos escaneados: el modelo puede responder preguntas sobre el contenido de imagenes de documentos en un portatil Apple, integrado en scripts de automatizacion.
- Inferencia offline en dispositivos Apple: para aplicaciones que requieren privacidad o funcionamiento sin conexion, el modelo cabe en 1.0 GB y se ejecuta con MLX en memoria unificada.

## Benchmarks y rendimiento

Metricas publicadas por el autor, medidas contra la referencia BF16 en GPU completa:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1.00 GB | 0.001132 | 97.99% | 0.001239 | 98.09% | 0.001217 | 97.89% | 6/7 |
| Xylolabs MLX 6-bit | 0.81 GB | 0.004391 | 96.00% | 0.005776 | 95.62% | 0.005256 | 95.62% | 6/7 |
| Xylolabs MLX 4-bit | 0.63 GB | 0.063234 | 84.86% | 0.082466 | 84.34% | 0.076741 | 84.17% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1.0 GB para los pesos en 8 bits; con overhead de ejecucion, se recomienda al menos 2-4 GB de memoria unificada disponible.
- Hardware objetivo: chips Apple M-series (M1, M2, M3, M4 y posteriores) mediante MLX; no esta pensado para GPUs NVIDIA de forma nativa.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX; para esas GPUs habria que usar el modelo base en otro formato.
- Cabe en cualquier Mac moderno con memoria unificada de 8 GB o superior.
- Opciones de despliegue: runtime MLX (libreria mlx); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | 852.985.920 | no disponible | 8 bits MLX | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | 852.985.920 | no disponible | 6 bits MLX | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | 852.985.920 | no disponible | 4 bits MLX | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 852.985.920 | no disponible | BF16 | apache-2.0 | Hugging Face |

La comparativa mas directa es con las otras cuantizaciones del mismo autor y con el modelo base. La version de 8 bits ofrece el mejor equilibrio calidad/tamano (97.99% top-1 frente al 84.86% de la de 4 bits), a costa de 1.00 GB frente a 0.63 GB. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion, existe una degradacion inevitable respecto al BF16: la divergencia KL de 0.001132 y el 97.99% de acuerdo top-1 implican que aproximadamente un 2% de las predicciones difieren del modelo original.
- El "answer check" de 6/7 indica que en una de cada siete comprobaciones la respuesta no paso el criterio del autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen3.5-0.8B.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones especificas.
- Limitaciones de contexto e idioma: no disponibles; no se confirman los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen3.5-0.8B.
- Dependencia de MLX: el formato solo es utilizable con runtimes que soporten Qwen3.5-0.8B y MLX; no es portable directamente a ecosistemas CUDA sin conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit/blob/main/BENCHMARKS.md
