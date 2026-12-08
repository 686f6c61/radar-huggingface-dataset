# Therrym37/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una compilación de pesos cuantizados del adaptador Omni (rango 128) del proyecto ChatR Labs, fusionado sobre el modelo base Qwen/Qwen-Image-2.1 con una fuerza de LoRA de 1.0 y posteriormente cuantizado en múltiples formatos. El repositorio lo publica el usuario Therrym37 y está pensado para generación de imágenes a partir de texto (text-to-image) y edición de imágenes, con un enfoque explícitamente "uncensored" (sin filtros de contenido). Se distribuye únicamente con los pesos del transformer cuantizados; el codificador de texto, el procesador y el VAE deben tomarse del repositorio base.

El modelo se apoya en la arquitectura del Qwen-Image-2.1 original, un modelo de difusión para imágenes con aproximadamente 7.115 millones de parámetros en el transformer. La versión aquí publicada ofrece un abanico amplio de formatos de cuantización (GGUF de BF16 a Q4_0, FP8, INT8 ConvRot, NVFP4, NF4 e INT8 de bitsandbytes) orientados a distintos runtimes, principalmente ComfyUI y Diffusers, lo que facilita su despliegue en hardware de consumo.

Su relevancia actual radica en que combina dos tendencias: por un lado, la cuantización agresiva de modelos de difusión para hacerlos viables en GPUs de gama media; por otro, la publicación de variantes sin restricciones de contenido, un nicho con demanda pero con implicaciones legales y éticas importantes. El repositorio incluye además LoRAs Turbo de 8 y 4 pasos para acelerar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (transformer) basado en Qwen-Image-2.1; adaptador Omni de rango 128 fusionado sobre el base |
| Parametros totales | 7.115.124.736 (transformer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, INT8 ConvRot, NVFP4, FP8 (torchao), NF4 (bitsandbytes), INT8 (bitsandbytes), BF16 |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors, GGUF |
| Tamano del repo | 93.2 GB |
| Pipeline | text-to-image (con capacidades de edición de imagen) |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Libreria | diffusers |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del transformer de difusión de Qwen-Image-2.1, sobre el que se ha fusionado un adaptador Omni de rango 128 entrenado por ChatR Labs a fuerza de LoRA 1.0. No se trata de un modelo entrenado desde cero, sino de un ajuste fino (fine-tuning) mediante LoRA sobre el modelo base, posteriormente cuantizado. El repositorio no incluye el codificador de texto, el procesador ni el VAE, que deben obtenerse del repositorio base de Qwen.

La model card menciona que el entrenamiento se realizó con infraestructura GPU proporcionada por ChatR AI y que se publicaron resultados de benchmarks en los pasos 32.000 y 90.000 del entrenamiento. Se ofrecen LoRAs Turbo adicionales (8 pasos con CFG 1.0 y 4 pasos con CFG 1.0) para reducir el número de pasos de inferencia desde los 35 pasos estándar con CFG 5.0, logrando aproximadamente 6-7 veces más velocidad con el LoRA de 8 pasos. No se detalla la composición del dataset de entrenamiento ni el número de tokens o imágenes utilizadas.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con el transformer cuantizado.
- Edición de imágenes (image-editing), según los tags y la model card.
- Variantes "uncensored": sin filtros de contenido explícitos, orientadas a generar contenido que los modelos con alineación rechazarían.
- Compatibilidad con ComfyUI y Diffusers según el formato de cuantización elegido.
- LoRAs Turbo para inferencia acelerada: 8 pasos (CFG 1.0) y 4 pasos (CFG 1.0).
- Flujos de trabajo (workflows) de ComfyUI incluidos para Turbo de 8 pasos y para text-to-image y edición de 35 pasos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Generación de imágenes en local con ComfyUI: usando los GGUF Q4_K_M o Q4_0 (4,2-4,5 GB) se puede ejecutar el modelo en GPUs de consumo con VRAM limitada, cargando el codificador de texto y el VAE desde el repositorio base.
- Edición de imágenes por instrucciones: el modelo soporta image-editing, por lo que puede emplearse para modificar imágenes existentes (cambiar estilo, añadir o quitar elementos) en flujos de trabajo de ComfyUI con los workflows incluidos.
- Prototipado rápido con LoRA Turbo de 4 u 8 pasos: reduce el coste computacional de la inferencia (6-7 veces más rápido que 35 pasos con CFG 5.0), adecuado para iterar sobre prompts en entornos de investigación.
- Investigación sobre cuantización de modelos de difusión: el repositorio ofrece múltiples formatos (GGUF, FP8, INT8, NVFP4, NF4) que permiten comparar calidad y rendimiento entre precisiones en un mismo modelo.
- Despliegue en pipelines de Diffusers: las variantes FP8 (torchao), NF4 e INT8 (bitsandbytes) están pensadas para integrarse en scripts de Python con la librería diffusers, útil para automatizar generación por lotes.
- Evaluación de contenido sin restricciones en entornos controlados: para estudiar sesgos, seguridad o comportamiento de modelos "uncensored" en investigación académica, siempre con las salvaguardas legales y éticas correspondientes.

## Benchmarks y rendimiento

La model card menciona la publicación de resultados de benchmarks para los pasos 32.000 y 90.000, así como un leaderboard y un estándar de evaluación en github.com/chatrlabs/omni-eval, pero no se incluyen cifras concretas en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo transformer): desde ~3,7 GB con NF4 (bitsandbytes) hasta ~14,2 GB con BF16, pasando por ~4,2 GB con Q4_0/NVFP4, ~4,5 GB con Q4_K_M, ~5,2 GB con Q5_K_M, ~6,0 GB con Q6_K, ~7,1-7,7 GB con FP8/INT8/Q8_0.
- Hay que sumar la VRAM del codificador de texto y del VAE, que no están incluidos en este repositorio y deben tomarse del modelo base.
- GPU recomendadas: no especificadas en la información disponible. Por los tamaños, los formatos Q4 y NF4 podrían caber en GPUs de consumo de 8-12 GB, y BF16 requeriría GPUs de 16 GB o superiores; sin embargo, esto es una estimación basada en el tamaño de los pesos y no un dato confirmado por el autor.
- Opciones de despliegue: ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4), Diffusers (FP8 torchao, NF4, INT8 bitsandbytes, BF16).
- Latencia y throughput: no disponibles; la model card indica que el LoRA Turbo de 8 pasos es aproximadamente 6-7 veces más rápido que 35 pasos con CFG 5.0, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized (este) | 7.115 M (transformer) | No disponible | GGUF, FP8, INT8, NVFP4, NF4, BF16 | qwen-research | Variante uncensored cuantizada, con LoRAs Turbo |
| Qwen/Qwen-Image-2.1 (base) | No disponible en la información | No disponible | No disponible | qwen-research | Modelo base oficial, presumiblemente con alineación |
| Otros modelos open de text-to-image + edición | No disponible | No disponible | No disponible | No disponible | La model card menciona un leaderboard comparativo en LEADERBOARD.md, pero sin cifras en la información disponible |

No se dispone de datos suficientes para una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias

- El modelo es explícitamente "uncensored": no aplica filtros de contenido, lo que puede generar material ofensivo, ilegal o dañino. Su uso comercial o público conlleva riesgos legales y reputacionales.
- La licencia es "qwen-research" (license: other), lo que probablemente restringe el uso comercial; debe revisarse el archivo LICENSE del repositorio antes de cualquier despliegue en producción.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión, especialmente en cuantizaciones agresivas como NVFP4 (la model card advierte de menor calidad) e INT8 de bitsandbytes (limitado a edición de imagen).
- El repositorio solo incluye el transformer cuantizado; requiere descargar el codificador de texto, el procesador y el VAE del modelo base, lo que añade complejidad de despliegue y consumo adicional de VRAM.
- No se documentan idiomas soportados ni longitud de contexto; el rendimiento multilingüe en prompts no está garantizado.
- El modelo tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-08), por lo que no hay evidencia de validación por parte de la comunidad.
- No se han publicado cifras de benchmarks en la información disponible, lo que impide verificar la calidad frente a alternativas.
- El autor del repositorio (Therrym37) no coincide con el proyecto ChatR Labs que aparece en la model card, lo que conviene tener en cuenta respecto a la procedencia y trazabilidad de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Therrym37/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground de ChatR: https://thechatr.ai/playground
- ChatR AI: https://thechatr.ai
- Código y estándar de evaluación: https://github.com/chatrlabs/omni-eval
- Estándar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
