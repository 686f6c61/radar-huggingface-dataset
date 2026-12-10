# UraionLabs/MiniCPM5-2B-oQ2e

## Resumen

MiniCPM5-2B-oQ2e es una cuantizacion mixta de precision en formato MLX del modelo OpenBMB/MiniCPM5-2B, publicada por Uraion Labs. El modelo base, desarrollado por OpenBMB, es un transformer de tipo `LlamaForCausalLM` con 2.516.756.480 parametros totales (aproximadamente 1.980 millones no pertenecientes a embeddings) y una ventana de contexto nativa de 131.072 tokens. Esta variante concreta aplica el flujo de cuantizacion oQe de oMLX con asignacion de sensibilidad guiada por matriz de importancia, comprimiendo los pesos hasta un tamano de 0,88 GB con una precision efectiva de aproximadamente 2,8 bits por peso.

El objetivo del checkpoint es permitir la inferencia local de un modelo de 2B con contexto largo en equipos Apple Silicon (macOS), donde la memoria unificada es un recurso compartido y limitado. Al reducir el peso del modelo por debajo de 1 GB, se libera espacio para la cache KV necesaria para explotar los 131k tokens de contexto, algo inviable con el modelo original en BF16 (que ocuparia alrededor de 5 GB solo en pesos).

La relevancia actual radica en la combinacion de tres factores: un modelo base de categoria 2B con capacidades agenticas y de tool calling, una ventana de contexto poco habitual en esta franja de tamano y una cuantizacion agresiva pero selectiva que preserva las capas mas sensibles en 5 y 6 bits. Es una pieza adecuada para prototipado de agentes y asistentes de codigo en portatiles, no para despliegues de servidor de alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only `LlamaForCausalLM` (GQA: 16 cabezas Q / 2 cabezas KV, dimension de cabeza 128, 42 capas) |
| Parametros totales | 2.516.756.480 (~2,52B); no-embedding: 1.981.982.720 (~1,98B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | oQ2e: base 2 bits con mezcla 2/5/6 bits (10 capas a 5 bits, 6 capas a 6 bits, `lm_head` a 6 bits), grupo de 64, modo affine; tensores no cuantizados en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (repo de 0,9 GB; archivo de pesos de 0,88 GB / 900,44 MB) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura LLaMA estandar con Grouped-Query Attention: 42 capas, 16 cabezas de consulta y 2 cabezas de clave-valor con dimension de cabeza de 128, lo que reduce el coste de la cache KV frente a atencion multi-cabeza completa. Esta eleccion es especialmente relevante para el contexto de 131.072 tokens, ya que la cache KV crece de forma lineal con la longitud de secuencia y el numero de cabezas KV. Al ser una arquitectura estandar, el checkpoint es ejecutable sin modificaciones en runtimes que soporten el grafo LLaMA.

El entrenamiento del modelo original se realizo con el curriculo de datos UltraData de OpenBMB, que incluye Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de conjuntos especificos de SFT para agentes y de RL sugiere un post-entrenamiento orientado a function calling, generacion de salida estructurada y flujos de asistente de codigo. Los detalles exactos de volumen de tokens, composicion porcentual del dataset y algoritmos de preferencia (RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta variante es la cuantizacion oQe de oMLX: en lugar de aplicar una precision uniforme, asigna bits por capa segun una matriz de importancia calculada sobre un conjunto de calibracion de 294 muestras (`oqe_code_multilingual`). El resultado es una base de 2 bits con 16 excepciones (10 capas a 5 bits, 6 capas a 6 bits y la cabeza de salida a 6 bits), lo que concentra la precision donde mas afecta a la calidad de generacion.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 131.072 tokens.
- Razonamiento y resolucion de problemas, segun los tags del modelo base.
- Generacion y asistencia de codigo, incluyendo razonamiento sobre repositorios completos gracias al contexto largo.
- Tool calling y function calling, con soporte para generacion de salida estructurada.
- Flujos agenticos y razonamiento multi-paso.
- Capacidades multilingues limitadas a ingles y chino.
- Inferencia local en Apple Silicon mediante oMLX y mlx-lm.
- No se ha documentado soporte de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de codigo en portatil: el modelo puede cargarse en memoria unificada de un Mac y analizar archivos o fragmentos de repositorio de hasta 131k tokens, lo que permite razonar sobre dependencias entre modulos sin trocear el contexto.
- Agente local con tool calling: integrado en un bucle agentico que invoca funciones (lectura de ficheros, llamadas HTTP, consultas a bases de datos) mediante salida estructurada, con la ventaja de que no requiere conexion a la nube ni coste por token.
- Prototipado de chatbots de atencion al cliente: conversaciones multi-turno con historial largo, adecuado para pruebas de concepto en local antes de migrar a un modelo mayor en produccion.
- Extraccion de informacion de documentos extensos: resumen y pregunta-respuesta sobre contratos, informes o documentacion tecnica que quepan en la ventana de contexto, ejecutado en el propio dispositivo por motivos de privacidad.
- Automatizacion de tareas de desarrollo en CI/CD: generacion de parches, mensajes de commit o revisiones preliminares de diff en runners macOS con Apple Silicon, donde el bajo consumo de memoria del checkpoint de 0,88 GB deja margen para el resto del pipeline.
- Evaluacion comparativa de cuantizaciones: sirve como variante extrema de la familia oQ para medir la degradacion de calidad frente a oQ3e, oQ4e u oQ8e en tareas concretas antes de fijar una version para despliegue.
- Ensenanza e investigacion: experimentacion con modelos de 2B en laboratorios con hardware de consumo, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita una media de 53,9 en el conjunto de evaluacion propio de OpenBMB para el modelo base MiniCPM5-2B, pero no desglosa las tareas ni proporciona cifras de esta variante cuantizada, por lo que no es posible presentar una tabla comparativa fiable.

## Requisitos de hardware

- VRAM/memoria unificada para pesos: 0,88 GB en esta variante oQ2e; aproximadamente 5 GB para el modelo base en BF16.
- Memoria adicional para cache KV: con GQA de 2 cabezas KV y dimension de cabeza 128, la cache crece de forma moderada, pero a 131k tokens sigue siendo el factor dominante; se recomienda reservar varios GB adicionales si se pretende usar el contexto completo.
- GPU recomendadas: el checkpoint esta pensado para Apple Silicon (series M1, M2, M3 y M4, especialmente variantes Pro, Max y Ultra por su mayor memoria unificada). No es un checkpoint CUDA y no se ejecuta directamente en A100, H100 ni RTX 4090 sin reconvertir los pesos.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada para contextos cortos; para contextos largos se recomienda 16 GB o mas.
- Opciones de despliegue: oMLX (runtime de alto rendimiento para MLX) y mlx-lm. No es compatible de forma nativa con vLLM, llama.cpp, Ollama ni TGI, que requieren formatos GGUF o safetensors estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Tamano en disco |
|---|---|---|---|---|---|
| MiniCPM5-2B-oQ2e (esta ficha) | ~2,52B | 131.072 | MLX safetensors / oMLX, mlx-lm | Apache-2.0 | 0,88 GB |
| MiniCPM5-2B-oQ4e (misma familia) | ~2,52B | 131.072 | MLX safetensors / oMLX, mlx-lm | Apache-2.0 | 1,38 GB |
| MiniCPM5-2B-oQ8e (misma familia) | ~2,52B | 131.072 | MLX safetensors / oMLX, mlx-lm | Apache-2.0 | 2,49 GB |
| OpenBMB/MiniCPM5-2B (base) | ~2,52B | 131.072 | Safetensors BF16 | Apache-2.0 | no disponible |

La comparativa con modelos de otros fabricantes (por ejemplo, alternativas de 2B a 4B con contexto largo) no esta disponible en la informacion proporcionada. Dentro de la propia familia oQ, la eleccion entre variantes es un compromiso entre huella de memoria y fidelidad: oQ2e es la opcion de maxima compresion por debajo de 900 MB, mientras que oQ4e y oQ8e sacrifican tamano por una representacion mas fiel de los pesos.

## Limitaciones y advertencias

- La cuantizacion a 2 bits de base, aunque con capas reforzadas a 5 y 6 bits, implica una perdida de calidad esperable frente al modelo original en BF16; no se han publicado metricas de esa degradacion.
- El modelo solo declara soporte de ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion inherente a un modelo de 2B, especialmente en tareas de razonamiento complejo o contextos muy largos donde la atencion se dispersa.
- El contexto de 131k tokens es nominal; la calidad efectiva en longitudes cercanas al limite puede degradarse y el coste de memoria de la cache KV crece con la longitud.
- Restriccion de plataforma: el checkpoint es exclusivo de MLX y Apple Silicon; no es portable a CUDA sin reconversion.
- La licencia Apache-2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo en produccion.
- El conjunto de calibracion de la cuantizacion esta orientado a codigo multilingue, por lo que el sesgo de preservacion de precision puede favorecer ese dominio frente a otros.
- El numero de descargas (44) y la ausencia de likes sugieren una adopcion muy limitada; conviene validar el checkpoint en el caso de uso concreto antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2e
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Variante oQ8e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ8e
- Variante oQ6e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ6e
- Variante oQ5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ5e
- Variante oQ4e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ4e
- Variante oQ3.5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3.5e
- Variante oQ3e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3e
- Variante oQ2.7e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2.7e
- Runtime oMLX: https://github.com/jundot/omlx
- Runtime mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms/mlx_lm
- Paper referenciado (arXiv 2506.07900): https://arxiv.org/abs/2506.07900
- Paper referenciado (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
