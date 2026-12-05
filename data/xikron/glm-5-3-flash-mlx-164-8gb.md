# xikron/GLM-5.3-Flash-MLX-164.8GB

## Resumen

GLM-5.3-Flash-MLX-164.8GB es una cuantización en formato MLX del modelo multimodal GLM-5.3-Flash, desarrollado originalmente por zai-org (Zhipu AI). El trabajo de cuantización y destilación lo firma el usuario xikron y produce un checkpoint de 164,8 GB (153,5 GiB) en 59 shards, con 313.890.438.974 parámetros totales según los safetensors del repositorio. El modelo base es un transformer de tipo Mixture-of-Experts con atención híbrida (linear attention KDA y sparse attention), torre de visión y capa MTP para decodificación especulativa.

El problema que resuelve esta versión es el coste de memoria del modelo original en FP8 (328,3 GB): mediante GPTQ seguido de destilación de escalas y sesgos con los códigos enteros congelados, se reduce el peso a la mitad manteniendo una divergencia muy baja respecto al profesor (KL de 0,0212 y perplejidad de 1,3975 frente a 1,3767 del FP8 de referencia). Es relevante para quienes quieran ejecutar un modelo de 314.000 millones de parámetros en hardware Apple Silicon con MLX sin renunciar a capacidades de razonamiento, código, matemáticas y tool calling.

La ficha se centra en esta build MLX concreta; los datos de arquitectura del modelo base que no aparecen en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (linear attention KDA + sparse attention), torre de visión y capa MTP; formato MLX affine |
| Parametros totales | 313.890.438.974 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 3/4/6/8 bits (grupos de 64 y 128); router, mHC, normas, conv1d, torre de visión en bf16; A_log, dt_bias, mHC base/scale y e_score_correction_bias en fp32 |
| Idiomas soportados | no disponible (el dataset de destilación incluye chino e inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX affine (59 shards, 164.787.937.872 bytes) |

## Arquitectura y entrenamiento

El modelo base combina capas de atención linear KDA (34 capas) con capas de sparse attention en las posiciones 3, 7, 11... 43 (11 capas), e incorpora un indexer de 8 bits en esas mismas capas. Los expertos enrutados se distribuyen en las capas 3-44, con un experto compartido y un MLP denso en las capas 0-2. La capa MTP (45) no está incluida en este checkpoint; el autor remite a xikron/GLM-5.3-Flash-MTP-TVD-MLX para las cabezas alineadas.

El proceso de construcción tiene tres fases: primero GPTQ desde los pesos bf16 de RedHatAI/GLM-5.3-Flash-BF16; después una destilación con los códigos enteros congelados en la que se entrenan en fp32 las escalas y sesgos de 635 módulos (todos salvo los 33 módulos del indexer de 8 bits) minimizando KL(profesor ‖ estudiante) sobre el vocabulario completo, con learning rate 1e-6, 120 pasos de 131.072 tokens extraídos de 34,4 millones de tokens de generaciones del profesor (chat, código y uso de herramientas, chino, matemáticas, prosa, QA documental, hojas de cálculo y QA multi-salto); finalmente exportación con escalas y sesgos en bf16. Los anchos por módulo van de 3 bits en gate_proj/up_proj de expertos enrutados de capas 3-14 a 8 bits en el indexer, pasando por 4 bits en down_proj y 6 bits en experto compartido, MLP denso, atención y embeddings.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático: GSM8K, GSM8K-Platinum y MATH-500 evaluados con resultados superiores al 91 % en MATH-500.
- Generación y uso de código, con evaluación en Terminal-Bench 2.1 y AutomationBench.
- Tool calling y function calling: evaluado con tool-eval-bench 3.1.0 (104 escenarios).
- Razonamiento agéntico multi-paso: AutomationBench 1.0.6 con tareas de automatización.
- Procesamiento de hojas de cálculo: SpreadsheetBench Verified.
- QA documental: Qasper con métrica F1.
- Entrada image-text-to-text: pipeline declarado en el repositorio, con torre de visión en bf16.
- Capacidades multilingües: el dataset de destilación incluye chino e inglés; no hay lista oficial de idiomas.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo mantiene un 97,57 % en GSM8K y un 92,20 % en MATH-500 tras la cuantización, por lo que sirve para tutores o verificadores de problemas paso a paso en local sobre Apple Silicon.
- Automatización de hojas de cálculo: con SpreadsheetBench Verified evaluado, se puede usar para generar fórmulas y transformar libros de Excel en flujos de back office, aceptando la pérdida observada en el límite de 600 s (0,61 frente a 0,83 del FP8).
- Agentes de automatización de escritorio y navegador: AutomationBench 1.0.6 muestra un 48,8 % de pass en un solo rollout y un 67,5 % resolviendo al menos uno de cinco, adecuado para pipelines con reintentos y verificación posterior.
- Asistente de código en terminal: Terminal-Bench 2.1 y tool-eval-bench (92,0 de media) lo hacen apto para agentes CLI que invocan herramientas y ejecutan comandos en entornos controlados.
- QA sobre documentación técnica: Qasper con F1 de 23,36 permite construir un sistema de preguntas sobre papers y manuales, aunque con margen de mejora frente al FP8 (24,84).
- Atención al cliente con contexto conversacional: el formato image-text-to-text y el entrenamiento en chat permiten gestionar conversaciones multi-turno, siempre que se valide el comportamiento en el idioma objetivo.
- Prototipado e investigación en local: al ser una build MLX de 164,8 GB, encaja en estaciones de trabajo Apple con memoria unificada amplia para experimentación sin depender de clústeres multi-GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor. Cada build MLX se dequantizó a bf16 y se sirvió con SGLang en 4 GPUs; el modelo FP8 se ejecutó con los mismos flags. Las ejecuciones muestreadas usan temperature 1.0 y top-p 0.95.

| Set | FP8 | mlx-community 4-bit (204,0 GB) | 170,2 GB destilado | 164,8 GB destilado (este modelo) | 164,8 GB sin destilar |
|---|---|---|---|---|---|
| GSM8K test, greedy (1.319) | 97,50 % | 97,65 % | 97,65 % | 97,57 % | 97,88 % |
| GSM8K-Platinum, greedy (1.209) | 99,50 % | 99,42 % | 99,59 % | 99,42 % | 99,50 % |
| MATH-500, greedy (500) | 91,80 % | 92,20 % | 92,20 % | 92,20 % | 92,20 % |
| MATH-500, sampled (500 x 3) | 92,07 % | 91,80 % | 92,40 % | 92,27 % | 92,93 % |
| Qasper test, answer F1 (1.432) | 24,84 | 22,77 | 23,05 | 23,36 | 22,77 |
| GPQA Diamond (198 x 5) | 85,66 % | 84,65 % | 84,55 % | 85,35 % | 85,56 % |
| tool-eval-bench 3.1.0, mean (104 x 5) | 92,0 | 91,8 | 91,2 | 92,0 | 90,4 |
| AutomationBench 1.0.6, single-rollout (240 x 5) | 50,8 % | 49,9 % | 49,9 % | 48,8 % | 49,5 % |
| AutomationBench 1.0.6, resuelto en al menos 1 de 5 | 66,7 % | 70,0 % | 68,3 % | 67,5 % | 67,1 % |
| SpreadsheetBench Verified, 1.800 s, single-attempt (40 x 5) | 0,83 | 0,85 | 0,84 | 0,83 | 0,87 |
| SpreadsheetBench Verified, 600 s, single-attempt (30 x 5) | 0,83 | 0,71 | 0,69 | 0,61 | 0,70 |

Divergencia respecto al profesor sobre 703 generaciones (1.061.864 tokens puntuados):

| Build | Tamano | KL total | Chat y tools | Chino | Matematicas | NLL | Perplejidad |
|---|---|---|---|---|---|---|---|
| FP8 de referencia | 328,3 GB | — | — | — | — | — | 1,3767 |
| 164,8 GB destilado (este modelo) | 164,8 GB | 0,0212 | 0,0244 | 0,0251 | 0,0113 | 0,3347 | 1,3975 |
| 164,8 GB sin destilar | 164,8 GB | 0,0224 | 0,0257 | 0,0265 | 0,0120 | 0,3354 | 1,3985 |
| 170,2 GB destilado | 170,2 GB | 0,0188 | 0,0215 | 0,0222 | 0,0104 | 0,3322 | 1,3940 |
| mlx-community 4-bit | 204,0 GB | 0,0254 | 0,0287 | 0,0290 | 0,0158 | 0,3382 | 1,4025 |

## Requisitos de hardware

- VRAM o memoria unificada: 164,8 GB de pesos en disco; para inferencia en MLX se necesita memoria unificada suficiente para pesos más caché KV, en la práctica por encima de 170 GB.
- GPU Apple Silicon: la build está pensada para MLX, por lo que requiere chips de la familia M con memoria unificada grande (M2 Ultra o M3 Ultra de 192 GB o más). No es una build para GPUs NVIDIA.
- GPU NVIDIA: no aplicable directamente a este checkpoint; para servirlo en CUDA habría que usar el modelo base o una cuantización GGUF/AWQ equivalente.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en configuraciones de una sola GPU de consumo.
- Despliegue: librería MLX; el autor evaluó las builds dequantizando a bf16 y sirviendo con SGLang en 4 GPUs, lo que indica que el checkpoint puede reconvertirse para servidores convencionales.
- Latencia y throughput: no disponibles para esta build en Apple Silicon; los benchmarks se obtuvieron en un entorno multi-GPU tras dequantizar, no en el formato MLX nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Formato | Perplejidad | KL vs profesor | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (164,8 GB destilado) | 313,9 B | 164,8 GB | MLX affine mixto 3/4/6/8 bits | 1,3975 | 0,0212 | MIT |
| 170,2 GB destilado (xikron) | no disponible | 170,2 GB | MLX affine | 1,3940 | 0,0188 | MIT |
| mlx-community/GLM-5.3-Flash-4bit | no disponible | 204,0 GB | MLX 4 bits | 1,4025 | 0,0254 | MIT |
| zai-org/GLM-5.3-Flash (FP8) | no disponible | 328,3 GB | FP8 | 1,3767 | referencia | MIT |

La comparativa se limita a las builds del mismo modelo base documentadas por el autor; no se dispone de datos de modelos competidores de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: la perplejidad sube de 1,3767 a 1,3975 y Qasper cae de 24,84 a 23,36 F1 respecto al FP8.
- En SpreadsheetBench con límite de 600 s el rendimiento cae a 0,61 frente a 0,83 del FP8, una pérdida sustancial en tareas con restricción de tiempo.
- AutomationBench single-rollout baja a 48,8 % (frente a 50,8 % del FP8), por lo que tareas agénticas de un solo intento son sensibles a la cuantización.
- La capa MTP (45) no está incluida, así que la decodificación especulativa requiere el checkpoint complementario del mismo autor.
- No hay lista oficial de idiomas soportados; el entrenamiento de destilación cubre chino e inglés, y el rendimiento en castellano no está evaluado.
- No se publican datos de sesgos, alineación ni tasas de alucinación para esta build.
- La licencia es MIT, lo que permite uso comercial, pero las condiciones del modelo base deben verificarse por separado.
- El tamaño de 164,8 GB limita el despliegue a hardware de gama muy alta; no es viable en GPUs de consumo.
- Los benchmarks se obtuvieron tras dequantizar a bf16 y servir con SGLang en 4 GPUs, no en el formato MLX nativo, por lo que el rendimiento real en Apple Silicon puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xikron/GLM-5.3-Flash-MLX-164.8GB
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Pesos bf16 usados para el GPTQ: https://huggingface.co/RedHatAI/GLM-5.3-Flash-BF16
- Build MLX de 4 bits de la comunidad: https://huggingface.co/mlx-community/GLM-5.3-Flash-4bit
- Cabezas MTP alineadas: https://huggingface.co/xikron/GLM-5.3-Flash-MTP-TVD-MLX
