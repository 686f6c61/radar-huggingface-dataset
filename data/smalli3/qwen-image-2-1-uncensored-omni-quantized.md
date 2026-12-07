# smalli3/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una compilación de pesos cuantizados del modelo de difusión Qwen-Image-2.1, publicada por el usuario smalli3 bajo el paraguas de ChatR Labs. Se trata de un adaptador LoRA de rango 128 (denominado Omni) fusionado sobre el modelo base Qwen/Qwen-Image-2.1 con fuerza 1.0 y posteriormente cuantizado en múltiples formatos. El resultado es un modelo de texto-a-imagen y edición de imagen de aproximadamente 7.115 millones de parámetros (7,1 B) que conserva la arquitectura del transformer de difusión original.

El interés de esta ficha radica en su doble naturaleza: por un lado, es una destilación práctica de un modelo de imagen de gran tamano en formatos que caben en GPUs de consumo (GGUF Q4_0 de 4,20 GB, NF4 de 3,67 GB); por otro, incorpora un ajuste fino orientado a eliminar restricciones de contenido (etiquetado como "uncensored"), lo que lo diferencia del modelo base oficial. El repositorio incluye además LoRAs Turbo de 4 y 8 pasos que reducen el coste de inferencia de 35 pasos con CFG 5.0 a 8 o 4 pasos con CFG 1.0.

La relevancia actual es doble: demuestra que los modelos de difusión de 7 B pueden ejecutarse en hardware asequible mediante cuantización agresiva, y establece un estándar de evaluación reproducible (omni-eval) para tareas de generación y edición de imagen. No obstante, su licencia qwen-research y su naturaleza derivada del modelo base condicionan fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (modelo de imagen Qwen-Image-2.1), con adaptador LoRA de rango 128 fusionado |
| Parametros totales | 7.115.124.736 (7,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | GGUF BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0; FP8 E4M3; INT8 ConvRot; NVFP4; FP8 (torchao); NF4 (bitsandbytes); INT8 (bitsandbytes); BF16 safetensors |
| Idiomas soportados | No disponibles (el prompt textual depende del text encoder del modelo base) |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors, GGUF |
| Tamano del repo | 93,2 GB (incluye todas las variantes) |
| Pipeline | text-to-image (con capacidad de edición de imagen) |
| Libreria | diffusers |
| Modelo base | Qwen/Qwen-Image-2.1 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del transformer de difusión de Qwen-Image-2.1, sobre el que se ha fusionado un adaptador LoRA de rango 128 entrenado por ChatR Labs (denominado Omni). La fusión se realiza a fuerza 1.0, es decir, el adaptador se incorpora completamente a los pesos del transformer antes de cuantizar. El repositorio solo contiene los pesos del transformer cuantizados; el text encoder, el processor y el VAE deben tomarse del repositorio base Qwen/Qwen-Image-2.1.

El entrenamiento del adaptador se realizó sobre el modelo base con infraestructura GPU proporcionada por ChatR AI. La model card menciona checkpoints en los pasos 32.000 y 90.000, siendo este último el que se distribuye en los archivos publicados (step90000). No se detalla la composición del dataset de entrenamiento ni el número de tokens o imágenes utilizadas. El ajuste "uncensored" sugiere una curación orientada a reducir los filtros de contenido del modelo original, aunque no se especifica la metodología exacta. Como innovación técnica destacable, el repositorio incluye LoRAs Turbo de 4 y 8 pasos que permiten generar con CFG 1.0, reduciendo el coste computacional entre 6 y 7 veces respecto a los 35 pasos con CFG 5.0 del modelo estándar.

## Capacidades

- Generación de texto a imagen (text-to-image) de alta resolución a partir de prompts textuales.
- Edición de imagen (image-editing), incluyendo modificación de imágenes existentes guiada por texto.
- Generación en pocos pasos mediante LoRAs Turbo: 8 pasos (CFG 1.0) o 4 pasos (CFG 1.0), frente a los 35 pasos con CFG 5.0 estándar.
- Ejecución en ComfyUI mediante archivos GGUF, FP8 E4M3, INT8 ConvRot y NVFP4.
- Ejecución en Diffusers mediante FP8 (torchao), NF4 e INT8 (bitsandbytes) y BF16 safetensors.
- Ajuste orientado a contenido sin restricciones (uncensored), según declara el autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio; es un modelo de imagen, no de lenguaje.

## Casos de uso

- Generación de ilustraciones en estaciones de trabajo con GPU de consumo: usando el GGUF Q4_0 (4,20 GB) o NF4 (3,67 GB), el modelo cabe en GPUs con 8 GB de VRAM, permitiendo generar imágenes desde un portátil con RTX 4060 o similar.
- Edición de imágenes en flujos de posproducción: la capacidad de image-editing permite modificar fotografías existentes mediante prompts, integrándose en pipelines de retoque o diseño gráfico donde se requiere iteración rápida.
- Prototipado rápido en ComfyUI: los workflows incluidos (8 pasos Turbo, 35 pasos texto-a-imagen y edición) permiten a diseñadores sin experiencia en código generar y editar imágenes con un solo archivo GGUF.
- Investigación sobre cuantización de modelos de difusión: el repositorio ofrece la misma matriz de pesos en más de diez formatos (GGUF, FP8, INT8, NVFP4, NF4), lo que permite comparar calidad y velocidad entre esquemas de cuantización sobre un mismo modelo.
- Generación de contenido creativo sin filtros: el ajuste uncensored está orientado a artistas e investigadores que necesitan explorar prompts que el modelo base rechazaría, aunque con las advertencias legales correspondientes.
- Evaluación reproducible de modelos de imagen: el código omni-eval y el estándar de benchmark publicados permiten reproducir las puntuaciones General SFW, GEdit-Bench e identidad, útil para comparar este modelo con alternativas open source.
- Despliegue en entornos con VRAM limitada mediante LoRA Turbo de 4 pasos: reduce el tiempo de inferencia de forma drástica (6-7× frente a 35 pasos), adecuado para aplicaciones interactivas donde la latencia es crítica.

## Benchmarks y rendimiento

La model card menciona la publicación de resultados de benchmark para los pasos 32.000 y 90.000, así como un leaderboard comparativo con otros modelos open source que realizan texto-a-imagen y edición de imagen. Sin embargo, los valores numéricos concretos (MMLU, HumanEval, GSM8K u otras métricas de imagen como FID, CLIP score o GEdit-Bench) no se incluyen en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo transformer; hay que sumar text encoder y VAE del modelo base):
  - BF16 safetensors: ~14,23 GB para el transformer.
  - FP8 E4M3 / FP8 torchao / INT8: ~7,12 GB.
  - GGUF Q8_0: ~7,69 GB; Q6_K: ~6,00 GB; Q5_K_M: ~5,21 GB; Q4_K_M: ~4,47 GB; Q4_0: ~4,20 GB.
  - NVFP4: ~4,20 GB (calidad inferior según nota del autor).
  - NF4 (bitsandbytes): ~3,67 GB.
- GPU recomendadas: A100 o H100 para BF16 y generación a 35 pasos; RTX 4090 (24 GB) para FP8/INT8 con comodidad; RTX 4080/4070 Ti (16 GB) para GGUF Q6_K o Q5_K_M; RTX 4060 Ti (8-16 GB) o RTX 3060 (12 GB) para GGUF Q4_0 y NF4.
- Cabe en GPU de consumo: sí, en cualquiera con 8 GB o más usando GGUF Q4_0 o NF4, siempre que se sume la memoria del text encoder y el VAE.
- Opciones de despliegue: ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4), Diffusers (FP8 torchao, NF4, INT8 bitsandbytes, BF16). No se mencionan vLLM, llama.cpp ni Ollama, que no son aplicables a un modelo de difusión de imagen.
- Latencia y throughput: la model card indica que la LoRA Turbo de 8 pasos es "aproximadamente 6-7× más rápida que 35 pasos con CFG 5.0". No se proporcionan valores absolutos de latencia ni de imágenes por segundo.

## Comparativa con modelos similares

No se dispone de datos numéricos de benchmarks en la información proporcionada para establecer una comparación cuantitativa fiable. La model card menciona un leaderboard propio que compara este modelo de 8 pasos con otros modelos open source que realizan texto-a-imagen y edición de imagen, pero no se incluyen los resultados en el material disponible. Se puede señalar, a nivel cualitativo:

| Modelo | Parametros | Contexto | Edicion de imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7,1 B | No aplica (imagen) | Sí | qwen-research | Hugging Face (este repo) |
| Qwen/Qwen-Image-2.1 (base) | 7,1 B | No aplica (imagen) | Sí (según base) | qwen-research | Hugging Face |
| Otros modelos open de imagen | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar parámetros, contexto ni rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial. Es imprescindible revisar el archivo LICENSE del repositorio base antes de cualquier despliegue en producción.
- El repositorio solo contiene los pesos del transformer; el text encoder, el processor y el VAE deben descargarse del modelo base Qwen/Qwen-Image-2.1, lo que incrementa el espacio en disco y la complejidad del despliegue.
- El ajuste "uncensored" elimina filtros de contenido, lo que puede generar material inapropiado, ofensivo o ilegal según la jurisdicción. El usuario es responsable del contenido generado.
- La cuantización NVFP4 tiene "calidad inferior" según la propia nota del autor; el INT8 (bitsandbytes) solo es válido para edición de imagen, no para texto-a-imagen.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede producir artefactos, anatomías incorrectas o texto ilegible en las imágenes.
- No se documentan los idiomas soportados por el text encoder; el rendimiento multilingüe del prompt depende del modelo base y no está cuantificado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado y actualizado el mismo día (2026-12-07), por lo que no hay validación comunitaria ni reportes de terceros sobre su calidad real.
- El tamano del repo (93,2 GB) es elevado; conviene descargar solo la variante necesaria en lugar del repositorio completo.
- No se especifican los datos de entrenamiento del adaptador ni la metodología exacta del ajuste uncensored, lo que dificulta evaluar sesgos sistemáticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smalli3/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground de ChatR AI: https://thechatr.ai/playground
- ChatR AI: https://thechatr.ai
- Codigo de evaluacion omni-eval: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
