# VisualInference/P-JiT-21K-MLX-8bit

## Resumen

P-JiT 21K MLX 8bit es una exportación a MLX del modelo de generación de imágenes a partir de texto Linum-AI/pjit-21k, un DiT (Diffusion Transformer) de 2.180 millones de parámetros que opera directamente en espacio de píxeles, sin VAE. La conversión la publica VisualInference y viene acompañada de un codificador de texto Qwen3.5-4B recortado a los 28 bloques que el modelo consume, pensado para ejecutarse en Apple Silicon mediante la librería MLX y el runner pjit-mlx.

El objetivo de esta variante es hacer viable la inferencia en hardware de consumo de Apple: frente a PyTorch sobre MPS, el tier de 8 bits reduce el tiempo por imagen de 139 s a 79 s y el pico de memoria del proceso de 14,9 GB a 5,0 GB (o 3,6 GB con la bandera `--low-memory`), todo con una descarga de 6,9 GB frente a 18,0 GB. Es relevante ahora porque permite generar imágenes en un Mac mini o MacBook con Apple Silicon, sin GPU NVIDIA y sin cuantizaciones agresivas que degraden la salida de forma apreciable.

Los pesos del modelo original y de Qwen3.5-4B se distribuyen con licencia Apache-2.0, la misma que la conversión y el runner.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) en espacio de píxeles, junto a codificador de texto Qwen3.5-4B (bloques 0-27) |
| Parámetros totales | 2,18B (DiT P-JiT 21K); el codificador de texto Qwen3.5-4B se distribuye aparte en el mismo repositorio |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (cuantización MLX); el repositorio también incluye embeddings y encoder en bf16 y existe un tier bf16 separado |
| Idiomas soportados | No disponible (prompts de texto libre en inglés según los ejemplos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería mlx); repo de 7,0 GB, descarga indicada de 6,9 GB |

## Arquitectura y entrenamiento

El modelo base es un Diffusion Transformer que modela la difusión directamente sobre píxeles, sin codificador VAE intermedio, a diferencia de los pipelines latentes tipo Stable Diffusion. La exportación separa el pipeline en dos componentes: el DiT (`dit/model.safetensors`) y un codificador de texto derivado de Qwen3.5-4B, limitado a los bloques 0-27 con los que el modelo fue entrenado, con embeddings en bf16 (`embed_tokens.safetensors`) leídos por filas desde un memory map. Únicamente el DiT se cuantiza a 8 bits; el encoder de texto permanece en bf16.

En cuanto al entrenamiento, la model card de la conversión no detalla el corpus ni el número de tokens: solo refleja el aviso del autor original de que fue entrenado con captions densas de 50 a 80 palabras. La exactitud numérica de la conversión sí está documentada: en fp32 el DiT y el encoder de MLX coinciden con la referencia de PyTorch con un error relativo de unas 3e-6, y una ejecución completa de 50 pasos en fp32 reproduce el sampler de referencia en el 99,5 % de los píxeles. El tier bf16 reproduce las imágenes de la galería de Linum con un PSNR mediano de 35 dB frente a los originales AVIF; el tier de 8 bits baja a 29,6 dB y puede bifurcar a otra imagen de calidad equivalente en prompts sensibles.

## Capacidades

- Generación de imágenes a partir de texto en espacio de píxeles, con prompts descriptivos en inglés.
- Control de semilla y relación de aspecto mediante el runner (`--seeds`, `--aspect`, por ejemplo 4:3).
- Resolución de trabajo de 1152×864 con 50 pasos en los ejemplos publicados.
- Reproducción fiel de las imágenes de la galería original a 50 pasos (14 de 15 pruebas en el tier de 8 bits).
- Ejecución en Apple Silicon mediante MLX con modo de bajo consumo (`--low-memory`).
- No soporta generación de texto dentro de la imagen (el modelo no sabe renderizar texto) y presenta dificultades con figuras de cuerpo entero y multitudes.
- Soporte de tool calling, agentes, modo de razonamiento, visión o audio: no aplicable a este modelo (es un modelo text-to-image).

## Casos de uso

- Generación de ilustraciones y prototipos visuales en local sobre un Mac: el tier de 8 bits necesita solo 3,6 GB de pico con `--low-memory`, de modo que un Mac mini o MacBook de gama media puede producir imágenes de 1152×864 en torno a 79 s por imagen a 50 pasos, sin servicio en la nube.
- Prototipado rápido de conceptos para diseño de producto o editorial: la relación de aspecto configurable (`--aspect 4:3`) y la semilla reproducible permiten iterar prompts y conservar variantes concretas.
- Investigación sobre difusión en espacio de píxeles: al ser una conversión con error relativo ≈ 3e-6 frente a la referencia en fp32, es una base fiable para experimentos de ablación, comparación de samplers o estudios de cuantización sin depender de hardware NVIDIA.
- Producción de material visual para documentos o presentaciones con prompts densos de 50 a 80 palabras: el modelo está entrenado para ese formato de caption, así que funciona mejor cuando el usuario redacta descripciones largas y específicas en lugar de palabras clave sueltas.
- Evaluación comparativa de cuantización: el repositorio documenta PSNR mediano (35 dB en bf16, 29,6 dB en 8 bits) y tasa de coincidencia visual (15/15 frente a 14/15), de modo que sirve para estudiar el compromiso calidad/memoria con métricas reproducibles.
- Integración en pipelines creativos offline con licencia permisiva: al ser Apache-2.0 tanto los pesos originales como la conversión y el runner, puede incorporarse en herramientas internas o productos sin obligaciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de generación de imágenes (FID, CLIP score u otros) en la información disponible. Los únicos datos cuantitativos son de rendimiento y fidelidad de la conversión:

| Medición | Tier 8 bits | PyTorch en MPS |
|---|---|---|
| Tiempo total, 1152×864, 50 pasos (M4 Pro) | 79 s | 139 s |
| Pico de memoria del proceso | 5,0 GB (3,6 GB con `--low-memory`) | 14,9 GB |
| Descarga | 6,9 GB | 18,0 GB |

| Métrica de fidelidad | Valor |
|---|---|
| Error relativo MLX fp32 frente a referencia PyTorch | ≈ 3e-6 |
| Coincidencia de píxeles en ejecución fp32 de 50 pasos | 99,5 % (resto dentro de 1/255) |
| PSNR mediano, tier bf16 frente a originales AVIF | 35 dB |
| PSNR mediano, tier 8 bits frente a originales AVIF | 29,6 dB |
| Reproducción de galería (mismos prompt y semilla) | 14 de 15 en 8 bits |

## Requisitos de hardware

- Pico de memoria del proceso completo: 5,0 GB sin optimizaciones y 3,6 GB con `--low-memory` (recorre el DiT bloque a bloque y limita la caché de buffers de MLX, con píxeles idénticos).
- Hardware recomendado: Apple Silicon con memoria unificada; los benchmarks publicados se hicieron en un M4 Pro y en un Mac mini. No hay datos para GPUs NVIDIA o AMD en esta variante MLX.
- No requiere GPU dedicada: con 3,6-5,0 GB de pico cabe en cualquier Mac con Apple Silicon de 16 GB o más, y presumiblemente en configuraciones de 8 GB con `--low-memory`.
- Despliegue: librería MLX con el runner `pjit-mlx` (`pip install git+https://github.com/felix-ab/pjit-mlx`), descarga automática del tier con `--tier 8bit` o copia local con `hf download`. No se ofrece soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un pipeline de difusión.
- Latencia: 79 s por imagen de 1152×864 a 50 pasos en M4 Pro. No se informa de throughput en lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| P-JiT 21K MLX 8bit (esta ficha) | DiT en espacio de píxeles, MLX | 2,18B DiT + Qwen3.5-4B recortado | 1152×864 en los ejemplos; contexto no disponible | 8 bits MLX | Apache-2.0 | Hugging Face, 16 descargas |
| Linum-AI/pjit-21k (original) | DiT en espacio de píxeles, PyTorch | 2,18B DiT + Qwen3.5-4B | Mismo pipeline, sin cuantizar | bf16/fp32 | Apache-2.0 | Hugging Face |
| P-JiT 21K MLX bf16 (tier del runner) | DiT en espacio de píxeles, MLX | Mismo que el original | Mismo pipeline | bf16 | Apache-2.0 | Descarga vía `pjit-mlx --tier bf16` |
| Stable Diffusion 3 / Flux (alternativas latentes) | DiT con VAE latente | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No hay datos de benchmarks de imagen que permitan comparar calidad de generación con otros modelos; la comparación se limita a formato, cuantización, licencia y requisitos de memoria.

## Limitaciones y advertencias

- El modelo fue entrenado con captions densas de 50 a 80 palabras; los prompts cortos o de estilo palabra clave probablemente produzcan resultados pobres.
- No puede renderizar texto dentro de las imágenes.
- Tiene dificultades con figuras de cuerpo entero y con multitudes.
- La cuantización a 8 bits puede bifurcar la imagen a otra diferente en prompts sensibles (1 de 15 casos en la galería), con mayor deriva de detalle fino que el tier bf16 (29,6 dB frente a 35 dB).
- El sesgo del modelo original no está documentado en la información disponible; como modelo de difusión entrenado con datos web, cabe esperar sesgos de representación no evaluados aquí.
- Riesgo de alucinación visual: no hay métricas publicadas de fidelidad prompt-imagen más allá de la reproducción de la galería.
- Idiomas: solo se muestra inglés en los ejemplos; no se declara soporte multilingüe.
- Licencia: Apache-2.0 para los pesos P-JiT 21K, Qwen3.5-4B, la conversión y el runner, por lo que el uso comercial está permitido; conviene revisar igualmente las condiciones del repositorio base y de Qwen3.5-4B.
- El repositorio tiene un número de descargas muy bajo (16) y 0 likes, por lo que la validación comunitaria de esta conversión es escasa.
- Dependencia de Apple Silicon y de MLX: no es portable a otros backends sin volver al modelo base en PyTorch.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/P-JiT-21K-MLX-8bit
- Modelo base: https://huggingface.co/Linum-AI/pjit-21k
- Runner pjit-mlx: https://github.com/felix-ab/pjit-mlx
- Detalles de exactitud del runner: https://github.com/felix-ab/pjit-mlx#exactness
- Notas de campo de Linum sobre P-JiT 21K: https://www.linum.ai/field-notes/pjit-21k
