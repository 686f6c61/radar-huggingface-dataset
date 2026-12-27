# Xylolabs/Qwen3.5-0.8B-MLX-6bit

## Resumen

Qwen3.5-0.8B-MLX-6bit es una version cuantizada a 6 bits del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por Xylolabs (organizacion vinculada al proyecto Tensix-BFP-GPTQ) en formato MLX para ejecucion en Apple Silicon. El modelo combina un tower de vision en BF16 con un language model cuantizado a 6 bits mediante una metodologia propia de cuantizacion OBS/GPTQ, reduciendo el peso total a aproximadamente 0.84 GB.

El problema que resuelve es permitir inferencia multimodal (image-text-to-text y conversacional) de un modelo de 0.8B de parametros en hardware Apple con memoria unificada, manteniendo una fidelidad alta respecto a la referencia BF16: 96.00% de top-1 en WikiText-2, 95.62% en Chat y 95.62% en Held-out, segun la model card. Su relevancia radica en que la cuantizacion a 6 bits logra un equilibrio entre tamano (0.84 GB) y degradacion (KL media muy baja, 0.004-0.006), frente al 4-bit del mismo autor (84.86% top-1) y muy cerca del 8-bit (97.99% top-1) que ocupa 1.02 GB.

La model card incluye tanto el 6-bit como el 4-bit y el 8-bit, ademas de un drafter MTP especulativo de 8 bits (24 MB) anadido el 2026-12-20 para decodificacion especulativa en oMLX >= 0.8.6rc1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5, language model + tower de vision BF16); detalles completos no disponibles |
| Parametros totales | 0.8B (segun nombre del modelo base); recuento no verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit (este repo); variantes hermanas 4-bit y 8-bit; interpolacion OBS/GPTQ con tower de vision preserves en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors; drafter MTP opcional en safetensors (24 MB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-0.8B (revision 2fc06364 en el pipeline de cuantizacion). La model card no detalla la arquitectura interna del modelo base mas alla de identificar un language model y un tower de vision, este ultimo conservado en BF16 durante la cuantizacion. El tag `image-text-to-text` y el `pipeline_tag` confirman capacidades multimodales de entrada imagen + texto y salida de texto.

La contribucion tecnica de esta ficha es la cuantizacion: Xylolabs aplica una metodologia propia denominada OBS/GPTQ (calibracion con observacion y GPTQ) para producir pesos MLX de 6 bits. Los datos de la model card muestran que la fidelidad respecto a la referencia BF16 se mantiene muy cercana: KL en WikiText-2 de 0.004391 (top-1 96.00%), KL en Chat de 0.005776 (top-1 95.62%) y KL en Held-out de 0.005256 (top-1 95.62%), con una verificacion de respuestas de 6/7. El repo incluye ademas un drafter MTP de 8 bits (29 tensores `language_model.mtp.*`) para decodificacion especulativa, que reduce la latencia en entornos oMLX. No se informa de tokens de entrenamiento, composicion del dataset, ni si el modelo base fue sometido a RLHF/DPO.

## Capacidades

- Generacion de texto moderada: tareas de conversacion multi-turno en modelos de 0.8B.
- Entrada multimodal imagen + texto con tower de vision en BF16, segun el pipeline `image-text-to-text`.
- Conversacion y chat (tags `conversational`).
- Decodificacion especulativa mediante drafter MTP opcional (`model-mtp.safetensors`, 24 MB), pensada para oMLX >= 0.8.6rc1.
- Ejecucion en Apple Silicon a traves de `mlx-lm` en local, sin necesidad de GPU dedicada.
- Soporte de cuantizacion elegible entre 4, 6 y 8 bits segun presupuesto de memoria y fidelidad.
- Capacidades de tool calling, agentes, razonamiento matematico extenso o multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado rapido en Apple Silicon: ejecutar generacion texto e imagen en un MacBook con memoria unificada; el repo pesa 0.9 GB y el modelo 0.84 GB, lo que permite cargarlo en un portatil comun.
- Asistente conversacional embebido y ligero: aprovechar el perfil de 0.8B para aplicaciones donde la latencia y el consumo importan mas que el razonamiento profundo, como automatizacion de respuestas cortas en un entorno de escritorio.
- Analisis de imagenes de baja complejidad: validacion de capturas, lectura de texto en imagenes sencillas o descripcion inicial de imagenes en pipelines offline, siempre dentro de las limitaciones de un 0.8B.
- Aplicaciones offline o con requisitos de privacidad: la ejecucion local via `mlx-lm` evita enviar imagenes o texto a servicios cloud, adecuado para entornos donde el tratamiento de datos debe permanecer en el dispositivo.
- Integracion en entornos oMLX con decodificacion especulativa: usar el drafter MTP de 8 bits para reducir latencia en servidores locales de desarrollo sobre hardware Apple.
- Docencia e investigacion: base escalable para comparar el impacto de la cuantizacion 4/6/8 bits sobre fidelidad, con las cifras KL y top-1 publicadas como referencia reproducible.
- Tests de regresion de pipelines multimodales: usar el 6-bit como aproximacion de bajo coste al BF16 para validaciones continuas en CI local.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad respecto a la referencia BF16 (KL y top-1 agreement), no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de capacidad estandar en la informacion disponible.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit (este) | 0.84 GB | 0.004391 | 96.00% | 0.005776 | 95.62% | 0.005256 | 95.62% | 6/7 |
| Xylolabs MLX 4-bit | 0.65 GB | 0.063234 | 84.86% | 0.082466 | 84.34% | 0.076741 | 84.17% | 6/7 |
| Xylolabs MLX 8-bit | 1.02 GB | 0.001132 | 97.99% | 0.001239 | 98.09% | 0.001217 | 97.89% | 6/7 |

El 6-bit mejora claramente al 4-bit (top-1 pasa de ~84-85% a ~96%) con un incremento de solo 0.19 GB, y se queda a menos de dos puntos del 8-bit que ocupa 0.18 GB adicionales.

## Requisitos de hardware

- VRAM / memoria unificada: ~0.84 GB para los pesos 6-bit; el repositorio completo ocupa 0.9 GB. Sumar overhead de KV cache y runtime de `mlx-lm`, no cuantificado en la informacion disponible.
- GPU objetivo: Apple Silicon con memoria unificada (M1 y posteriores; la model card no enumera chips concretos). No esta indicado soporte en GPU NVIDIA via este repo, porque el formato es MLX.
- Cabe en consumer hardware: si, en equipos Apple con al menos ~2-4 GB de memoria unificada libre; no se confirma compatibilidad directa con RTX 4090 u otras GPU dedicadas en este formato.
- Despliegue: `mlx_lm.generate`, `omlx serve` (con `mtp_enabled = true` en oMLX >= 0.8.6rc1 para decodificacion especulativa), y descarga via `hf download`. No esta indicado vLLM, llama.cpp ni Ollama para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada; el unico dato indirecto es la existencia de un drafter MTP de 24 MB pensado para acelerar la generacion especulativa.

## Comparativa con modelos similares

No se dispone de cifras de benchmarks estandar ni de contexto para el modelo base Qwen/Qwen3.5-0.8B dentro de la informacion proporcionada. La comparativa viable es entre variantes del mismo autor:

| Modelo | Tamano | Fidelidad top-1 (WikiText-2 / Chat / Held-out) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Xylolabs MLX 6-bit (este) | 0.84 GB | 96.00% / 95.62% / 95.62% | Apache-2.0 | Hugging Face |
| Xylolabs MLX 4-bit | 0.65 GB | 84.86% / 84.34% / 84.17% | Apache-2.0 | Hugging Face |
| Xylolabs MLX 8-bit | 1.02 GB | 97.99% / 98.09% / 97.89% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de 0.8B parametros: la capacidad de razonamiento, codigo y matematicas complejas es limitada por tamano; no debe esperarse rendimiento de modelos de mayor escala.
- La model card no proporciona datos de contexto, idiomas ni composicion del entrenamiento, lo que impide anticipar su comportamiento en tareas multilingues o de contexto largo.
- Riesgo de alucinacion inherente a modelos pequenos; la "Answer check" de 6/7 en el repositorio indica que la cuantizacion puede alterar respuestas concretas, incluso en 6-bit y 8-bit.
- La evaluacion publicada mide fidelidad respecto al BF16, no capacidad real en benchmarks estandar; el rendimiento en tareas productivas no esta validado por el autor.
- Formato exclusivo MLX: no es compatible con stacks habituales (vLLM, TGI, llama.cpp) sin conversion adicional.
- La decodificacion especulativa con MTP requiere oMLX >= 0.8.6rc1 y una configuracion especifica (`mtp_enabled = true`).
- Aunque la licencia es Apache-2.0, se recomienda revisar las obligaciones y avisos de la model card del modelo base Qwen/Qwen3.5-0.8B.
- El recuento de parametros (0.8B) procede del nombre del modelo y no ha sido verificado por Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Tensix-BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (relativo al repo): ./BENCHMARKS.md
