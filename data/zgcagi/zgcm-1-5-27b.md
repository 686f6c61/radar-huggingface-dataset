# zgcagi/ZGCM-1.5-27B

## Resumen

ZGCM-1.5-27B es un modelo de lenguaje multimodal y agéntico de 27.356 millones de parámetros, desarrollado por el ZGCM Team del Zhongguancun Academy y el Zhongguancun Institute of Artificial Intelligence. Se trata de un post-entrenamiento sobre Qwen3.8-27B que combina comprensión de imagen y texto, razonamiento paso a paso nativo, uso de herramientas en varios pasos y una ventana de contexto de 262.144 tokens (256K). Su pipeline es image-text-to-text y se distribuye con licencia Apache 2.0.

El modelo se presenta como un estudio abierto sobre los beneficios y límites del "benchmaxxing" en post-entrenamiento: es decir, hasta qué punto optimizar contra benchmarks públicos produce agentes realmente útiles en la práctica. Para ello emplea una metodología denominada Environment-Task RSI (recursive self-improvement), que diagnostica carencias a partir de fallos en benchmarks, sintetiza nuevas tareas ejecutables libres de contaminación y recoge trayectorias verificadas para SFT.

Es relevante ahora porque, según la model card, supera a su modelo base en las 16 configuraciones objetivo y logra transferencia a evaluaciones fuera de distribución como ALE, OfficeQA-Pro V2, HLE y SWE-bench Pro, además de publicar pesos, datos, código de entrenamiento y recetas de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B), tag qwen3_5 |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | MXFP4 (W4A8) publicada; FP8 en entrenamiento |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; MXFP4 (W4A8) en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y se post-entrena como modelo multimodal image-text-to-text con capacidades de razonamiento y uso de herramientas. La model card no detalla la composición interna de capas ni la proporción de parámetros de visión, por lo que esos datos quedan como no disponibles. El entrenamiento se realiza con un framework SFT sobre Megatron-LM en FP8 con contexto de 262K y sin parches, que según el autor logra un entrenamiento 3,23 veces más rápido (de 40 h 58 min a 12 h 41 min en 3 épocas sobre 64 GPUs), gracias a empaquetado THD balanceado L² a 262K, caché de replay asíncrono en host con FlashAttention-3 y FP8 por bloques.

La innovación metodológica central es Environment-Task RSI: los fallos en benchmarks públicos guían la descomposición de capacidades y la construcción de nuevas tareas ejecutables con validación de calidad y descontaminación. Sobre esas trayectorias se aplican tres formas de destilación: destilación directa del profesor, destilación del profesor asistida por habilidades y autodestilización asistida por habilidades, de modo que la guía procedimental queda internalizada en los pesos y no requiere skills en el prompt de inferencia. Además se publica una receta de post-entrenamiento con cuantización consciente MXFP4 (screening de sensibilidad) que, servida con vLLM en W4A8, acelera la inferencia 3,16 veces y reduce la memoria de pesos en una sola GPU.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo de hasta 262.144 tokens.
- Razonamiento paso a paso nativo mediante etiquetas think.
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Generación y razonamiento sobre código, incluyendo tareas de repositorio (NL2Repo, SWE Atlas QnA).
- Uso de herramientas en varios pasos (multi-step tool calling) y flujos agénticos.
- Operación de terminal y entornos de línea de comandos (Terminal-Bench 2.1).
- Investigación financiera y flujos de oficina/workspace (FrontierFinance, Workspace-Bench).
- Análisis de datos biológicos (BioMysteryBench).
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Modo de razonamiento con herramientas y sin ellas (resultados HLE w/ Tools).

## Casos de uso

- Automatización de ingeniería de software: el modelo puede recibir un repositorio y una descripción en lenguaje natural y generar los cambios necesarios (NL2Repo, SWE-bench Pro), integrándose en pipelines de CI/CD para proponer parches y validarlos con tests.
- Agente de terminal: ejecución de secuencias de comandos en entornos shell para tareas de administración, diagnóstico y automatización, aprovechando su rendimiento en Terminal-Bench 2.1 (83,15%).
- Asistente de investigación financiera: análisis de documentos y datos financieros con contexto largo para producir informes y responder preguntas de dominio (FrontierFinance, 59,02%).
- Flujos de oficina y workspace: automatización de tareas ofimáticas multi-paso con uso de herramientas (Workspace-Bench / Lite), por ejemplo generación y edición de documentos a partir de instrucciones.
- Análisis de datos biológicos: interpretación de resultados experimentales y resolución de preguntas de investigación (BioMysteryBench, 62,20%).
- Atención al cliente multimodal: gestión de conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto) gracias a su pipeline image-text-to-text y a la ventana de 256K tokens.
- Agente de razonamiento con herramientas: resolución de preguntas complejas que requieren búsqueda, cálculo y verificación en varios pasos (HLE w/ Tools, +4,70 puntos sobre la base).

## Benchmarks y rendimiento

Datos publicados en la model card (comparación con Qwen3.8-27B como base):

| Benchmark | Resultado ZGCM-1.5-27B | Nota |
|---|---|---|
| GDPval-AA v2 | 1602 Elo | Mejor entre modelos open-weight <400B |
| NL2Repo | 50,01% | Mejor entre open-weight <400B |
| SWE Atlas QnA | 58,06% | Mejor entre open-weight <400B |
| FrontierFinance | 59,02% | Mejor entre open-weight <400B |
| SkillsBench | 51,82% | Mejor entre open-weight <400B |
| BioMysteryBench | 62,20% | Mejor entre open-weight <400B |
| Terminal-Bench 2.1 | 83,15% | Segundo puesto |
| AutomationBench | 50,08% | Segundo puesto |
| OfficeQA-Pro V2 | +10,00 pts vs base | OOD |
| SWE-bench Pro | +5,50 pts vs base | OOD |
| HLE w/ Tools | +4,70 pts vs base | OOD |
| ALE (pass rate) | 21,50% (desde 17,14%) | OOD |

No se han publicado en la información disponible los resultados absolutos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan 54,7 GB en el repositorio; en MXFP4 (W4A8) el autor indica aproximadamente 19 GB.
- GPU recomendadas: para FP16/BF16 se necesita al menos una GPU de 80 GB (A100, H100) o varias; para MXFP4 (W4A8) cabe en una sola GPU de 24 GB o superior según el autor ("single-GPU deployment guide").
- Cabe en GPU de consumo: sí, en formato MXFP4 (19 GB) en tarjetas con 24 GB o más (RTX 4090, RTX 3090); en precisión completa no cabe en GPU de consumo.
- Opciones de despliegue: vLLM con W4A8 (soporte citado por el autor), transformers; el autor menciona una guía de despliegue en un solo GPU en el repositorio ZGCM-Infer.
- Latencia y throughput: el autor reporta inferencia MXFP4 3,16 veces más rápida que la referencia, sin cifras absolutas de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZGCM-1.5-27B | 27,36B | 262.144 | Apache 2.0 | Pesos, datos y código abiertos |
| Qwen3.8-27B (base) | 27B (aprox.) | no disponible | no disponible | no disponible |
| Alternativas de 27B open-weight | no disponible | no disponible | no disponible | no disponible |

La model card compara principalmente contra su modelo base Qwen3.8-27B y menciona el subconjunto de modelos open-weight por debajo de 400B de parámetros, pero no ofrece una tabla comparativa detallada con modelos concretos en la información disponible.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación: no se documentan tasas específicas; como modelo generativo, puede producir contenido incorrecto, especialmente en dominios especializados.
- Sesgos: no se detallan sesgos conocidos en la model card; al derivar de Qwen3.8-27B, puede heredar los de este.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos publicados.
- Contexto: aunque soporta 256K tokens, el rendimiento efectivo en contextos extremos no está cuantificado en la información disponible.
- Dependencia de herramientas: parte de su rendimiento se mide con herramientas (HLE w/ Tools), por lo que en modo sin herramientas los resultados pueden diferir.
- Despliegue: el formato MXFP4 requiere vLLM con soporte W4A8; en otros runtimes la ventaja de memoria y velocidad puede no aplicarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zgcagi/ZGCM-1.5-27B
- Pesos MXFP4 (W4A8): https://huggingface.co/zgcagi/ZGCM-1.5-27B-MXFP4
- Dataset: https://huggingface.co/datasets/zgcagi/ZGCM-1.5-Data
- Informe técnico (arXiv): https://arxiv.org/abs/2612.09708
- Página del proyecto: https://zgcagi.github.io/ZGCM-1.5/
- Vídeo de introducción: https://zgcagi.github.io/ZGCM-1.5/#video
- Póster: https://zgcagi.github.io/ZGCM-1.5/poster/
- Código de entrenamiento: https://github.com/zgcagi/ZGCM-1.5
- Guía de despliegue en una GPU: https://github.com/zgcagi/ZGCM-Infer
- Discusiones: https://huggingface.co/zgcagi/ZGCM-1.5-27B/discussions
