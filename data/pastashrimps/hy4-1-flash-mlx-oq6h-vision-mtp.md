# pastashrimps/Hy4.1-flash-MLX-oQ6h-Vision-MTP

## Resumen

Hy4.1-flash-MLX-oQ6h-Vision-MTP es una conversión cuantizada del modelo multimodal Tencent Hy4.1-flash publicada por el usuario pastashrimps. Se trata de un checkpoint MoE con 220,26B parámetros lógicos (de los cuales unos 11,3B están activos por token según Tencent) que conserva el procesador de imagen, los pesos de visión y un drafter especulativo nativo DFly2.1 de cinco capas. La cuantización oQ6h/oQh trellis v2 reduce el repositorio original de 440,5 GB a 185,05 GB en 28 shards, un 57,99% menos.

La relevancia del release es doble: por un lado pone al alcance de equipos Apple Silicon un MoE multimodal de gran tamaño mediante MLX; por otro, exige oMLX 0.8.6rc2 o superior para oQh trellis v2 y el PR #7000 (o una versión posterior que lo incluya) para soportar DFly2.1, por lo que no es un checkpoint utilizable directamente con mlx-lm ni con mlx-vlm. La conversión parte del checkpoint instructivo original de Tencent sin abliteración, poda ni otras ediciones de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal basada en transformer, con tabla Engram, encoder de visión y drafter especulativo DFly2.1 (5 capas) |
| Parametros totales | 220.257.630.765 lógicos (220,26B); incluye ~63,36B de tabla Engram (~63,46B con proyecciones) |
| Parametros activos | ~11,3B por token (texto, dato de Tencent) |
| Longitud de contexto | Hasta 1M (según la model card del release) |
| Tipos de cuantizacion | oQ6h / oQh trellis v2 (plan affine por defecto 6 bits, group size 64; 415 overrides: 411 a 8 bits y 4 a 6 bits con group size 32); drafter DFly2.1 en BF16 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (otra, definida en LICENSE) |
| Formato de pesos | safetensors (28 shards, 185,050 GB; librería mlx, oQh trellis v2) |

Otros datos: 272 tensores oQh y 301 tensores affine refinados; 427.456.512 tiles trellis; 0 capas omitidas; conversión con oMLX 0.8.9 (app build 4515); calibración con el dataset oqe_code_multilingual (128 muestras × 512 tokens, caché imatrix reutilizada); tiempo reportado de la etapa oQh de 27.634,1 s (unas 7 h 40 min).

## Arquitectura y entrenamiento

Hy4.1-flash es un modelo MoE multimodal de Tencent con una tabla Engram de gran tamaño (63,36B parámetros) y un total de 220,26B parámetros lógicos, de los cuales unos 11,3B se activan por token para el texto. El release conserva los pesos de visión y el procesador de imagen, así que soporta la tarea image-text-to-text, e incorpora además el drafter especulativo DFly2.1 de cinco capas (96 tensores BF16 restaurados del shard de draft original) que habilita multi-token prediction dentro de oMLX mediante Lightning MTP.

La cuantización emplea el formato oQh trellis v2 propio de oMLX: almacena los pesos como códigos trellis con transformadas Hadamard, búsqueda de tiles en GPU y propagación de error entre tiles. No hay capas omitidas y la reconstrucción de la representación empaquetada coincide exactamente con el total lógico del checkpoint fuente (220.257.630.765 parámetros). El convertidor reutilizó su caché de imatrix con cobertura suficiente de datos y expertos. Cualquier detalle sobre dataset de entrenamiento original, tokens vistos o etapas de RLHF/DPO corresponde al checkpoint fuente de Tencent y no se detalla en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno con contexto declarado de hasta 1M tokens.
- Comprensión de imagen y texto (pipeline image-text-to-text), con procesador de imagen y pesos de visión incluidos.
- Razonamiento y tareas generativas propias de un modelo instructivo de Tencent (evaluaciones de referencia en la model card del modelo base).
- Decodificación especulativa mediante el drafter nativo DFly2.1 (multi-token prediction con Lightning MTP en oMLX).
- Cuantización de 6 bits con overrides a 8 bits en capas sensibles (415 overrides) y 4 capas a 6 bits con group size 32.
- Uso orientado a Apple Silicon vía MLX; requiere oMLX con oQh trellis v2 y soporte DFly2.1.
- Tool calling / function calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente multimodal en local sobre Apple Silicon: desplegar un VLM de gran tamaño en un Mac Studio con memoria unificada amplia usando oMLX, aprovechando los 185,05 GB empaquetados frente a los 440,5 GB del original.
- Análisis de documentos con imágenes y contexto extenso: el contexto declarado de hasta 1M tokens permite procesar contratos, informes o capturas junto con texto largo en una sola pasada.
- Generación asistida de código y texto en un flujo de trabajo de escritorio: al ser un modelo instructivo sin edición de comportamiento, sirve para tareas de generación y explicación en entornos de desarrollo locales.
- Evaluación de cuantización y formatos trellis: comparar fidelidad de predicciones de oQ6h frente al checkpoint BF16 original de Tencent para decidir si el ahorro del 57,99% en disco es aceptable en producción.
- Investigación en decodificación especulativa: estudiar el comportamiento de DFly2.1 con profundidades MTP variables (el autor de PR #7000 sugiere Fixed 4 como punto de partida en sus pruebas Q8, no en este build).
- Prototipado offline con privacidad de datos: al ejecutarse en local con MLX, evita enviar imágenes o documentos a servicios externos.
- Benchmarking de inferencia multimodal: usar el repo como punto de partida reproducible con el manifiesto SHA256SUMS para validar integridad y medir throughput en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card de Tencent Hy4.1-flash para la arquitectura y las evaluaciones del modelo fuente.

## Requisitos de hardware

- VRAM/almacenamiento: los pesos ocupan 185,05 GB (28 shards safetensors). Bajo el aviso de no inferir VRAM a partir del recuento automático de parámetros, se debe planificar memoria unificada o VRAM por encima de los 185 GB más overhead de activaciones y del drafter BF16.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (el destino natural es MLX / oMLX). En GPUs dedicadas (A100, H100, RTX 4090) no hay vía directa documentada porque el formato oQh trellis v2 es específico de oMLX.
- Cabe en consumer GPU: previsiblemente no cabe en GPUs de consumo con menos de ~200 GB de memoria; no hay datos oficiales para confirmar el mínimo exacto.
- Opciones de despliegue: oMLX 0.8.9 o posterior con oQh trellis v2 (0.8.6rc2+) y soporte DFly2.1 (PR #7000 o main posterior). No es compatible de forma directa con mlx-lm ni mlx-vlm, y no hay indicios de soporte en vLLM, llama.cpp o Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash-MLX-oQ6h-Vision-MTP | 220,26B lógicos, ~11,3B activos | Hasta 1M | tencent-hy-license | Hugging Face, 28 shards, 185,05 GB | Cuantización oQ6h trellis v2 para oMLX, con visión y drafter DFly2.1 |
| tencent/Hy4.1-flash (original) | 220,26B lógicos, ~11,3B activos | No disponible (ver model card del base) | tencent-hy-license | Hugging Face, 132 shards, 440,5 GB | Checkpoint fuente BF16; evaluaciones publicadas por Tencent |
| Modelos VLM de ~200B comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de alternativas equivalentes en la información proporcionada |

## Limitaciones y advertencias

- No es un checkpoint estándar de MLX affine: requiere oMLX con oQh trellis v2 y soporte DFly2.1 (PR #7000 o posterior). El build 0.8.9 sin ese parche rechazó 17 parámetros DFly2.1 en la prueba inicial del autor.
- La cuantización no es sin pérdida: cambia la representación de almacenamiento y puede alterar las predicciones respecto al modelo BF16 original.
- El chip de "Model size" de Hugging Face muestra 119,58B parámetros porque mezcla pesos affine expandidos, palabras trellis empaquetadas y metadatos de cuantización; no representa el total lógico (220,26B).
- La licencia es "other" con nombre tencent-hy-license; hay que revisar sus condiciones antes de cualquier uso comercial o redistribución.
- Recomendación de Fixed 4 como profundidad MTP procede de pruebas Q8 de terceros, no de una evaluación de este checkpoint oQ6h.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe sin consultar la model card de Tencent.
- Riesgo de alucinación y sesgos conocidos: no documentados en la información disponible para este release.
- El tamaño de 185,05 GB por sí solo restringe el despliegue a equipos con memoria unificada o VRAM extraordinariamente alta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pastashrimps/Hy4.1-flash-MLX-oQ6h-Vision-MTP
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Revisión fijada del modelo base: https://huggingface.co/tencent/Hy4.1-flash/tree/0db369642c550cab91645d0c4a6bc1739da2ac0c
- Licencia: https://huggingface.co/pastashrimps/Hy4.1-flash-MLX-oQ6h-Vision-MTP/blob/main/LICENSE
- Aviso: https://huggingface.co/pastashrimps/Hy4.1-flash-MLX-oQ6h-Vision-MTP/blob/main/NOTICE
- Checksums: https://huggingface.co/pastashrimps/Hy4.1-flash-MLX-oQ6h-Vision-MTP/blob/main/SHA256SUMS
- Guía de cuantización oQ de oMLX: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Release oMLX 0.8.6rc2 (oQh trellis v2): https://github.com/jundot/omlx/releases/tag/v0.8.6rc2
- PR #7000 de oMLX (DFly2.1): https://github.com/jundot/omlx/pull/7000
