# sup2ch/Qwen3.6-35B-A3B-CortexQuant-RU4-GGUF

## Resumen

CortexQuant RU4 es una cuantización GGUF extrema del modelo Qwen3.6-35B-A3B (Qwen, arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos), publicada por el usuario sup2ch bajo licencia Apache 2.0. La propuesta de esta variante es reducir drásticamente el tamaño del modelo mediante poda de expertos enrutados y cuantización IQ2_XXS con matriz de importancia (imatrix), hasta obtener un único archivo de 5,00 GB (16,53B parámetros efectivos, 112 de 256 expertos por capa) que pueda ejecutarse en GPU de 4 GB de VRAM compartiendo carga con la CPU.

El modelo está pensado para inferencia local en hardware modesto mediante llama.cpp con backend Vulkan, manteniendo el 94,9% de la puntuación de un IQ2_XXS completo en tareas de código y matemáticas y el 87,3% en el total de 1.791 evaluaciones emparejadas. Es relevante porque demuestra que un MoE de la familia Qwen3.6 puede comprimirse por debajo de los 5 GB con pérdida acotada y ejecutarse a 5,35 tokens/s en una Radeon RX 580 de 4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen35moe), 40 capas, 256 expertos enrutados por capa (112 activos tras poda) |
| Parámetros totales | 16.529.420.928 (pesos GGUF); el modelo padre Qwen3.6-35B-A3B tiene 35B totales / 3B activos |
| Parámetros activos | 8 expertos enrutados por token y capa (en el modelo padre) |
| Longitud de contexto | 4.096 tokens en la configuración medida; no disponible el máximo del modelo padre en esta ficha |
| Tipos de cuantización | IQ2_XXS con imatrix (RU4: poda a 112 expertos/capa) |
| Idiomas soportados | Inglés y ruso (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 4.998.773.440 bytes o 4 partes) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer Mixture-of-Experts con 40 capas y 256 expertos enrutados por capa, de los cuales se activan 8 por token. Esta variante CortexQuant RU4 no reentrena el modelo: aplica una poda selectiva que conserva 112 de los 256 expertos por capa y cuantiza los pesos restantes a IQ2_XXS con una matriz de importancia (imatrix), reduciendo el archivo de 10,68 GB (IQ2_XXS completo) a 4,99 GB. El resultado son 16,53B parámetros almacenados en formato GGUF, pensados para ejecutarse en llama.cpp con soporte `qwen35moe`.

No se dispone de información sobre el dataset de entrenamiento del modelo padre ni sobre procesos de RLHF o DPO. La model card indica que las comparativas con el modelo original se basan en estimaciones a partir de resultados públicos de terceros (FP8, Q4, NVFP4) y no en ejecuciones BF16/FP16 emparejadas. La innovación técnica destacable es la combinación de poda de expertos por capa con cuantización IQ2_XXS e imatrix, orientada a inferencia híbrida CPU+GPU con Vulkan.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Generación de código (se mencionan funciones cortas de Python, tests unitarios y explicaciones de errores).
- Razonamiento matemático en inglés y ruso (evaluado con MGSM).
- Seguimiento de instrucciones (IFEval en inglés y ruIFEval en ruso).
- Uso de herramientas (tool calling) evaluado con BFCL, con degradación notable respecto al modelo original.
- Soporte de razonamiento con etiquetas think, desactivable mediante `--reasoning off`.
- Capacidad multimodal: no disponible en este GGUF (los pesos BF16 originales son multimodales, pero esta variante es solo texto).

## Casos de uso

- Asistente de código en local: el modelo puede generar funciones cortas de Python, tests unitarios y explicaciones de errores en una GPU de 4 GB, útil para desarrolladores que trabajan sin conexión o con restricciones de privacidad.
- Educación y práctica de programación: permite explicar errores y proponer correcciones en inglés y ruso con un modelo de 5 GB, adecuado para entornos de aula con hardware modesto.
- Razonamiento matemático en ruso e inglés: soporta problemas de aritmética y álgebra (MGSM) con calidad razonable, útil para asistentes de estudio bilingües.
- Prototipado de agentes con tool calling supervisado: aunque el rendimiento en BFCL es bajo (33,33%), puede usarse en flujos de un solo paso con validación humana.
- Evaluación de técnicas de cuantización: sirve como referencia reproducible para estudiar el impacto de la poda de expertos y la cuantización IQ2_XXS en modelos MoE.
- Despliegue en entornos con VRAM limitada: ejecutable en Radeon RX 580 4 GB con Vulkan, útil para demos locales, pruebas de concepto y estaciones de trabajo sin GPU de gama alta.
- Generación de texto conversacional bilingüe: respuestas cortas en inglés y ruso, con advertencia de que las respuestas largas en ruso pueden repetirse o cortarse.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluaciones emparejadas propias, ejecutadas en Tesla T4 salvo la medición local):

| Tarea | Estimación original¹ | IQ2_XXS | RU4 | RU4 / estimación |
|---|---:|---:|---:|---:|
| Code · HumanEval+ | 90,2% | 85,98% | 84,15% | ≈93% |
| Math · MGSM EN | 98,2% | 96,40% | 93,60% | ≈95% |
| Math · MGSM RU | 95,0% | 90,00% | 81,60% | ≈86% |
| IFEval · EN | 90,1% | 78,93% | 71,35% | ≈79% |
| ruIFEval · RU | 82,0% | 70,79% | 51,76% | ≈63% |
| Tool use · BFCL | 77,8% | 51,11% | 33,33% | ≈43% |
| Total · 1.791 | 89,2% | 80,4% | 70,2% | ≈79% |

¹ La columna de estimación del modelo original mezcla comparativas públicas (IFEval en inglés y BFCL) con estimaciones de código a partir de ejecuciones FP8 y Q4; para matemáticas se asume que el original corregiría la mitad de los errores de IQ2 en cada idioma, y para ruIFEval se aplica la ganancia de 11,2 puntos de IFEval en inglés. Ejecuciones externas con ajustes distintos.

En código y matemáticas, RU4 resolvió 576 de 664 prompts frente a 607 del IQ2_XXS completo (ratio 94,9%). En el total de 1.791 evaluaciones emparejadas, RU4 obtuvo 1.257 frente a 1.440 del IQ2_XXS (87,3%), coincidiendo con 1.153 de los aciertos de referencia (80,1%).

Rendimiento local medido: 5,35 tokens/s en 12 respuestas cortas, 64 s de arranque y contexto de 4.096 tokens sobre Radeon RX 580 4 GB + Ryzen 5 1600 + 16 GB RAM con Vulkan.

## Requisitos de hardware

- VRAM estimada: 4 GB para el archivo de 5,00 GB con carga parcial en CPU (`--n-cpu-moe 24`); se requiere memoria adicional para contexto y buffers de trabajo.
- GPU recomendadas: Radeon RX 580 4 GB (medida de referencia); cualquier GPU con soporte Vulkan y al menos 4 GB de VRAM.
- Cabe en GPU de consumo: sí, en GPUs de 4 GB o más con Vulkan; el modelo reparte capas entre GPU y RAM del sistema.
- Opciones de despliegue: llama.cpp b11798 o posterior con soporte `qwen35moe` y backend Vulkan; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 5,35 tokens/s en la configuración medida (RX 580 4 GB, contexto 4.096); 64 s de arranque. No hay datos de throughput en GPU de gama alta.
- Comando de referencia: `llama-cli -m <gguf> --device Vulkan0 -ngl 99 --n-cpu-moe 24 --load-mode none --fit off -c 4096 -b 128 -ub 128 -t 6 --no-repack --no-warmup --reasoning off --temp 0 --top-k 1 --repeat-penalty 1.0 --dry-multiplier 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CortexQuant RU4 (este) | 16,53B en GGUF (112/256 expertos) | 4.096 tokens medidos | 70,2% total; 84,15% HumanEval+ | Apache 2.0 | GGUF en HF, 5,00 GB |
| Qwen3.6-35B-A3B IQ2_XXS completo | 35B totales / 3B activos | no disponible | 80,4% total; 85,98% HumanEval+ | Apache 2.0 | GGUF en HF, 10,68 GB |
| Qwen3.6-35B-A3B BF16 (original) | 35B totales / 3B activos | no disponible | ≈89,2% total (estimado) | Apache 2.0 | Pesos BF16 multimodales, 71,9 GB |
| Qwen3.6-35B-A3B NVFP4 (Red Hat AI) | 35B totales / 3B activos | no disponible | usado como fuente de referencia | Apache 2.0 | HF |

## Limitaciones y advertencias

- Riesgo de alucinación y errores en código: la model card recomienda revisar el código generado antes de ejecutarlo.
- Respuestas largas en ruso pueden repetirse o cortarse a mitad de palabra.
- Tool calling multi-paso requiere supervisión; el rendimiento en BFCL cae al 33,33% (≈43% de la estimación del original).
- Degradación notable en ruso: ruIFEval baja a 51,76% (≈63% del original) frente a 71,35% en inglés.
- La cuantización IQ2_XXS y la poda de expertos implican pérdida de calidad frente al modelo BF16; las comparativas con el original son estimaciones, no ejecuciones emparejadas.
- Contexto limitado a 4.096 tokens en la configuración medida; no se documenta el máximo soportado por el modelo padre.
- Requiere una build de llama.cpp con soporte `qwen35moe` y Vulkan (b11798 o posterior); otras herramientas (vLLM, Ollama, TGI) no están documentadas para este GGUF.
- El modelo es solo texto; las capacidades multimodales del modelo padre no están disponibles en esta variante.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.6-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sup2ch/Qwen3.6-35B-A3B-CortexQuant-RU4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Pesos BF16 del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/345d467b117d1fd5eda9b879a5988de9ae5f47a7
- Descarga directa del GGUF único: https://huggingface.co/sup2ch/Qwen3.6-35B-A3B-CortexQuant-RU4-GGUF/resolve/main/Qwen3.6-35B-A3B-CortexQuant-RU4-ru50-s8-112E-IQ2_XXS.gguf
- README en ruso: https://huggingface.co/sup2ch/Qwen3.6-35B-A3B-CortexQuant-RU4-GGUF/blob/main/README_RU.md
- Tablas de benchmarks: https://huggingface.co/sup2ch/Qwen3.6-35B-A3B-CortexQuant-RU4-GGUF/blob/main/BENCHMARKS.md
- Resultados JSON: https://huggingface.co/sup2ch/Qwen3.6-35B-A3B-CortexQuant-RU4-GGUF/blob/main/results.json
- Checksums SHA256: https://huggingface.co/sup2ch/Qwen3.6-35B-A3B-CortexQuant-RU4-GGUF/blob/main/SHA256SUMS
- llama.cpp b11798: https://github.com/ggml-org/llama.cpp/releases/tag/b11798
- Referencia FP8 (UraionLabs): https://huggingface.co/UraionLabs/Uraion-Cyber-V1.0/blob/66a9157abf3a84901279c36b838a66b31d347aa3/README.md
- Referencia Q4 (EvalPlus issue): https://github.com/evalplus/evalplus/issues/299
- Referencia NVFP4 (Red Hat AI): https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-NVFP4/blob/9b478f8aa61ef26aadb72a337403eacbc545649b/bf16_every_eval_ever/ifeval.json
- Referencia BFCL (Red Hat AI): https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-NVFP4/blob/9b478f8aa61ef26aadb72a337403eacbc545649b/base_score/Qwen_Qwen3.6-35B-A3B/multi_turn/BFCL_v4_multi_turn_base_score.json
