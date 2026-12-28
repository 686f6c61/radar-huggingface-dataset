# Xylolabs/Nanbeige4.3-3B-MLX-6bit

## Resumen

Nanbeige4.3-3B-MLX-6bit es la cuantizacion en 6 bits para MLX del modelo base Nanbeige/Nanbeige4.3-3B, realizada por Xylolabs. El modelo original, desarrollado por Nanbeige, es un modelo compacto orientado a agentes con arquitectura Looped Transformer y 3B parametros no de embedding. Esta version permite ejecutar el modelo en hardware Apple Silicon mediante la libreria mlx-lm, con un tamano de repositorio de 3,4 GB y pesos en formato safetensors cuantizados con OBS.

El modelo base se presenta como un modelo agentico que cubre programacion, uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento. Segun la informacion del autor, supera a las lineas base de hasta 4B y compite con modelos de 9B-15B en tareas de agente, con soporte de un modo rapido sin razonamiento explicito. La cuantizacion de Xylolabs ofrece un compromiso entre fidelidad respecto a BF16 y tamano en disco, con metricas de divergencia KL y acuerdo top-1 publicadas frente a las variantes de 8, 4 y 3 bits.

Es relevante ahora porque permite desplegar localmente en Macs un modelo agentico de 3B con perdidas de fidelidad moderadas (KL medio de 0,023 frente a BF16 y acuerdo top-1 de entorno al 94-96% segun el conjunto de evaluacion), lo que facilita flujos de trabajo locales sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 3B parametros no de embedding (segun model card del modelo base); recuento total no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit (OBS); el autor publica tambien variantes MLX 8-bit, 4-bit y 3-bit, GGUF y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3,4 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer, construida sobre Nanbeige4.2-3B, con 3B parametros no de embedding. Segun la model card, el entrenamiento del modelo base incorpora On-Policy Distillation (OPD) desde Nanbeige4.3-33B entre las fases de SFT y RL, combinando alineamiento denso a nivel de token con ponderacion de recompensa a nivel de respuesta y centrando la curacion de datos en turnos criticos, dificiles y propensos a errores. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

La version aqui descrita es una conversion a MLX y cuantizacion de 6 bits realizada por Xylolabs mediante OBS, a partir de la revision 3c941ac5 del modelo base (identica byte a byte a la revision e46ac262 usada para calibracion). El resto de procesos de entrenamiento o ajuste posteriores a la cuantizacion no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en el pipeline text-generation.
- Capacidades agenticas: la model card del modelo base menciona uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento.
- Programacion y generacion de codigo (segun la model card del modelo base).
- Modo sin razonamiento explicito ("Non-Thinking mode") para flujos locales con baja latencia, segun el autor del modelo base.
- Generalizacion entre distintos armazones de agente ("agent harnesses"), segun la model card del modelo base.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistente local en Mac para generacion de texto: con `mlx-lm` y los pesos de 3,4 GB, el modelo se puede ejecutar desde linea de comandos en un equipo Apple Silicon para tareas de redaccion y respuesta tecnica sin conexion.
- Automatizacion agentica en local: el modelo base esta orientado a uso de herramientas y razonamiento en varios pasos, por lo que puede integrarse en flujos de agente que llamen a APIs locales o scripts de sistema.
- Generacion de codigo en entornos de desarrollo locales: segun la model card del modelo base, el modelo cubre tareas de programacion, lo que permite asistencia de codigo en editores o pipelines sin depender de servicios en la nube.
- Investigacion profunda y sintesis de documentos: el modelo base se presenta para tareas de investigacion; puede usarse para resumir y estructurar informacion en flujos locales.
- Trabajo de oficina automatizado: la model card menciona tareas de oficina profesionales; el modelo puede emplearse en generacion de borradores, correspondencia y documentos estructurados.
- Evaluacion y prototipado con bajo consumo de memoria: al ser una cuantizacion de 6 bits, es adecuado para experimentar con modelos agenticos de 3B en equipos con memoria unificada limitada, con un KL medio de 0,023 frente a BF16.
- Inferencia en entornos sin GPU NVIDIA: al estar en formato MLX, permite probar el modelo en hardware Apple y comparar resultados con las variantes GGUF y NVFP4 que ofrece el mismo autor.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con MLX CUDA (mlx 0.32.5, mlx-lm) sobre WikiText-2, chat y texto reservado.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07% | 0,002017 | 97,74% | 0,006929 | 97,12% | 0,005864 | 25/33 + 6/7 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32% | 0,012319 | 96,18% | 0,030699 | 93,68% | 0,023394 | 24/33 + 5/7 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17% | 0,106447 | 87,32% | 0,204412 | 82,04% | 0,162959 | 26/33 + 6/7 |
| MLX 3-bit | 2,36 GB | 0,299767 | 78,58% | 0,166858 | 83,90% | 0,289334 | 78,40% | 0,251986 | 24/33 + 6/7 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB para los pesos en 6 bits mas el espacio de contexto y cache KV, que no esta cuantificado en la informacion disponible. En Apple Silicon se emplea memoria unificada.
- GPU recomendadas: no se indican GPU concretas; las pruebas del autor se realizaron en NVIDIA H200 con MLX CUDA. En Apple Silicon se requiere hardware compatible con MLX.
- Compatibilidad con GPU de consumo: no esta confirmada en la informacion disponible; al ser formato MLX, el uso principal es Apple Silicon.
- Opciones de despliegue: `mlx-lm` (libreria oficial del formato); el mismo autor publica variantes GGUF (compatible con llama.cpp u Ollama) y NVFP4.
- Latencia y throughput: no disponibles. El modelo base dispone de un modo sin razonamiento explicito descrito como de respuesta rapida para flujos locales, pero no se ofrecen cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-6bit | 3B no de embedding | No disponible | MLX safetensors, 6-bit | Apache 2.0 | Cuantizacion OBS; KL medio 0,023 vs BF16 |
| Nanbeige4.3-3B-MLX-8bit | 3B no de embedding | No disponible | MLX safetensors, 8-bit | Apache 2.0 | 4,40 GB; KL medio 0,0059 |
| Nanbeige4.3-3B-MLX-4bit | 3B no de embedding | No disponible | MLX safetensors, 4-bit | Apache 2.0 | 2,49 GB; KL medio 0,163 |
| Nanbeige4.3-33B | No disponible | No disponible | No disponible | No disponible en la informacion | Modelo profesor usado para OPD segun la model card |

No hay datos de otros modelos comparables de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion de 6 bits introduce perdida de fidelidad: el KL medio frente a BF16 es de 0,023 y el acuerdo top-1 baja al 94,32% en WikiText-2 y al 93,68% en texto reservado, por lo que puede degradar tareas sensibles.
- La arquitectura, el contexto y los idiomas del modelo base no estan detallados en la informacion proporcionada; conviene consultar la model card del modelo original antes de asumir capacidades concretas.
- La model card no especifica sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto; estos aspectos deben evaluarse en produccion.
- Licencia Apache 2.0: permite uso comercial, pero es necesario revisar los archivos LICENSE y NOTICE del repositorio por si contienen condiciones adicionales de redistribucion.
- El modelo esta cuantizado para MLX; desplegarlo en otros entornos requiere las variantes GGUF o NVFP4 del mismo autor o el modelo base sin cuantizar.
- No se han publicado resultados de benchmarks de rendimiento en tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las unicas metricas publicadas son de fidelidad de cuantizacion.
- El recuento de parametros de la informacion de Hugging Face no esta verificado; la cifra de 3B procede de la model card del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo previo del base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Revision del base usada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-3bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organizacion Nanbeige en GitHub: https://github.com/Nanbeige/
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
