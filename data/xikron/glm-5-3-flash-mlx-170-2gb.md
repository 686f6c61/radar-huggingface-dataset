# xikron/GLM-5.3-Flash-MLX-170.2GB

## Resumen

GLM-5.3-Flash-MLX-170.2GB es una cuantización en formato MLX del modelo multimodal GLM-5.3-Flash desarrollado por zai-org (Zhipu AI / Z.ai). Se trata de un transformer de tipo Mixture-of-Experts (MoE) con atención híbrida (linear attention KDA y sparse attention) que acepta entradas de imagen y texto y genera texto. El autor de esta versión, xikron, ha aplicado una cadena de cuantización GPTQ seguida de destilación de escalas y sesgos contra el modelo profesor, manteniendo los códigos enteros congelados, para reducir el tamaño de 328,3 GB (FP8) a 170,2 GB sin degradar apreciablemente la calidad.

El modelo resuelve el problema de desplegar un MoE de gran tamaño en hardware Apple Silicon mediante el framework MLX, manteniendo una divergencia KL muy baja respecto al profesor (0,0188 frente a 0,0254 del build de 4 bits de mlx-community). Es relevante porque demuestra que la destilación de parámetros de cuantización (no solo de pesos) permite obtener builds de menor tamaño con mejor fidelidad que cuantizaciones convencionales más grandes.

La ficha describe únicamente lo que consta en la información disponible: la model card del autor y los metadatos de Hugging Face. No se dispone de información sobre el entrenamiento original del modelo base, sus datos de preentrenamiento ni su composición lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (linear attention KDA + sparse attention), capa MTP separada, torre de visión |
| Parametros totales | 313.890.438.974 (313,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/6/8 bits (afín, group size 128 y 64) más bf16 y fp32 para módulos auxiliares |
| Idiomas soportados | no disponible (la model card menciona datos de destilación en chino e inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX afín), 64 shards, 170.223.757.488 bytes (158,5 GiB) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un MoE con 45 capas (0-44) que combina dos mecanismos de atención: linear attention KDA en 34 capas y sparse attention en 11 capas (3, 7, 11, ..., 43). Incluye expertos enrutados y un experto compartido, una torre de visión y una capa MTP (multi-token prediction) que no está incluida en este repositorio; el autor publica las cabeceras MTP alineadas en xikron/GLM-5.3-Flash-MTP-TVD-MLX. La atención dispersa usa un indexer con módulos wq_b, wk y weights_proj cuantizados a 8 bits.

El proceso de construcción de esta versión tiene tres fases: primero se aplica GPTQ sobre los pesos bf16 de RedHatAI/GLM-5.3-Flash-BF16; después se congela los códigos enteros y se entrenan en fp32 las escalas y sesgos de 635 módulos (todos salvo los 33 módulos del indexer a 8 bits) minimizando KL(profesor ‖ estudiante) sobre el vocabulario completo, con learning rate 1e-6, 160 pasos de 131.072 tokens y 34,4 millones de tokens de generaciones del profesor (chat, código y uso de herramientas, chino, matemáticas, prosa, QA documental, hojas de cálculo y QA multi-salto); finalmente se exporta con escalas y sesgos en bf16. Los módulos del router, mHC, normas, conv1d, indexer k_norm, index_kpool_compress_* y la torre de visión quedan en bf16; A_log, dt_bias, mHC base y scale y e_score_correction_bias en fp32.

## Capacidades

- Generación de texto y razonamiento multi-paso, con datos de evaluación que cubren matemáticas (GSM8K, MATH-500), ciencia (GPQA Diamond) y QA documental (Qasper).
- Entrada de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión incluida en bf16.
- Uso de herramientas y function calling: evaluado con tool-eval-bench 3.1.0 (104 escenarios) y AutomationBench 1.0.6 (240 tareas públicas).
- Automatización de tareas de agente con ejecución de terminal: evaluado con Terminal-Bench 2.1.
- Manipulación de hojas de cálculo: evaluado con SpreadsheetBench Verified.
- Capacidades multilingües: los datos de destilación incluyen chino e inglés, aunque no se detalla la cobertura completa.
- Modo de razonamiento con etiquetas think: la model card no lo menciona explícitamente para esta build, pero el modelo base GLM-5.3-Flash pertenece a la familia GLM, que lo soporta; no confirmado en la información disponible.

## Casos de uso

- Automatización de agentes con acceso a terminal: el modelo obtiene un 56,7% de pass@1 en Terminal-Bench 2.1 a velocidad de servicio igual a la del modelo FP8, lo que lo hace apto para pipelines de agentes que ejecutan comandos y corrigen errores en varias iteraciones.
- Asistencia en hojas de cálculo: con un 0,84 de pass en SpreadsheetBench Verified (límite de 1.800 s) y 0,69 con límite de 600 s, puede emplearse para generar fórmulas, transformar tablas y validar resultados en flujos ofimáticos.
- Razonamiento matemático en producción: GSM8K 97,65% y MATH-500 92,20% en modo greedy permiten usarlo para tutoría, verificación de cálculos y generación de problemas resueltos con alta fiabilidad.
- QA sobre documentación técnica: Qasper F1 de 23,05 sobre el profesor FP8 (24,84) lo sitúa como opción para responder preguntas sobre papers y manuales largos, aunque con una pérdida medible frente al modelo de referencia.
- Uso de herramientas en asistentes: tool-eval-bench 91,2 de media en 104 escenarios lo hace adecuado para asistentes que invocan APIs y encadenan llamadas a funciones.
- Despliegue local en Apple Silicon: al estar en formato MLX y ocupar 158,5 GiB, permite ejecutar un MoE de 313,9 mil millones de parámetros en estaciones de trabajo Mac con memoria unificada suficiente, sin depender de GPUs de datacenter.
- Análisis multimodal de documentos: la torre de visión incluida permite procesar capturas, diagramas y documentos escaneados junto con instrucciones textuales.

## Benchmarks y rendimiento

Resultados publicados en la model card. Cada build MLX se descuantizó a bf16 y se sirvió con SGLang en 4 GPUs; el modelo FP8 se ejecutó con los mismos flags. Las ejecuciones muestreadas usan temperature 1.0 y top-p 0.95. La columna de comparación es el build de mlx-community de 4 bits (204,0 GB).

| Conjunto | FP8 (referencia) | mlx-community 4-bit (204,0 GB) | 170,2 GB destilado (este modelo) |
|---|---|---|---|
| GSM8K test, greedy (1.319) | 97,50% | 97,65% | 97,65% |
| GSM8K-Platinum, greedy (1.209) | 99,50% | 99,42% | 99,59% |
| MATH-500, greedy (500) | 91,80% | 92,20% | 92,20% |
| MATH-500, muestreado (500 x 3) | 92,07% | 91,80% | 92,40% |
| Qasper test, F1 de respuesta (1.432) | 24,84 | 22,77 | 23,05 |
| GPQA Diamond (198 x 5) | 85,66% | 84,65% | 84,55% |
| tool-eval-bench 3.1.0, puntuación media (104 x 5) | 92,0 | 91,8 | 91,2 |
| AutomationBench 1.0.6, pass en un rollout (240 x 5) | 50,8% | 49,9% | 49,9% |
| AutomationBench 1.0.6, resuelto en al menos 1 de 5 | 66,7% | 70,0% | 68,3% |
| SpreadsheetBench Verified, 1.800 s (40 x 5) | 0,83 | 0,85 | 0,84 |
| SpreadsheetBench Verified, 600 s (30 x 5) | 0,83 | 0,71 | 0,69 |
| Terminal-Bench 2.1, pass@1 | 54,3% a 58,3% | 56,7% | no disponible (truncado en la model card) |

Divergencia respecto al profesor medida sobre 703 generaciones (1.061.864 tokens puntuados):

| Build | Tamaño | KL total | Chat y herramientas | Chino | Matemáticas | NLL | Perplejidad |
|---|---|---|---|---|---|---|---|
| FP8 de referencia | 328,3 GB | — | — | — | — | — | 1,3767 |
| mlx-community 4-bit | 204,0 GB | 0,0254 | 0,0287 | 0,0290 | 0,0158 | 0,3382 | 1,4025 |
| 170,2 GB destilado (este) | 170,2 GB | 0,0188 | 0,0215 | 0,0222 | 0,0104 | 0,3322 | 1,3940 |

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 158,5 GiB en disco; para inferencia en MLX se necesita memoria unificada suficiente para cargar los pesos (del orden de 160-170 GB, más overhead de activaciones y caché KV).
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (chips M-series con memoria unificada de 192 GB o superior, como M2 Ultra o M3 Ultra). Para GPUs NVIDIA no es el formato nativo; la model card solo reporta pruebas de benchmarks tras descuantizar a bf16 y servir con SGLang en 4 GPUs.
- Cabe en GPU de consumo: no en GPUs de consumo convencionales (24 GB o 48 GB). Solo es viable en configuraciones de memoria unificada muy alta o en nodos multi-GPU tras descuantizar.
- Opciones de despliegue: MLX (librería nativa del repositorio), SGLang tras descuantización a bf16, y potencialmente vLLM o TGI tras conversión, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponible. La model card menciona que Terminal-Bench 2.1 se ejecutó "a igual velocidad de servicio" que el modelo FP8, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Tamaño | KL vs profesor |
|---|---|---|---|---|---|---|
| Este modelo (xikron, 170,2 GB) | 313,9 mil millones | no disponible | MIT | MLX safetensors | 170,2 GB | 0,0188 |
| mlx-community/GLM-5.3-Flash-4bit | no disponible | no disponible | no disponible | MLX | 204,0 GB | 0,0254 |
| zai-org/GLM-5.3-Flash (FP8) | no disponible | no disponible | no disponible | FP8 | 328,3 GB | referencia |
| RedHatAI/GLM-5.3-Flash-BF16 | no disponible | no disponible | no disponible | bf16 | no disponible | referencia (profesor de GPTQ) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La capa MTP (capa 45) no está incluida en este repositorio; para decodificación especulativa con MTP hay que usar el repositorio complementario xikron/GLM-5.3-Flash-MTP-TVD-MLX.
- El proceso de destilación introduce una divergencia medible frente al profesor: KL de 0,0188 y perplejidad de 1,3940 frente a 1,3767 del FP8. En Qasper la pérdida es de 1,79 puntos de F1 y en GPQA Diamond de 1,11 puntos porcentuales.
- En SpreadsheetBench con límite de 600 s el rendimiento cae a 0,69 frente a 0,83 del FP8, lo que indica degradación en tareas con restricciones de tiempo estrictas.
- El formato MLX limita el despliegue a entornos Apple Silicon o a conversiones manuales; no es un formato listo para servir en GPUs NVIDIA sin descuantización.
- El repositorio tiene 20 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es muy limitada.
- No se documentan sesgos conocidos, cobertura idiomática exacta ni riesgos específicos de alucinación en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base zai-org/GLM-5.3-Flash, ya que la model card no detalla restricciones adicionales heredadas.
- El tamaño de 158,5 GiB exige hardware con memoria unificada muy alta; no es desplegable en estaciones de trabajo convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xikron/GLM-5.3-Flash-MLX-170.2GB
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Pesos bf16 usados para GPTQ: https://huggingface.co/RedHatAI/GLM-5.3-Flash-BF16
- Build de 4 bits de mlx-community: https://huggingface.co/mlx-community/GLM-5.3-Flash-4bit
- Cabeceras MTP alineadas: https://huggingface.co/xikron/GLM-5.3-Flash-MTP-TVD-MLX
