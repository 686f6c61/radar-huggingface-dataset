# Xylolabs/Inkling-2-Mini-MLX

## Resumen
Inkling-2-Mini-MLX es una cuantizacion en formato MLX del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines Lab y adaptada por Xylolabs para su ejecucion en silicio de Apple mediante la libreria MLX. El modelo es un Mixture-of-Experts (MoE) de arquitectura «inkling2-loop» que procesa entradas de imagen y texto (pipeline image-text-to-text) y esta disenado para tareas de razonamiento multimodal en dispositivos locales.

La relevancia de esta publicacion radica en que ofrece pesos ya cuantizados y empaquetados en dos variantes (native y q8) que reducen el espacio de pesos a aproximadamente 18-20 GB, manteniendo la precision con divergencia KL media muy baja respecto a los pesos F32. Ademas, conserva los pesos de vision en BF16, lo que preserva la calidad de la rama visual mientras comprime el resto de la red.

Con licencia Apache 2.0 y soporte exclusivo del idioma ingles, esta variante esta orientada a investigadores y desarrolladores que quieren ejecutar un MoE multimodal de gran tamano en Macs con Apple Silicon, sin depender de infraestructura cloud ni de GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (variante «inkling2-loop») |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero no se detalla el numero de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (capas 0-19), MXFP8 (capas 20-23), BF16 (resto en variante native) y cuantizacion affine 8-bit con grupo 64 en variante q8; vision en BF16 en ambas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (sujeta ademas a la Model Acceptable Use Policy de Thinking Machines Lab) |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento
El modelo base es Inkling-2-Mini de Thinking Machines Lab, del que esta publicacion es una version cuantizada. La arquitectura es un Mixture-of-Experts multimodal denominada «inkling2-loop» en la documentacion del autor. No se han publicado en la informacion disponible el numero total de parametros del modelo original, el numero de expertos, la composicion del dataset ni si hubo fases de RLHF o DPO.

El detalle tecnico relevante de esta variante es la estrategia de cuantizacion mixta: las capas de expertos de las capas 0 a 19 se almacenan en NVFP4, las capas 20 a 23 en MXFP8 y el resto de componentes (en la variante native) en BF16. En la variante q8, la atencion, los embeddings y la LM head se cuantizan a 8-bit affine con tamano de grupo 64, mientras que los pesos de vision se mantienen en BF16 en ambas variantes. La implementacion de la arquitectura inkling2_loop vive en un pull request de mlx-lm (PR 2086) que todavia no esta fusionado en la rama principal.

## Capacidades
- Generacion de texto condicionada por imagenes (image-text-to-text): el modelo acepta entradas combinadas de imagen y texto y produce respuestas en lenguaje natural.
- Razonamiento multimodal: al ser un MoE, dispone de capacidad de computo por token focalizada en subredes especializadas (los parametros exactos no estan disponibles).
- Adecuado para tareas de descripcion de imagenes, generacion de respuestas basadas en contenido visual y analisis de combinaciones de imagen y texto.
- Multilingue: limitado al ingles segun los metadatos de la model card; no se anuncia soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- Capacidad de ejecucion local en Apple Silicon gracias al formato MLX.

## Casos de uso
- Descripcion y etiquetado automatico de imagenes: el modelo puede recibir una imagen y un prompt en ingles para generar descripciones detalladas, util para catalogacion de bases de datos visuales.
- Asistencia de accesibilidad: generacion de descripciones alternativas y explicaciones en ingles para contenidos visuales, orientado a personas con discapacidad visual.
- Analisis de capturas y documentos escaneados: extraccion de informacion textual a partir de imagenes mediante entradas image-text-to-text.
- Asistencia de desarrollo local en Macs: al ejecutarse via MLX en Apple Silicon, permite prototipar tareas multimodales sin depender de servidores remotos.
- Investigacion de cuantizacion multimodal: el par native/q8 con tablas de KL y top-1 agreement sirve como banco de pruebas para estudiar el intercambio precision-rendimiento en MoE multimodales.
- Evaluacion comparativa de hardware: sirve para medir latencia y calidad de modelos MoE multimodales en entornos domesticos o de laboratorio con Apple Silicon.
- Prototipado de asistentes de escritorio con contexto visual: integracion en aplicaciones macOS que necesiten interpretar imagenes y responder en ingles.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad de cuantizacion (coseno de KL media y top-1 agreement frente a los pesos F32 en MLX), evaluadas sobre chunks de 512 tokens de WikiText-2 (80 chunks), chat (40 chunks) y texto held-out (40 chunks). No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano de pesos | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| native | 19,57 GB | 0,0025 | 97,86 % | 0,0190 | 97,34 % | 0,0022 | 98,08 % |
| q8 | 18,09 GB | 0,0028 | 97,69 % | 0,0208 | 96,94 % | 0,0027 | 98,05 % |

Estas cifras indican que la variante q8 reduce el tamano en aproximadamente 1,48 GB respecto a native con un incremento minimo de KL (0,0003-0,0018) y una caida de top-1 de entre 0,17 y 0,40 puntos porcentuales.

## Requisitos de hardware
- Memoria necesaria: los pesos ocupan 19,57 GB (native) o 18,09 GB (q8); en la practica se recomienda disponer de al menos 32 GB de memoria unificada en Apple Silicon para acomodar el modelo, el contexto y el estado de ejecucion.
- GPU recomendadas: equipos Apple Silicon orientados (M-series con 32 GB o mas de memoria unificada). No esta disenado para GPUs NVIDIA; la cuantizacion NVFP4/MXFP8 en la descripcion corresponde a la representacion interna de los pesos, no a un backend CUDA de inferencia.
- Cabida en GPU consumer: si, en Macs con Apple Silicon y memoria suficiente; no se ha validado en GPUs consumer NVIDIA con esta variante MLX.
- Opciones de despliegue: mlx-lm desde la rama `inkling2-mini` del repositorio (PR 2086, no fusionado) y el Model Zoo de Xylolabs (`modelzoo.xylolabs.com/m/inkling-2-mini-mlx/`).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tiempo de descarga/almacenamiento: el repo completo ocupa 37,7 GB (incluye ambas variantes y activos de documentacion).

## Comparativa con modelos similares
| Modelo | Tamano de pesos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Inkling-2-Mini-MLX (native) | 19,57 GB | no disponible | top-1 97,86 % (WT2) frente a F32 | Apache 2.0 + Use Policy | Hugging Face |
| Xylolabs/Inkling-2-Mini-MLX (q8) | 18,09 GB | no disponible | top-1 97,69 % (WT2) frente a F32 | Apache 2.0 + Use Policy | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Apache 2.0 (base) | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoria y tamano en la informacion proporcionada; las cifras comparan variantes del mismo modelo, no modelos distintos.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos especificos; al ser un modelo entrenado solo para ingles, puede degradarse en prompts en otros idiomas.
- Riesgo de alucinacion: al ser un modelo de lenguaje de gran tamano, no esta libre de generacion de contenido inventado; la model card no publica evaluaciones de factualidad.
- Idioma: soporte limitado al ingles. No se garantiza calidad en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0, pero el uso derivado de Inkling-2-Mini esta sujeto tambien a la Model Acceptable Use Policy de Thinking Machines Lab, que puede imponer condiciones adicionales al uso comercial.
- Dependencia de una rama no fusionada: la arquitectura `inkling2_loop` solo existe en el pull request 2086 de mlx-lm; hasta que se fusione, la instalacion requiere compilar desde una rama personal (`jundot/mlx-lm@inkling2-mini`), lo que implica riesgo de cambios incompatibles.
- Exclusividad de plataforma: los pesos en formato MLX estan pensados para Apple Silicon; su uso en otros entornos (CUDA, ROCm, CPU x86) no esta documentado.
- No se documentan capacidades de tool calling, agentes ni modo thinking; asumir su disponibilidad en produccion seria incorrecto.
- La identificacion de capas concretas (0-19 en NVFP4, 20-23 en MXFP8) es especifica de esta conversion y no se garantiza en otras variantes del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/inkling-2-mini-mlx/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Pull request de mlx-lm con la arquitectura inkling2_loop: https://github.com/ml-explore/mlx-lm/pull/2086
- Rama de instalacion: https://github.com/jundot/mlx-lm/tree/inkling2-mini
- Politica de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
