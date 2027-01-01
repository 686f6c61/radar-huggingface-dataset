# TonyZhan/AlphaRAE-Reconstruction

## Resumen

AlphaRAE-Reconstruction es un modelo de reconstrucción de imágenes (pipeline `image-to-image`) desarrollado por TonyZhan, derivado mediante fine-tuning del modelo base `nyu-visionx/RAEv2-models`. Resuelve un problema concreto: reconstruir tanto imágenes RGB opacas como capas RGBA con transparencia utilizando el mismo modelo, algo poco habitual en autoencoders orientados a color. La versión recomendada es K23 General a resolución 256 × 256, con PSNR medio de 37,48 dB en AIM-500 y 41,53 dB en el conjunto de desarrollo Dev793.

El modelo se basa en un encoder DINOv3-L/16 congelado del que agrega 7 o 23 capas intermedias (variantes K7 y K23), combinado con un decoder compartido con dos caminos de bajo rango que aprenden mezclas separadas para color y opacidad. Los checkpoints se distribuyen en safetensors y el repositorio ocupa 7,9 GB. Es relevante ahora porque la reconstrucción fiel de capas con canal alfa es un cuello de botella en pipelines de generación y edición de imágenes con transparencia, y este modelo lo aborda sin un decoder específico para alfa. El modelo fue publicado el 31 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder con encoder DINOv3-L/16 congelado, agregación de capas intermedias (K7/K23), decoder compartido con dos caminos de bajo rango |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, entrada 256 × 256) |
| Tipos de cuantizacion | No disponible como cuantización formal; inferencia en BF16 mixed precision con latente en FP16 |
| Idiomas soportados | No disponible (modelo de imagen, sin modalidad de texto) |
| Licencia | `alpharae-raev2-and-dinov3` (licencia "other", ver LICENSE.md) |
| Formato de pesos | Safetensors (v2) y un checkpoint `.pt` para la versión V1 K7 |

## Arquitectura y entrenamiento

AlphaRAE-Reconstruction agrega siete (K7) o veintitrés (K23) capas intermedias del mismo encoder DINOv3-L/16 congelado. Cada variante aprende mezclas separadas para color y opacidad, y ambas comparten un decoder con dos caminos de bajo rango que mantiene 1.024 canales por parche. Los checkpoints Full-M (todos los de la tabla de la model card) incluyen los pesos de capas aprendidos, la fusión Full-M y los adaptadores del decoder; los componentes congelados de RAEv2 se identifican mediante un manifiesto con sumas SHA-256 y se descargan automáticamente por CLI.

Las variantes "ImageNet" y "General" difieren en la inicialización RGB original de RAEv2. Todos los checkpoints Full-M de la tabla se tomaron en el paso EMA 10.800. La versión anterior V1 (checkpoint `codec_k7.pt`) corresponde a un entrenamiento completo de 50.000 pasos e incluye el encoder DINOv3 congelado, el decoder entrenado y los módulos de reconstrucción originales. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, dado que no hay componente de lenguaje.

## Capacidades

- Reconstrucción de imágenes RGB opacas a resolución 256 × 256.
- Reconstrucción de capas RGBA con canal alfa, con el mismo modelo.
- Mezclas separadas aprendidas para color y opacidad.
- Agregación de capas intermedias de DINOv3-L/16 (K7 y K23), lo que permite elegir entre modelos más ligeros y de mayor fidelidad.
- Inferencia en BF16 mixed precision con latente en FP16.
- Pipeline `image-to-image` en Hugging Face con librería PyTorch.
- No consta soporte de tool calling, agentes, capacidades multilingües ni modalidades de texto o audio.

## Casos de uso

- Generación de imágenes con transparencia: el modelo reconstruye capas RGBA fielmente y actúa como decoder de un pipeline text-to-RGBA (la variante K7 General es el decoder de AlphaRAE-Text-to-RGBA).
- Edición de assets de diseño: reconstrucción de logotipos, sprites y capas de composición manteniendo el canal alfa sin post-procesado específico.
- Compresión de embeddings visuales: almacenar latentes en FP16 y reconstruir con PSNR superior a 37 dB en AIM-500 con K23 General.
- Investigación en autoencoders visuales: comparación directa entre K7 y K23 y entre inicialización ImageNet y General para estudiar el efecto de la agregación de capas.
- Pipelines de segmentación con transparencia: reconstrucción de máscaras RGBA derivadas de segmentación para visualización o composición posterior.
- Generación de datasets sintéticos: uso del decoder para materializar latentes DINOv3 en imágenes reconstruidas de 256 × 256 con control de opacidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (PSNR medio en dB por imagen completa sobre nueve compuestos JPEG; paso EMA 10.800):

| Modelo | Tamaño | AIM-500 PSNR ↑ | Alpha Test 402 PSNR ↑ | Dev793 PSNR ↑ |
|---|---:|---:|---:|---:|
| k7-imagenet-256 | 256 | 29,50 | 29,43 | 34,34 |
| k7-general-256 | 256 | 30,42 | 30,29 | 35,37 |
| k23-imagenet-256 | 256 | 36,62 | 36,67 | 40,64 |
| k23-general-256 | 256 | 37,48 | 37,58 | 41,53 |

AIM-500 y Alpha Test 402 son benchmarks públicos; Dev793 es un conjunto de desarrollo propio. No se han publicado resultados de benchmarks adicionales (por ejemplo, FID, LPIPS o SSIM) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio completo: 7,9 GB (incluye checkpoints y componentes congelados de RAEv2).
- La model card indica inferencia en BF16 mixed precision con latente en FP16; no se especifica VRAM estimada.
- Resolución de entrada fija de 256 × 256, lo que reduce el coste frente a modelos de imagen de alta resolución.
- GPU recomendadas: no disponible. Al tratarse de un modelo con encoder DINOv3-L/16, se espera que quepa en GPUs de consumo modernas, pero no se detalla cuáles.
- Opciones de despliegue: el autor proporciona una CLI instalable (`python -m alpharae.v2 reconstruct`) y scripts de la versión V1 (`scripts.infer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (poco aplicables a un autoencoder de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / resolución | PSNR AIM-500 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| AlphaRAE k23-general-256 | Autoencoder RGB/RGBA | 256 × 256 | 37,48 | Other (`alpharae-raev2-and-dinov3`) | Hugging Face + GitHub |
| AlphaRAE k7-general-256 | Autoencoder RGB/RGBA | 256 × 256 | 30,42 | Other | Hugging Face + GitHub |
| RAEv2 (nyu-visionx) | Autoencoder RGB (modelo base) | No disponible | No disponible | No disponible | Hugging Face (`nyu-visionx/RAEv2-models`) |
| AlphaRAE-Text-to-RGBA | Generación texto a RGBA | No disponible | No disponible | No disponible | Hugging Face (mismo autor) |

El principal punto de comparación es el propio modelo base RAEv2 y las variantes K7 frente a K23; los datos disponibles no permiten comparar frente a otros autoencoders de la misma categoría.

## Limitaciones y advertencias

- La licencia `alpharae-raev2-and-dinov3` es "other" y combina condiciones de RAEv2 y DINOv3; antes de un uso comercial es necesario revisar `LICENSE.md` y las licencias upstream.
- El modelo opera únicamente a 256 × 256; imágenes de mayor resolución requieren redimensionado o pipelines externos.
- No hay datos publicados sobre sesgos, alucinación o comportamiento fuera del dominio de los conjuntos de evaluación.
- Al depender de componentes congelados de RAEv2 descargados automáticamente, el despliegue en entornos aislados requiere precachear y verificar los SHA-256 del manifiesto.
- Modelo recién publicado (0 descargas, 0 likes); la validación por la comunidad es aún inexistente.
- Al ser un autoencoder de imagen, no es una herramienta de generación autónoma: la calidad final depende de la distribución de los latentes de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/TonyZhan/AlphaRAE-Reconstruction
- Repositorio GitHub: https://github.com/TonyZhan10/AlphaRAE
- Modelo base RAEv2: https://huggingface.co/nyu-visionx/RAEv2-models
- Modelo relacionado (text-to-RGBA): https://huggingface.co/TonyZhan/AlphaRAE-Text-to-RGBA
- Manifest de componentes y checksums: `v2/manifest.json` dentro del repositorio de Hugging Face
- Notas de licencia: `LICENSE.md` dentro del repositorio de Hugging Face
