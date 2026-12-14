# Xylolabs/Raon-1-mini-MLX-8bit

## Resumen

Raon-1-mini-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs para su ejecución en hardware Apple Silicon mediante la librería `mlx-lm`. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por KRAFTON, orientado a generación de texto y conversación, con soporte para coreano e inglés y una ventana de contexto de 256K tokens según la tabla de asignación de hardware de la model card.

La relevancia de esta ficha concreta reside en que permite ejecutar un modelo de gran tamaño en memoria unificada de equipos Mac Studio de gama alta, manteniendo una fidelidad numérica muy alta respecto a los pesos MXFP8 originales descomprimidos a BF16: la divergencia KL en WikiText-2 es de 0,009532 con un acuerdo top-1 del 95,42%, y en el conjunto de chat la KL baja a 0,004958 con top-1 del 96,55%.

El modelo incluye un modo de razonamiento activado por defecto (etiquetas think) que puede desactivarse mediante configuración de la plantilla de chat, y el autor menciona un drafter DFlash2 para decodificación especulativa que no se incluye en este repositorio. La licencia es Apache 2.0 tanto para el modelo base como para la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; pesos en formato MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (este repo); existe una variante de 4 bits del mismo autor |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer con arquitectura de mezcla de expertos, según las etiquetas del repositorio (`moe`). La model card de esta cuantización no detalla el número de parámetros totales ni activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO; esos datos corresponden a la model card del modelo base y no se incluyen aquí.

La aportación técnica de esta publicación es el proceso de cuantización a 8 bits en MLX llevado a cabo por Xylolabs, con evaluación de fidelidad frente a los pesos MXFP8 oficiales descomprimidos a BF16. El repositorio incluye el fichero `raon_mlx_model.py` de KRAFTON y un fichero `NOTICE` con las atribuciones correspondientes. El autor menciona además un drafter DFlash2 para decodificación especulativa soportado por el runner MLX de KRAFTON, aunque no se distribuye con estos pesos y no se ha probado con estas cuantizaciones.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Modo de razonamiento activado por defecto mediante etiquetas think, desactivable con `--chat-template-config '{"enable_thinking": false}'`.
- Ejecución local en Apple Silicon mediante `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`).
- Soporte de contexto largo de hasta 256K tokens según la tabla de asignación de hardware.
- Compatibilidad con decodificación especulativa mediante el drafter DFlash2 del runner de KRAFTON (no incluido ni validado en esta cuantización).
- Soporte de tool calling, function calling, agentes o capacidades multimodales: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac Studio: el modelo puede mantener conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite cargar documentos extensos o historiales largos sin truncamiento en equipos con 48 GB o más de memoria unificada.
- Procesamiento de documentación técnica en coreano e inglés: útil para equipos bilingües que necesitan resumir, traducir o extraer información de manuales y especificaciones en ambos idiomas sin enviar datos a la nube.
- Generación de texto con razonamiento explícito: al mantener el modo think activado por defecto, es adecuado para tareas que se benefician de una cadena de razonamiento visible antes de la respuesta final, como análisis de problemas o explicaciones paso a paso.
- Respuestas directas de baja latencia: desactivando el modo think se obtienen contestaciones inmediatas, apropiado para interfaces de chat interactivas donde la latencia percibida es crítica.
- Desarrollo y pruebas de pipelines MLX: sirve como referencia para validar flujos de inferencia con `mlx-lm` antes de desplegar en producción sobre hardware Apple, dado que el autor documenta métricas de fidelidad de la cuantización.
- Investigación sobre cuantización: los datos de KL y acuerdo top-1 publicados permiten comparar el impacto de 8 bits frente a 4 bits en un mismo modelo, útil para estudios de compromiso entre tamaño y precisión.
- Prototipado de agentes conversacionales en local: aunque no se documenta tool calling, el contexto largo y el modo de razonamiento permiten experimentar con flujos de varios pasos en un entorno controlado.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización publicadas por el autor, calculadas como divergencia KL frente a los pesos MXFP8 descomprimidos a BF16:

| Cuantización | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 30,60 GB | 0,009532 | 95,42% | 0,004958 | 96,55% | 0,003637 | 96,47% |
| Xylolabs MLX 4-bit | 19,90 GB | 0,044341 | 91,51% | 0,014744 | 94,24% | 0,013776 | 93,90% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 30,6 GB para los pesos de 8 bits; se recomienda al menos 48 GB de memoria unificada para dejar margen al contexto y al runtime.
- Hardware validado por el autor: Mac Studio M5 Max con GPU de 40 núcleos y 48, 64 o 128 GB; Mac Studio M5 Ultra con 96, 256 o 512 GB. Para 36 GB de memoria unificada el autor recomienda la variante de 4 bits (19,9 GB).
- No cabe en GPUs de consumo con memoria dedicada de 24 GB o menos en esta cuantización de 8 bits.
- Opciones de despliegue: `mlx-lm` (versiones indicadas: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.1`), con `--trust-remote-code` obligatorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-MLX-8bit | no disponible (MoE) | 256K | 8 bits MLX | Apache 2.0 | Apple Silicon (mlx-lm) |
| Xylolabs/Raon-1-mini-MLX-4bit | no disponible (MoE) | 256K | 4 bits MLX | Apache 2.0 | Apple Silicon (mlx-lm) |
| KRAFTON/Raon-1-mini | no disponible (MoE) | 256K | MXFP8 | Apache 2.0 | MLX (runner de KRAFTON) |

No se dispone de datos de benchmarks de capacidad que permitan comparar el rendimiento frente a modelos de otras familias con parámetros similares.

## Limitaciones y advertencias

- La cuantización de 8 bits introduce una divergencia medible frente a los pesos originales (KL de 0,009532 en WikiText-2), aceptable para la mayoría de usos pero no idéntica al modelo completo.
- El repositorio ocupa 30,6 GB, lo que exige hardware con memoria unificada abundante; en equipos de 36 GB el autor recomienda la variante de 4 bits.
- Solo se declaran idiomas coreano e inglés; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- El drafter DFlash2 para decodificación especulativa no se incluye y no se ha probado con estas cuantizaciones, por lo que no debe asumirse que funcione.
- Se requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene auditar `raon_mlx_model.py` antes de usarlo en entornos sensibles.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de `LICENSE` y `NOTICE` correspondientes a KRAFTON y Xylolabs.
- El modelo base no está identificado con un número de parámetros verificable en esta ficha; no deben inferirse tamaños ni requisitos de memoria a partir del recuento de parámetros del repositorio, que el propio autor marca como no verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Variante de 4 bits: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Runner MLX de KRAFTON: https://huggingface.co/KRAFTON/Raon-1-mini-mlx
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Benchmarks completos: fichero `BENCHMARKS.md` dentro del repositorio de Hugging Face
