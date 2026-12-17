# Xylolabs/Nanbeige4.3-3B-MLX-4bit

## Resumen

Nanbeige4.3-3B-MLX-4bit es una cuantizacion en 4 bits del modelo Nanbeige4.3-3B, realizada por Xylolabs para su uso con la libreria mlx-lm de Apple. El modelo base, desarrollado por Nanbeige, es un modelo agentico compacto de aproximadamente 3.000 millones de parametros (sin contar embeddings) construido sobre Nanbeige4.2-3B, con una arquitectura Looped Transformer. Esta pensado para tareas de programacion, uso de herramientas, trabajo de oficina profesional, investigacion profunda y razonamiento.

La relevancia de esta version concreta radica en que reduce el peso del modelo a 2,49 GB, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada limitada, manteniendo un acuerdo top-1 con el modelo BF16 original del 87,32% en chat y del 84,17% en WikiText-2. La cuantizacion se realizo con OBS (Optimal Brain Surgeon) sobre los pesos convertidos a formato MLX.

El modelo base emplea destilacion on-policy (OPD) desde Nanbeige4.3-33B entre las fases de SFT y RL, lo que segun el autor le permite superar a todos los modelos de 4B o menos en 41 benchmarks y liderar frente a modelos de 9B y 15B. Esta version cuantizada esta orientada a inferencia local en macOS con mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (segun model card del modelo base) |
| Parametros totales | 3B no-embedding (segun model card del modelo base); el recuento del repo no esta verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX, cuantizado con OBS); existen variantes 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 2,5 GB |
| Libreria | mlx-lm |
| Modelo base | Nanbeige/Nanbeige4.3-3B (revision 3c941ac5) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un Looped Transformer de 3B parametros no-embedding, construido sobre Nanbeige4.2-3B. La innovacion principal del entrenamiento es la destilacion on-policy (OPD) desde el modelo profesor Nanbeige4.3-33B, aplicada entre las fases de SFT y RL. Segun la model card, esta destilacion combina alineacion densa a nivel de token con ponderacion de recompensa a nivel de respuesta, centrando la curacion de datos en turnos criticos y propensos a error donde el profesor destaca y el estudiante aun falla.

Esta version concreta es una conversion a MLX y cuantizacion en 4 bits realizada por Xylolabs mediante OBS. La calibracion se hizo contra el modelo BF16 en WikiText-2, chat y texto retenido, midiendo divergencia KL y acuerdo top-1. Los pesos, tokenizer y ficheros de configuracion del modelo base son identicos byte a byte a la revision de referencia usada en la calibracion.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y en modo Non-Thinking rapido para flujos locales de baja latencia.
- Programacion y resolucion de tareas de codigo, incluyendo tareas de horizonte largo segun los benchmarks citados (DeepSWE, Terminal-Bench 4.1).
- Uso de herramientas (tool use) y trabajo agentico, con generalizacion entre distintos arneses de agente segun la model card.
- Trabajo de oficina profesional (OfficeQA-Pro v2) e investigacion profunda.
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de programacion local en macOS: el modelo puede ejecutarse con mlx-lm en un Mac con Apple Silicon y gestionar generacion de codigo y tareas de terminal, aprovechando su rendimiento en benchmarks agenticos como Terminal-Bench 4.1.
- Automatizacion de agentes con uso de herramientas: al soportar tool use y generalizar entre arneses, puede integrarse en pipelines de agentes que llamen a APIs y ejecuten acciones multi-paso.
- Procesado de documentos de oficina: su evaluacion en OfficeQA-Pro v2 lo hace adecuado para tareas de extraccion y analisis de documentos profesionales en local.
- Investigacion profunda asistida: el modelo puede encadenar busquedas y sintesis de informacion en flujos de razonamiento multi-paso.
- Prototipado rapido en desarrollo: con 2,49 GB de pesos y modo Non-Thinking, permite iterar sobre prompts y flujos en un portatil sin GPU dedicada.
- Despliegue en entornos con privacidad estricta: al ejecutarse localmente con mlx-lm, los datos no salen del dispositivo, util en escenarios con requisitos de confidencialidad.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten decidir entre 4, 6 y 8 bits segun la memoria disponible y la fidelidad requerida.

## Benchmarks y rendimiento

La model card de esta version cuantizada publica metricas de fidelidad frente al modelo BF16, medidas en NVIDIA H200 con MLX CUDA (mlx 0.32.5, mlx-lm):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 4,40 GB | 0,008645 | 97,07% | 0,002017 | 97,74% | 0,006929 | 97,12% | 0,005864 | 25/33 + 6/7 |
| Xylolabs MLX 6-bit | 3,39 GB | 0,027166 | 94,32% | 0,012319 | 96,18% | 0,030699 | 93,68% | 0,023394 | 24/33 + 5/7 |
| Xylolabs MLX 4-bit | 2,49 GB | 0,178019 | 84,17% | 0,106447 | 87,32% | 0,204412 | 82,04% | 0,162959 | 26/33 + 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version cuantizada. La model card del modelo base menciona superioridad sobre modelos de 4B o menos en 41 benchmarks y liderazgo frente a modelos de 9B y 15B, pero sin cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2,5 GB de pesos en 4-bit, mas overhead de contexto y KV cache; el total depende de la longitud de contexto, que no esta disponible.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (memoria unificada). La calibracion se realizo en NVIDIA H200 con MLX CUDA, por lo que tambien es ejecutable en CUDA con mlx.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; en GPU NVIDIA de consumo mediante MLX CUDA, aunque no es el ecosistema principal.
- Opciones de despliegue: mlx-lm (libreria oficial de esta version); existen formatos GGUF y NVFP4 del mismo autor para otros runners.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-4bit (este) | 3B no-embedding | no disponible | 87,32% top-1 en chat vs BF16; 84,17% en WikiText-2 | Apache 2.0 | Hugging Face (MLX) |
| Nanbeige4.3-3B-MLX-6bit | 3B no-embedding | no disponible | 96,18% top-1 en chat; 94,32% en WikiText-2 | Apache 2.0 | Hugging Face (MLX) |
| Nanbeige4.3-3B-MLX-8bit | 3B no-embedding | no disponible | 97,74% top-1 en chat; 97,07% en WikiText-2 | Apache 2.0 | Hugging Face (MLX) |
| Nanbeige4.3-3B (BF16 original) | 3B no-embedding | no disponible | referencia de calibracion | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes (por ejemplo, de la categoria de 3B-4B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada notablemente la fidelidad: el acuerdo top-1 baja al 84,17% en WikiText-2 y al 82,04% en texto retenido, frente al 97% o mas de las variantes de 6 y 8 bits. Para tareas sensibles a la precision conviene usar 6 u 8 bits.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto en la documentacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de 3B, cabe esperar mayor propension que modelos de mayor escala.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse los ficheros LICENSE y NOTICE del repositorio por las modificaciones introducidas por Xylolabs.
- El formato MLX limita el despliegue fuera del ecosistema Apple/mlx; para otros entornos existen las variantes GGUF y NVFP4 del mismo autor.
- El modelo esta orientado a casos agenticos; su comportamiento en tareas genericas de chat puede diferir del esperado en modelos instruct convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision del modelo base usada en calibracion: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Modelo profesor Nanbeige4.3-33B: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo predecesor Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de benchmark del repositorio: BENCHMARKS.md, accuracy-by-size.csv, MANIFEST (en el propio repositorio de Hugging Face)
