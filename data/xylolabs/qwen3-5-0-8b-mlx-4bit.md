# Xylolabs/Qwen3.5-0.8B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-0.8B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo multimodal Qwen/Qwen3.5-0.8B de Qwen (Alibaba), preparada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo original es un modelo de 0,8 mil millones de parametros con capacidad image-text-to-text y perfil conversacional; esta version preserva la torre de vision en BF16 y cuantiza el resto de pesos con una combinacion de OBS y GPTQ.

El interes practico de esta ficha radica en que permite ejecutar un modelo multimodal conversacional en equipos con memoria unificada de Apple (Mac con chip M-series) con un peso en disco de apenas 0,65 GB, lo que lo hace apto para prototipado local, aplicaciones de escritorio y despliegues en dispositivos sin GPU dedicada. Ademas, el repositorio incluye un drafter MTP en 8 bits para decodificacion especulativa en oMLX (>= 0.8.6rc1), orientado a reducir latencia en generacion autoregresiva.

La informacion disponible no detalla la arquitectura interna ni la longitud de contexto del modelo base; todos los datos tecnicos expuestos a continuacion provienen de la model card de la cuantizacion y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-0.8B; el repositorio indica torre de vision en BF16 y uso de mlx-lm) |
| Parametros totales | no disponible (el ID indica 0,8B; el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (OBS/GPTQ), torre de vision preservada en BF16; existen variantes 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP en 8-bit (model-mtp.safetensors, 24 MB) |
| Tamano del repositorio | 0,7 GB (pesos 4-bit: 0,65 GB) |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364) |
| Descargas / likes | 296 / 0 |
| Fecha de creacion / actualizacion | 2026-12-07 / 2026-12-26 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.5-0.8B en los materiales proporcionados (tipo de transformer, atencion, composicion del dataset, numero de tokens de entrenamiento o si hubo RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion: Xylolabs convirtio los pesos del modelo base a formato MLX y aplico cuantizacion 4-bit con una tecnica que combina OBS y GPTQ, manteniendo la torre de vision en BF16. El resultado se distribuye como safetensors para mlx-lm.

La innovacion tecnica destacable del paquete es el drafter MTP (multi-token prediction) en 8 bits incluido en el repositorio `model-mtp.safetensors` (24 MB, 29 tensores `language_model.mtp.*`), que habilita decodificacion especulativa en oMLX >= 0.8.6rc1 con `mtp_enabled = true`. La model card reporta tambien mediciones de fidelidad de la cuantizacion frente a la referencia BF16 en WikiText-2, chat y un conjunto held-out, con KL y acuerdo top-1, aunque no aporta resultados de benchmarks estandar (MMLU, HumanEval, etc.).

## Capacidades

- Generacion de texto y modo conversacional multi-turno (tag conversational en el repositorio).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con la torre de vision preservada en BF16 para mantener calidad en la modalidad visual.
- Decodificacion especulativa mediante drafter MTP en oMLX (>= 0.8.6rc1) con `mtp_enabled = true`.
- Ejecucion local en Apple Silicon mediante mlx-lm.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (el campo de idiomas del repositorio no esta informado).
- Capacidades de audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente visual de escritorio en macOS: el modelo puede integrarse en una aplicacion nativa via mlx-lm para describir imagenes, responder preguntas sobre capturas de pantalla o extraer informacion de documentos escaneados; su tamano de 0,65 GB lo hace viable en cualquier Mac con chip M-series.
- Clasificacion y etiquetado de imagenes en local: para pipelines donde no se puede enviar contenido a la nube, la cuantizacion 4-bit con torre de vision BF16 permite mantener calidad visual razonable con baja huella de memoria.
- Prototipado rapido de aplicaciones multimodales: los desarrolladores pueden arrancar el modelo con `mlx_lm.generate` en un comando y validar ideas de producto antes de invertir en modelos de mayor tamano.
- Asistencia a accesibilidad: traduccion de imagenes a descripciones de texto en tiempo real en dispositivos Apple, aprovechando la decodificacion especulativa MTP para reducir latencia percibida.
- Extraccion de informacion de recibos y formularios: el modelo recibe la imagen y devuelve campos estructurados; al ejecutarse en local cumple con requisitos de privacidad para datos sensibles.
- Educacion y demos interactivas: al ser un modelo pequeno y de licencia Apache 2.0, es adecuado para entornos de docencia donde se ensena cuantizacion e inferencia en Apple Silicon sin infraestructura de GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL y top-1 frente a BF16, util para equipos que necesitan decidir entre las variantes 4, 6 y 8 bits segun presupuesto de memoria y tolerancia a perdida de calidad.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks estandar de tareas.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,65 GB | 0,063234 | 84,86% | 0,082466 | 84,34% | 0,076741 | 84,17% | 6/7 |
| Xylolabs MLX 6-bit | 0,84 GB | 0,004391 | 96,00% | 0,005776 | 95,62% | 0,005256 | 95,62% | 6/7 |
| Xylolabs MLX 8-bit | 1,02 GB | 0,001132 | 97,99% | 0,001239 | 98,09% | 0,001217 | 97,89% | 6/7 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: aproximadamente 0,7 GB de pesos en disco y menos de 1,5 GB de memoria en inferencia para la cuantizacion 4-bit; el drafter MTP anade 24 MB.
- GPU recomendadas: Apple Silicon con memoria unificada (Series M1, M2, M3, M4); el modelo esta pensado para MLX, no para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon, incluso con 8 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX (>= 0.8.6rc1 para MTP especulativo). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, ya que el formato de pesos es especifico de MLX.
- Latencia y throughput: no disponible; la model card solo menciona la existencia de decodificacion especulativa MTP, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-4bit (este) | ~0,8B (no verificado) | no disponible | MLX safetensors, Apple Silicon | Apache 2.0 | KL WikiText-2 0,063234; top-1 84,86% |
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | ~0,8B | no disponible | MLX safetensors | Apache 2.0 | KL WikiText-2 0,004391; top-1 96,00% |
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | ~0,8B | no disponible | MLX safetensors | Apache 2.0 | KL WikiText-2 0,001132; top-1 97,99% |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Safetensors (upstream) | Apache 2.0 | no disponible en esta ficha |

No hay datos en la informacion disponible para comparar con modelos de otros fabricantes (Llama, Gemma, Phi) de tamano similar; las unicas alternativas documentadas son las variantes de mayor precision del mismo autor.

## Limitaciones y advertencias

- La cuantizacion 4-bit degrada la fidelidad respecto a BF16: el acuerdo top-1 en WikiText-2 cae al 84,86% frente al 97,99% de la variante 8-bit; en tareas sensibles a precision conviene valorar las variantes 6 u 8 bits.
- Sesgos conocidos: no disponible; no se ha publicado documentacion sobre sesgos del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: inherente a un modelo de 0,8B parametros y agravado por la cuantizacion; no apto para tareas cuyo coste de error sea alto sin verificacion humana.
- Limitaciones de contexto e idioma: no se dispone de datos sobre longitud de contexto ni de idiomas soportados; el campo de idiomas del repositorio esta vacio, por lo que no se puede garantizar calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; conviene revisar tambien la licencia del modelo base Qwen/Qwen3.5-0.8B.
- El repositorio no esta verificado en cuanto a recuento de parametros; el ID sugiere 0,8B pero no debe inferirse tamano exacto de pesos o VRAM a partir de ello.
- Compatibilidad: los pesos son especificos de MLX, por lo que no funcionan en CUDA sin reconversion; no hay soporte documentado de vLLM, llama.cpp ni Ollama.
- El despliegue recomendado (`mlx_lm`, `oMLX`) ata la inferencia al ecosistema Apple Silicon; en entornos Linux/CUDA habria que recurrir al modelo base o a una cuantizacion distinta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantizacion (referenciado en el README): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficha de benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit/blob/main/BENCHMARKS.md
