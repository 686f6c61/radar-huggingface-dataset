# ZoomieProject/Qwen3.5-9B-Zoomie

## Resumen

Qwen3.5-9B-Zoomie es una redistribución del modelo base Qwen/Qwen3.5-9B en el formato de empaquetado de pesos "Zoomie", publicada por el proyecto ZoomieProject. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint original de Qwen a un formato propio (`model.zoomie`) que registra la receta de construcción y permite reconstruir el paquete a partir de un `build.toml`. El repositorio incluye dos variantes cuantizadas: NVFP4 (6,46 GiB) y NVFP4-Compact (5,36 GiB).

El interés de esta ficha radica en que ilustra un caso de cuantización NVFP4 (formato de punto flotante de 4 bits de NVIDIA) aplicada a un modelo de ~9.000 millones de parámetros, con el objetivo de reducir el peso en disco y la huella de memoria frente al checkpoint en precisión original. El repo completo ocupa 27,7 GB, aunque cada variante empaquetada ocupa entre 5 y 6,5 GiB.

La información disponible es limitada: la model card solo describe el formato de empaquetado y las variantes, sin detallar arquitectura interna, datos de entrenamiento ni resultados de evaluación. Todos los datos no presentes en la información proporcionada se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B; detalles de arquitectura no incluidos en la informacion) |
| Parametros totales | ~9B (deducido del nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y NVFP4-Compact (pack de 6,46 GiB y 5,36 GiB respectivamente) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.zoomie` (formato propietario de Zoomie); tags: safetensors, compressed-tensors |
| Modelo base | Qwen/Qwen3.5-9B (commit `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) |
| Tamano del repositorio | 27,7 GB |
| Fecha de creacion | 2026-12-20 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.5-9B en la documentación proporcionada (tipo de transformer, número de capas, cabezas de atención, mecanismos de atención, etc.). El repositorio es una conversión de pesos, no un entrenamiento: la model card indica que cada carpeta contiene un `model.zoomie` generado a partir del checkpoint de Qwen, junto con la receta de construcción y un `build.toml` con la sección `[model] pack` que apunta a la carpeta correspondiente.

La innovación técnica documentada es el propio formato Zoomie: un empaquetado de pesos que registra el checkpoint de origen sin incluir los pesos originales, junto con la receta y los metadatos de construcción. Las variantes NVFP4 y NVFP4-Compact aplican cuantización de punto flotante de 4 bits (NVFP4), reduciendo el tamaño del pack a 6,46 GiB y 5,36 GiB respectivamente. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que el modelo es una derivación cuantizada del base.

## Capacidades

- Generación de texto: heredada del modelo base Qwen3.5-9B, aunque no se detallan capacidades específicas en la información disponible.
- Razonamiento y matemáticas: no disponible (no se documenta en la model card).
- Generación de código: no disponible (no se documenta en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del repo está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Empaquetado en formato Zoomie: capacidad propia del formato, que permite reconstruir el pack desde `build.toml` y registrar la receta de cuantización.

## Casos de uso

- Despliegue en memoria reducida: las variantes NVFP4 (6,46 GiB) y NVFP4-Compact (5,36 GiB) permiten cargar un modelo de ~9B en GPUs con menos VRAM que el checkpoint en precisión completa, útil en entornos con presupuesto de memoria ajustado.
- Reconstrucción reproducible de checkpoints cuantizados: el `build.toml` y la receta incluidos permiten regenerar el pack a partir del checkpoint de Qwen, lo que facilita auditorías de reproducibilidad en pipelines de investigación.
- Evaluación de cuantización NVFP4: el repositorio sirve como referencia para comparar el impacto de NVFP4 frente a NVFP4-Compact en un modelo Qwen3.5-9B, midiendo tamaño frente a calidad.
- Integración en flujos de trabajo con compressed-tensors: los tags `compressed-tensors` sugieren compatibilidad con herramientas de compresión de la familia compressed-tensors, útil para pipelines de cuantización automatizados.
- Distribución de modelos en entornos con ancho de banda limitado: el pack de 5-6,5 GiB es más ligero que el repo completo (27,7 GB), lo que reduce el coste de descarga y almacenamiento.
- Base para fine-tuning o adaptación posterior: al derivar del checkpoint oficial de Qwen3.5-9B bajo licencia Apache 2.0, puede servir como punto de partida para experimentos que requieran un modelo de ~9B cuantizado en 4 bits.
- Archivado y trazabilidad de versiones: el registro del commit exacto del modelo base (`c202236235762e1c871ad0ccb60c8ee5ba337b9a`) facilita la trazabilidad en entornos de producción que exigen reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño de los packs, NVFP4 (6,46 GiB) y NVFP4-Compact (5,36 GiB) requerirían al menos esa cantidad de VRAM más overhead de activaciones y KV cache; la cifra exacta no está documentada.
- GPU recomendadas: no disponible. El formato NVFP4 es un formato de punto flotante de 4 bits asociado a GPUs NVIDIA de última generación, pero la información proporcionada no especifica modelos concretos.
- ¿Cabe en GPU de consumo? No disponible. Con packs de 5-6,5 GiB, en teoría cabría en GPUs de consumo con 8-12 GB de VRAM, pero no hay confirmación en la documentación.
- Opciones de despliegue: el formato `model.zoomie` es propietario de Zoomie y requiere las herramientas del proyecto (https://github.com/dillon-blake/Zoomie). No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Zoomie (NVFP4) | ~9B | no disponible | `model.zoomie` (NVFP4, 6,46 GiB) | Apache 2.0 | Hugging Face (ZoomieProject) |
| Qwen3.5-9B-Zoomie (NVFP4-Compact) | ~9B | no disponible | `model.zoomie` (NVFP4-Compact, 5,36 GiB) | Apache 2.0 | Hugging Face (ZoomieProject) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | safetensors (checkpoint original) | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otras alternativas de cuantización (GPTQ, AWQ, GGUF Q4) en la información proporcionada.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta arquitectura, contexto, idiomas, capacidades ni benchmarks; cualquier evaluación de calidad requiere consultar la documentación del modelo base Qwen/Qwen3.5-9B.
- Formato propietario: `model.zoomie` no es un formato estándar (safetensors, GGUF); su uso requiere las herramientas del proyecto Zoomie, lo que limita la portabilidad a frameworks de inferencia convencionales.
- Riesgo de alucinación: no evaluado en la información disponible; aplican las limitaciones generales de los modelos de lenguaje de ~9B.
- Sesgos conocidos: no documentados; dependen del modelo base Qwen3.5-9B.
- Limitaciones de contexto e idioma: no disponibles; el campo de idiomas del repositorio está vacío.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y del formato Zoomie por separado.
- Cuantización NVFP4: la pérdida de calidad frente al checkpoint original no está cuantificada en la documentación; en producción conviene validar la degradación en las tareas objetivo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación externa.
- Fecha de creación futura (2026-12-20): dato tal cual aparece en el repositorio; no se dispone de contexto adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.5-9B-Zoomie
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyecto Zoomie: https://github.com/dillon-blake/Zoomie
- Variante NVFP4: https://huggingface.co/ZoomieProject/Qwen3.5-9B-Zoomie/tree/main/nvfp4
- Variante NVFP4-Compact: https://huggingface.co/ZoomieProject/Qwen3.5-9B-Zoomie/tree/main/nvfp4-compact
