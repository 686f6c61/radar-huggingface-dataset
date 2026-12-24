# willyb23/Mistral-5-Flash-422B

## Resumen

Mistral-5-Flash-422B es una receta de despliegue para vLLM del modelo Mistral 5 Flash 422B-A24B Preview de Mistral AI, publicado bajo el nombre de repositorio NemoChonk Flash. No contiene pesos propios: el repositorio de willyb23 incluye únicamente un Dockerfile, parches sobre vLLM, scripts de arranque y pruebas para ejecutar el checkpoint oficial de Mistral en un clúster de cuatro DGX Spark (GB10, `sm_121`) conectados por red RoCE.

El objetivo es acelerar la inferencia de un modelo de 422.000 millones de parámetros totales con 24.000 millones activos (MoE) y ventana de 1.048.576 tokens, que en su configuración original rinde 24-26 tokens por segundo por petición en ese hardware. La receta eleva el rendimiento a 39-44 tokens por segundo en una sola petición y hasta 179 tokens por segundo agregados con 16 peticiones concurrentes, manteniendo una precisión prácticamente idéntica (GSM8K 97,42 % frente a 97,65 %; MMLU-Pro 87,67 % frente a 87,17 %).

Es relevante porque documenta una ruta reproducible para servir un modelo de frontera de más de 250 GB de pesos en hardware de escritorio de cuatro nodos, con cuantización MXFP8/MXFP4, all-reduce por RDMA directo y decodificación especulativa, además de parches que habilitan niveles de razonamiento configurables para agentes de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Expertos (MoE) con capas de atención lineal; inferido de las notas de la receta |
| Parámetros totales | 422B (según el nombre del modelo base) |
| Parámetros activos | 24B (según el nombre del modelo base) |
| Longitud de contexto | 1.048.576 tokens (configurada en la receta) |
| Tipos de cuantización | MXFP8 (capas BF16 convertidas al cargar y atención lineal), NVFP4 para la capa de salida usada en borrador especulativo; precisión original BF16/MXFP8 según Mistral |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para la receta (parches y scripts); pesos bajo Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | no disponible (pesos oficiales de Mistral, ~258 GB, descargados del repositorio base) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 422B parámetros totales con 24B activos, publicado por Mistral bajo el nombre NemoChonk Flash con arquitectura híbrida que combina atención lineal y mecanismos de atención estándar. Mistral distribuye algunas capas en MXFP8 (las correspondientes a la variante Nano) y otras en BF16; la receta aprovecha el patrón de escalas de 8 bits deducido del checkpoint de Nano para convertir las capas BF16 de Flash a MXFP8 al cargar, reproduciendo 40,8 millones de escalas. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La receta introduce tres optimizaciones principales: conversión MXFP8 de capas BF16 y de la atención lineal, all-reduce entre los cuatro nodos mediante escrituras RDMA directas (22 µs frente a 65 µs de una llamada NCCL) y una copia NVFP4 de la capa de salida utilizada solo como borrador en decodificación especulativa. Los parches sobre vLLM permiten además enviar niveles de razonamiento `medium`, `xhigh`, `minimal` y `none` desde agentes de código.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento configurable (`minimal`, `medium`, `xhigh`, `none`).
- Generación de código, con pruebas específicas sobre peticiones de programación.
- Entrada multimodal de imagen y texto (`pipeline_tag: image-text-to-text`).
- Llamadas a herramientas y salida conforme a esquemas JSON verificadas en la receta.
- Streaming de respuestas.
- Ventana de contexto de 1.048.576 tokens; pruebas reales con prompts de hasta 163.000 tokens y 24 de 24 recuperaciones correctas.
- Decodificación especulativa con borrador NVFP4 de la capa de salida.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de código en producción: el modelo atiende peticiones de programación con tool calling y JSON schema, y la receta ofrece 43-44 tok/s por petición y 179 tok/s con 16 peticiones concurrentes, adecuado para flujos de CI/CD o asistentes de repositorio.
- Análisis de repositorios completos: con 1.048.576 tokens de ventana puede ingerir múltiples ficheros y documentación en una sola petición, útil para revisión de código o preguntas sobre bases de código grandes.
- Razonamiento matemático y lógico de alta precisión: el 97,4 % en GSM8K permite usarlo en tutoría, verificación de problemas o generación de explicaciones paso a paso con ajuste de nivel de razonamiento.
- Procesamiento multimodal de documentos: la entrada de imagen y texto sirve para extraer información de capturas, diagramas o documentación escaneada junto con texto de contexto largo.
- Asistente de investigación con contexto extenso: prompts de más de 100.000 tokens con recuperación fiable permiten resumir literatura o informes largos sin trocear.
- Servicio interno de inferencia en clúster propio: la receta está pensada para cuatro DGX Spark en red RoCE, con guarda de memoria y control térmico, ofreciendo despliegue reproducible mediante Docker y vLLM.
- Evaluación y benchmarking de modelos MoE grandes: los scripts de pruebas incluidos permiten medir velocidad, precisión y exactitud del all-reduce RDMA para estudiar configuraciones de cuantización.

## Benchmarks y rendimiento

| Métrica | Antes (receta desactivada) | Con la receta |
|---|---|---|
| Una petición de código | 26 tok/s | 43-44 tok/s |
| Una petición de prosa | 24 tok/s | 39-42 tok/s |
| 4 peticiones de código (total) | 72 tok/s | 87-88 tok/s |
| 4 peticiones de prosa (total) | 64 tok/s | 93-98 tok/s |
| 16 peticiones de código (total) | no disponible | 179 tok/s |
| GSM8K (1.319) | 97,65 % (precisión de Mistral) | 97,42 % |
| MMLU-Pro (600) | 87,17 % (precisión de Mistral) | 87,67 % |

Desglose de la mejora en una petición de código: 26 tok/s de partida; 32 tok/s con capas BF16 convertidas a MXFP8 y borrador NVFP4; 44 tok/s añadiendo all-reduce por RDMA directo y atención lineal en MXFP8.

## Requisitos de hardware

- VRAM/DRAM: el checkpoint pesa unos 258 GB; la receta exige cuatro DGX Spark (GB10) con memoria unificada CPU-GPU, quedando 26-30 GB libres por nodo tras el arranque.
- GPU recomendadas: cuatro DGX Spark (`sm_121`) con un puerto ConnectX-7 cada uno en red RoCE; para una o dos RTX PRO 6000 se remite a la receta del modelo Nano de 95B.
- No cabe en una GPU de consumo individual por tamaño de pesos y requisitos de red.
- Despliegue: vLLM nightly fijado por digest en Dockerfile, con parches y scripts propios; arranque por rangos (3, 2, 1 y 0) y endpoint HTTP `/health` listo en unos 9 minutos.
- Latencia de red: 22 µs por all-reduce RDMA frente a 65 µs con NCCL.
- Térmica: `cool.sh` reduce el pico del chip del nodo 0 de 89 °C (cuatro peticiones) a 74 °C (16 peticiones); sin él los prompts muy largos mantienen los cuatro nodos al máximo durante minutos.
- Muestreo recomendado por Mistral: `temperature 1.0`, `top_p 1.0`, `min_p 0.005`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash 422B-A24B Preview (base) | 422B totales / 24B activos | 1.048.576 tokens | GSM8K 97,65 %; MMLU-Pro 87,17 %; 26 tok/s en la configuración de referencia | Mistral 5 Ecosystem Open-Weight License | Hugging Face, pesos oficiales |
| Mistral 5 Flash 422B con esta receta | 422B / 24B activos | 1.048.576 tokens | GSM8K 97,42 %; MMLU-Pro 87,67 %; 43-44 tok/s por petición, 179 tok/s con 16 | Receta Apache-2.0; pesos con licencia de Mistral | Hugging Face, Dockerfile y scripts |
| Mistral 5 Nano 95B (receta relacionada) | 95B (activos no disponibles) | no disponible | no disponible | Apache-2.0 en la receta; pesos con licencia de Mistral | Hugging Face, pensado para 1-2 RTX PRO 6000 |

## Limitaciones y advertencias

- La licencia de los pesos es la Mistral 5 Ecosystem Open-Weight License, no Apache-2.0; Apache-2.0 se aplica solo a los parches y scripts de la receta. Hay que revisar las condiciones de uso comercial de Mistral antes de producción.
- La receta no incluye pesos: requiere descargar ~258 GB del checkpoint oficial y una revisión concreta (`418b84aa0a1f4c912fe220f544f515a44b259389`).
- Exige cuatro nodos DGX Spark idénticos en red RoCE con RDMA; no es una configuración portable a otros entornos sin adaptación.
- La conversión de capas BF16 a MXFP8 puede alterar la precisión; para mantener la precisión original hay que retirar las variables `VLLM_ML5_TRUNK` y `VLLM_ML5_GDP` de `start-rank.sh`.
- El arranque tarda aproximadamente 9 minutos y las pruebas con prompts muy largos mantienen los cuatro nodos al máximo, con riesgo térmico si no se ejecuta `cool.sh`.
- El guard de memoria es necesario porque CPU y GPU comparten memoria unificada en el Spark; un nodo sin memoria deja de responder.
- No hay información sobre sesgos, idiomas soportados ni resultados de benchmarks más allá de GSM8K y MMLU-Pro en la documentación disponible.
- Riesgo de alucinación inherente a modelos de este tamaño: no se ha publicado evaluación específica en la receta.
- Los repositorios tienen 0 descargas y 1 like en el momento de la consulta, por lo que la validación externa es escasa.
- El autor no está afiliado a Mistral ni a NVIDIA.

## Enlaces

- Repositorio de la receta en Hugging Face: https://huggingface.co/willyb23/Mistral-5-Flash-422B
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Receta relacionada para el Nano 95B: https://huggingface.co/willyb23/Mistral-5-Nano-95B
- Artículo técnico del autor: https://willboyden.github.io/portfolio/ai-engineering/local-recipes/nemochonk-flash-422b-four-gb10/
- Repositorio previo de despliegue en cuatro DGX Spark: https://github.com/tonyd2wild/Mistral5-NemoChonk-Flash-4x-DGX-Spark
- PR de vLLM 75326: https://github.com/vllm-project/vllm/pull/75326
- PR de vLLM 75384: https://github.com/vllm-project/vllm/pull/75384
- PR de vLLM 75378: https://github.com/vllm-project/vllm/pull/75378
- PR de vLLM 63161: https://github.com/vllm-project/vllm/pull/63161
