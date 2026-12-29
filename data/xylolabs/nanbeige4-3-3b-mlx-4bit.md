# Xylolabs/Nanbeige4.3-3B-MLX-4bit

## Resumen
Nanbeige4.3-3B-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo Nanbeige4.3-3B, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple. El modelo base, desarrollado por Nanbeige, es un modelo compacto orientado a tareas de agente (agentic) con una arquitectura Looped Transformer de 3B de parametros no de embedding, construido sobre Nanbeige4.2-3B y destilado a partir de un modelo profesor de 33B.

Su relevancia radica en el equilibrio entre tamano y capacidades: segun la model card del autor, supera a todas las lineas base de 4B o menos en 41 benchmarks de programacion, uso de herramientas, trabajo de oficina profesional, investigacion profunda y razonamiento, y puede ejecutarse localmente en equipos Apple Silicon gracias a la cuantizacion de 4 bits (repo de 2,49 GB en este formato).

Esta variante concreta esta cuantizada con OBS (criterio de calibracion de Xylolabs) y mantiene la licencia Apache 2.0 del modelo original. No incluye datos propios de arquitectura ni de entrenamiento: toda la informacion tecnica de fondo procede del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base); cuantizacion MLX con OBS |
| Parametros totales | 3B parametros no de embedding (modelo base); recuento sin verificar en el repo |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existen variantes 6-bit y 8-bit publicadas por Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-3B es un Looped Transformer de 3B de parametros no de embedding, construido sobre Nanbeige4.2-3B. Segun la model card, el entrenamiento introduce On-Policy Distillation (OPD) desde el modelo profesor Nanbeige4.3-33B, situada entre las fases de SFT y RL: combina alineamiento a nivel de token con ponderacion de recompensas a nivel de respuesta y centra la curacion de datos en turnos criticos, dificiles y propensos a errores donde el profesor destaca y el alumno aun falla. El objetivo es cerrar la brecha de capacidades entre escalas antes del refinamiento por RL.

En cuanto a esta variante concreta, Xylolabs ha convertido los pesos del modelo base (revision 3c941ac5, con pesos, tokenizador y config equivalentes byte a byte a la revision e46ac262 usada en la calibracion) a MLX y los ha cuantizado con OBS. La fidelidad de la cuantizacion se mide contra BF16 en WikiText-2, chat y texto reservado, usando MLX CUDA sobre NVIDIA H200 (mlx 0.32.5).

## Capacidades
- Generacion de texto y razonamiento de proposito general.
- Programacion de codigo.
- Uso de herramientas (tool use) segun la model card del modelo base.
- Tareas de agente: la card destaca "coding, tool use, professional office work, deep research, and reasoning".
- Modo Non-Thinking rapido para flujos locales de baja latencia (segun la card).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio y otras modalidades: no disponible.

## Casos de uso
- Asistente de programacion local en macOS: el modelo puede ejecutarse con `mlx-lm` en Apple Silicon y generar codigo o completar tareas de edicion dentro de flujos de desarrollo locales, sin depender de la nube, gracias a su tamano reducido (2,49 GB en 4 bits).
- Agentes automatizados de uso de herramientas: la card del modelo base lo presenta como un modelo agentic con soporte de tool use; encaja en orquestadores que encadenan llamadas a APIs y razonamiento multi-paso en servidores con memoria limitada.
- Automatizacion de trabajo de oficina: generacion de borradores, resumenes y estructuracion de documentos en pipelines internos donde el coste por token y la latencia importan.
- Investigacion profunda ligera: sintesis de fuentes y preguntas y respuestas con razonamiento encadenado en entornos de escritorio, aprovechando el modo Non-Thinking para respuestas rapidas.
- Prototipado rapido en portatiles con Apple Silicon: un modelo de 4 bits de 2,5 GB permite iterar sobre prompts y flujos de agente en un MacBook sin GPU dedicada.
- Despliegue en edge o entornos air-gapped: al ser pesos abiertos con licencia Apache 2.0 y solo 3B de parametros, cabe en maquinas con poca memoria y sin conexion externa, por ejemplo para asistentes internos sobre documentos confidenciales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La card de esta variante solo proporciona metricas de degradacion por cuantizacion frente a BF16 (H200 con MLX CUDA):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07% | 0,002017 | 97,74% | 0,006929 | 97,12% | 0,005864 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32% | 0,012319 | 96,18% | 0,030699 | 93,68% | 0,023394 |
| MLX 4-bit (esta variante) | 2,49 GB | 0,178019 | 84,17% | 0,106447 | 87,32% | 0,204412 | 82,04% | 0,162959 |

La fidelidad del 4-bit es notablemente inferior a la del 6-bit y 8-bit en KL (0,163 frente a 0,023 y 0,006), con un acuerdo top-1 del 82-87%. La model card del modelo base afirma superar a todas las lineas base de 4B o menos en 41 benchmarks, pero no se detallan los resultados numericos en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria: el repo ocupa 2,5 GB; en inferencia en Apple Silicon se recomienda al menos 8 GB de memoria unificada (2,49 GB de pesos mas contexto y overhead), aunque la cifra exacta no esta publicada.
- GPU recomendadas: no hay recomendaciones de GPU en la card de esta variante; esta pensada para Apple Silicon con MLX. El autor midio la precision con MLX CUDA en NVIDIA H200.
- Compatibilidad con GPU de consumo: al ser un formato MLX, el despliegue natural es en Macs con chip M; para NVIDIA existen variantes GGUF y NVFP4 publicadas por el mismo autor.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con la guia de Model Zoo de Xylolabs; variantes GGUF para llama.cpp y NVFP4 para hardware NVIDIA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-MLX-4bit | 3B no embedding | no disponible | Fidelidad 4-bit: Mean KL 0,163 vs BF16 | Apache 2.0 | safetensors MLX |
| Xylolabs/Nanbeige4.3-3B-MLX-6bit | 3B no embedding | no disponible | Mean KL 0,023 vs BF16 | Apache 2.0 | safetensors MLX |
| Xylolabs/Nanbeige4.3-3B-MLX-8bit | 3B no embedding | no disponible | Mean KL 0,006 vs BF16 | Apache 2.0 | safetensors MLX |
| Nanbeige/Nanbeige4.3-3B (base) | 3B no embedding | no disponible | BF16 (referencia) | Apache 2.0 | safetensors |

No se dispone de datos de benchmarks ni de especificaciones de modelos de terceros comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio autor.

## Limitaciones y advertencias
- La cuantizacion 4-bit degrada la calidad de forma apreciable frente a BF16: acuerdo top-1 del 84,17% en WikiText-2 y 82,04% en texto reservado, con KL de hasta 0,204. Para tareas sensibles conviene valorar las variantes 6-bit u 8-bit.
- Esta pensada para el ecosistema MLX (Apple); en NVIDIA o Linux habra que usar las variantes GGUF o NVFP4 del mismo autor.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto del modelo base en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo destilado de 3B orientado a agentes, es recomendable validar sus salidas en tareas de tool use.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero se debe consultar el archivo LICENSE y NOTICE del repo por si existen condiciones adicionales.
- El recuento de parametros del repo no esta verificado, segun la propia ficha de Hugging Face.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organizacion Nanbeige en GitHub: https://github.com/Nanbeige/
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
