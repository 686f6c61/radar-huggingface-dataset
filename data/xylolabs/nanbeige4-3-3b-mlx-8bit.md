# Xylolabs/Nanbeige4.3-3B-MLX-8bit

## Resumen
Nanbeige4.3-3B-MLX-8bit es la version cuantizada a 8 bits en formato MLX del modelo Nanbeige4.3-3B, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo original lo desarrolla Nanbeige y se presenta como un modelo compacto orientado a tareas agenticas, con arquitectura Looped Transformer y 3B de parametros no de embedding.

Nanbeige4.3-3B esta construido sobre Nanbeige4.2-3B y emplea On-Policy Distillation (OPD) desde el modelo mayor Nanbeige4.3-33B entre las fases de SFT y RL, con el objetivo de cerrar la brecha de capacidad entre escalas. Segun la model card, supera a todas las lineas base de hasta 4B parametros y compite con modelos de 9B a 15B en tareas de codigo, uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento, con un modo Non-Thinking rapido para flujos locales.

La relevancia de esta version concreta radica en su cuantizacion 8-bit mediante OBS (quantized with OBS), que segun los datos del autor mantiene una degradacion media de KL de 0.005864 frente al modelo BF16, con un 97.07% de top-1 en WikiText-2 y un 97.74% en chat. El repositorio ocupa 4.4 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | No disponible (la model card original indica 3B parametros no de embedding; el recuento de parametros del repo aparece sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit MLX (quantized with OBS); existen variantes 6-bit, 4-bit, GGUF y NVFP4 publicadas por el mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`, 8-bit) |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con 3B de parametros no de embedding. Se construye sobre Nanbeige4.2-3B y fue entrenado incorporando On-Policy Distillation (OPD) desde el modelo Nanbeige4.3-33B, situada entre las fases de SFT y RL. La OPD combina alineamiento denso a nivel de token con ponderacion de recompensas a nivel de respuesta, centrando la curacion de datos en turnos criticos, dificiles y propensos a errores donde el modelo profesor destaca y el estudiante aun falla, antes del refinamiento por RL.

La version MLX-8bit ha sido convertida y cuantizada a 8 bits por Xylolabs a partir de la revision upstream `3c941ac5`, cuyos pesos, tokenizador y ficheros de configuracion son identicos byte a byte a la revision `e46ac262` usada para la calibracion. La cuantizacion emplea OBS (quantized with OBS). Los datos de entrenamiento concretos del modelo base (numero de tokens, composicion del dataset) no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto en modo conversacional y agentico.
- Razonamiento y resolucion de tareas complejas con modo Non-Thinking rapido para respuestas de baja latencia.
- Generacion y trabajo con codigo, descrito en la model card como una de las areas clave.
- Uso de herramientas (tool use), con soporte declarado para diversos entornos agenticos (model card indica que generaliza de forma fiable en distintos harness de agentes).
- Tareas de trabajo de oficina profesional y de investigacion profunda, segun los ambitos evaluados en la model card.
- Integracion con la libreria `mlx-lm` para inferencia local en Apple Silicon.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente de programacion en local para desarrolladores con Mac Apple Silicon: ejecutar `mlx-lm` sobre un equipo con chip M-series para autocompletar, explicar y generar codigo sin depender de la nube, aprovechando que el modelo es un 3B orientado a codigo y tool use con tan solo 4.4 GB de pesos.
- Automatizacion agentica con tool calling en prototipos personales: el modelo puede orquestar llamadas a funciones y pasos multi-turno en entornos locales de bajo coste, lo que resulta adecuado por su tamano reducido y sus capacidades declaradas de uso de herramientas.
- Procesado de documentos de oficina en flujos internos: resumen y redaccion de informes o correos en un pipeline privado, instalado en el propio equipo del usuario sin exposicion de datos a terceros.
- Investigacion y extraccion de informacion sobre textos largos en entornos academicos con hardware limitado: al ser un modelo de 3B no embedding y 4.4 GB, puede desplegarse en portatiles para tareas de analisis exploratorio.
- Aplicaciones de chat y asistencia en tiempo real: el modo Non-Thinking proporciona respuestas rapidas adecuadas a interfaces interactivas en local.
- Evaluacion comparativa de cuantizaciones para investigacion: el repositorio incluye metricas de KL y top-1 detalladas (WikiText-2, chat y held-out text) que permiten estudiar el efecto de la cuantizacion 8-bit frente a 6-bit y 4-bit.
- Educacion y docencia en IA: el modelo sirve como ejemplo de distilacion entre escalas (OPD) y de conversiones a formatos locales (MLX, GGUF, NVFP4) para laboratorios de aprendizaje.

## Benchmarks y rendimiento
Los datos publicados en la model card corresponden a la evaluacion de cuantizaciones frente a BF16, medida en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4.40 GB | 0.008645 | 97.07% | 0.002017 | 97.74% | 0.006929 | 97.12% | 0.005864 |
| Xylolabs MLX 6-bit | 3.39 GB | 0.027166 | 94.32% | 0.012319 | 96.18% | 0.030699 | 93.68% | 0.023394 |
| Xylolabs MLX 4-bit | 2.49 GB | 0.178019 | 84.17% | 0.106447 | 87.32% | 0.204412 | 82.04% | 0.162959 |

La model card original del modelo base cita que supera a todos los baselines de hasta 4B parametros en 41 benchmarks y compite con modelos de 9B-15B, pero no se han incluido tablas numericas por benchmark (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada.

## Requisitos de hardware
- VRAM/RAM aproximada para inferencia en MLX 8-bit: aproximadamente 4.4 GB de pesos, segun el tamano del repositorio; anadir memoria adicional para el contexto y los estados intermedios.
- GPU/equipos recomendados: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; la cuantizacion se ha calibrado y evaluado con MLX CUDA en NVIDIA H200 como referencia, aunque el formato esta orientado a `mlx-lm`.
- Cabe en GPU consumer: si, siempre que sea compatible con MLX en Apple Silicon; en NVIDIA consumer (RTX 4090, 4080, etc.) seria mas directo usar la variante GGUF u otra cuantizacion del mismo autor.
- Opciones de despliegue: `mlx-lm` (procedimiento indicado por el autor: `pip install mlx-lm` y `mlx_lm.generate`); tambien existen variantes GGUF y NVFP4 del mismo modelo, ademas del original en Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-8bit (este) | 3B no embedding (tamano del repo 4.4 GB) | No disponible | Mean KL 0.005864 frente a BF16; 97.07% top-1 WikiText-2 | Apache 2.0 | MLX 8-bit en HF; variantes 6-bit, 4-bit, GGUF y NVFP4 |
| Nanbeige4.3-3B (original BF16) | 3B no embedding | No disponible | Referencia BF16 | Apache 2.0 | Hugging Face (repo del modelo base) |
| Nanbeige4.3-33B | 33B (segun nombre) | No disponible | Modelo profesor usado en OPD; mayor escala | No disponible | Hugging Face (`Nanbeige/Nanbeige4.3-33B`) |
| Xylolabs Nanbeige4.3-3B-MLX-6bit | No disponible | No disponible | Mean KL 0.023394 | Apache 2.0 | Hugging Face |
| Xylolabs Nanbeige4.3-3B-MLX-4bit | No disponible | No disponible | Mean KL 0.162959 | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos directos frente a modelos de terceros con benchmarks estandar (MMLU, HumanEval, etc.) en la informacion facilitada; la comparacion se limita a variantes del mismo modelo y a la escala del modelo profesor.

## Limitaciones y advertencias
- Degradacion por cuantizacion: aunque el 8-bit mantiene un KL medio bajo (0.005864), existe una perdida de precision frente al BF16 que puede apreciarse en tareas sensibles a la fidelidad de tokens.
- Riesgo de alucinacion: como en cualquier modelo de lenguaje de 3B de escala, no puede descartarse que genere contenido inexacto, especialmente en investigacion profunda o tareas abiertas.
- Sesgos: no hay informacion sobre sesgos evaluados en los datos proporcionados.
- Contexto e idiomas: no se dispone de datos sobre la longitud de contexto soportada ni sobre el soporte multilingue, por lo que no puede confirmarse su comportamiento en otros idiomas.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y aviso de licencia; revisar `LICENSE` y `NOTICE` del repositorio por las modificaciones de Xylolabs.
- Hardware: el formato MLX y la libreria `mlx-lm` estan orientados a Apple Silicon; fuera de ese entorno conviene usar las variantes GGUF o NVFP4 del mismo autor.
- Fecha de referencia: la revision upstream empleada (`3c941ac5`) y la calibracion (`e46ac262`) se corresponden con los pesos del modelo base indicados por el autor; no hay informacion sobre actualizaciones futuras.
- Recuento de parametros sin verificar en la ficha de Hugging Face; el tamano de pesos no debe inferirse a partir de ese campo.

## Enlaces
- Modelo en Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream empleada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Modelo profesor Nanbeige4.3-33B: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Twitter de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
- Documentacion de benchmarks (referenciada en la model card): BENCHMARKS.md
- CSV de precision por tamano (referenciado en la model card): accuracy-by-size.csv
- Manifiesto del repositorio (referenciado en la model card): MANIFEST
