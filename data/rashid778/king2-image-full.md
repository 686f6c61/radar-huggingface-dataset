# RASHID778/king2-image-full

## Resumen

KING2-IMAGE-FULL es un checkpoint completo de Stable Diffusion XL (SDXL) publicado por el usuario RASHID778 en Hugging Face. Se trata de un modelo de generación de imágenes texto-a-imagen obtenido al fusionar (merge) una LoRA denominada "King2" dentro de los pesos del UNet de SDXL Base 1.0, con un factor de escala de 1.0. El resultado es un pipeline autónomo que no requiere cargar ningún adaptador LoRA externo en tiempo de inferencia.

El modelo resuelve un problema práctico de despliegue: en lugar de distribuir una LoRA separada que debe combinarse con el modelo base en cada carga, el autor entrega un único repositorio de 25,7 GB con todos los componentes en fp16 y formato safetensors (UNet, dos text encoders y VAE). La arquitectura subyacente es la de SDXL: un UNet de difusión con atención cruzada sobre dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG), más un VAE para decodificar latentes a píxeles.

Es relevante para quienes necesitan reproducir un estilo visual concreto sin gestionar capas adicionales, y para pipelines que exigen checkpoints autocontenidos. La licencia es OpenRAIL++ (CreativeML OpenRAIL-M), heredada del modelo base de Stability AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (UNet de difusion + doble text encoder CLIP + VAE) |
| Parametros totales | no disponible (repo de 25,7 GB; UNet fp16 de 5,14 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; sin ventana de contexto textual) |
| Tipos de cuantizacion | fp16 (pesos publicados); no se documentan otras variantes |
| Idiomas soportados | en, ar (segun tags y model card) |
| Licencia | openrail++ (CreativeML OpenRAIL-M, heredada de SDXL Base 1.0) |
| Formato de pesos | safetensors (fp16) |

## Arquitectura y entrenamiento

El modelo es un checkpoint SDXL completo. El UNet contiene 1.680 claves, todas ellas fusionadas con la LoRA King2, sin capas `base_layer` residuales ni archivos LoRA externos. Los text encoders (0,25 GB y 1,39 GB) y el VAE (0,33 GB) se distribuyen en fp16-safe, empleando el VAE `sdxl-vae-fp16-fix` de @madebyollin para evitar artefactos numéricos en precisión media.

No se documenta el proceso de entrenamiento de la LoRA original (número de pasos, tokens, composición del dataset `RASHID778/king2-image-dataset`, ni si hubo regularización). La operación descrita es exclusivamente de fusión: la LoRA se integra en los pesos del UNet a escala 1.0. No hay información sobre RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de difusión.

## Capacidades

- Generación de imágenes texto-a-imagen con estética "King2" integrada en los pesos.
- Soporte de prompts en inglés y árabe (escenas descritas en árabe funcionan; el texto renderizado dentro de la imagen no).
- Control mediante negative prompt (el autor recomienda `blurry, low quality, distorted, ugly, bad anatomy, watermark, text, signature`).
- Parámetros de inferencia configurables: `num_inference_steps` (28 en los ejemplos), `guidance_scale` (7.5), resolución 512–768 px.
- Compatible con `DiffusionPipeline` de diffusers y con `enable_attention_slicing()` / `enable_model_cpu_offload()` para GPUs con poca VRAM.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo.

## Casos de uso

- Generación de arte conceptual con estilo propio: el modelo produce imágenes con la estética King2 sin necesidad de cargar una LoRA aparte, útil en estudios que quieren un checkpoint reproducible y versionado.
- Prototipado rápido de ilustraciones: con 28 pasos y 768×768 se obtienen resultados en una T4, lo que permite iterar sobre prompts en entornos de GPU modestas.
- Despliegue en endpoints serverless: al ser un checkpoint autocontenido, simplifica la configuración de contenedores y evita la gestión de adaptadores externos.
- Creación de material promocional o de ambientación (palacios, escenas épicas) con prompts en inglés o árabe, aprovechando la cobertura bilingüe declarada.
- Integración en pipelines de diffusers existentes: al exponer la interfaz `StableDiffusionXLPipeline`, se puede sustituir el modelo base por este sin reescribir el código.
- Experimentación con negative prompts y escalas de guiado para controlar calidad y composición, dado que el autor documenta valores de referencia (guidance 7.5, 28 pasos).

## Benchmarks y rendimiento

El autor publica métricas de validación propias (no benchmarks estándar como FID o CLIP score) medidas en una GPU T4 con fp16:

| Metrica | EN1 | EN2 | Interpretacion |
|---|---|---|---|
| MAE fusionado vs base | 26,88 | 36,24 | Diferencia estilística clara frente a SDXL base |
| MAE fusionado vs base+LoRA | 1,73 | 1,02 | Prácticamente idéntico a la LoRA separada |
| Tiempo de carga | 96 s | — | Carga directa desde Hugging Face |
| VRAM pico | 7,05 GB | — | Cabe en T4 de 16 GB |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, evaluaciones humanas) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~7 GB para inferencia a 768×768 en fp16 (dato del autor).
- GPU recomendadas: NVIDIA T4 (16 GB) validada por el autor; A100, H100 o RTX 4090 para mayor throughput; RTX 3090/4080 también suficientes por VRAM.
- Cabe en GPUs de consumo con al menos 8 GB, aunque con atención por slicing o offload de CPU para margen.
- Opciones de despliegue: diffusers (`DiffusionPipeline`), con soporte de `enable_attention_slicing()` y `enable_model_cpu_offload()`; no se documenta compatibilidad con vLLM, llama.cpp ni Ollama (no aplicables a difusión).
- Latencia y throughput: no disponibles más allá del tiempo de carga (96 s) y la VRAM pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KING2-IMAGE-FULL | no disponible (repo 25,7 GB) | no aplica | MAE 1,02–1,73 vs LoRA equivalente | openrail++ | Hugging Face (5 descargas) |
| stabilityai/stable-diffusion-xl-base-1.0 | ~3,5 B (UNet+encoders) | no aplica | Referencia base | openrail++ | Hugging Face, ampliamente usado |
| RASHID778/king2-image (LoRA) | no disponible | no aplica | Requiere cargar junto al base | openrail++ | Hugging Face |
| Otras SDXL fine-tuned (p. ej. derivados comunitarios) | ~3,5 B | no aplica | Variable | openrail++ | Hugging Face |

La comparación con modelos de lenguaje no aplica; los alternativos naturales son otros checkpoints SDXL o la propia LoRA King2 combinada con el base.

## Limitaciones y advertencias

- Resolución: el autor indica que el rango óptimo es 512–768 px; por encima de 1024 px pueden aparecer recortes o artefactos.
- Texto árabe renderizado: el modelo hereda el comportamiento de SDXL y no genera palabras árabes legibles dentro de la imagen, aunque los prompts en árabe funcionen para describir escenas.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de SDXL, arrastra los sesgos del dataset de entrenamiento original de Stability AI.
- Alucinación visual: como todo modelo de difusión, puede producir anatomías incorrectas, texto ilegible o composiciones incoherentes, especialmente con prompts ambiguos.
- Licencia: OpenRAIL++ con restricciones de uso; las condiciones del modelo base de Stability AI siguen aplicando y deben revisarse antes de uso comercial.
- Adopción mínima: 5 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la calidad más allá de las métricas del autor.
- Mantenimiento: autor individual, sin garantías de soporte ni actualizaciones.
- Documentación incompleta: no se detallan parámetros totales, dataset de entrenamiento de la LoRA ni metodología de fusión más allá de la escala 1.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RASHID778/king2-image-full
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Licencia del modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
- LoRA King2: https://huggingface.co/RASHID778/king2-image
- Dataset: https://huggingface.co/datasets/RASHID778/king2-image-dataset
- VAE fp16-safe: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Informe de test del autor: https://huggingface.co/RASHID778/king2-image-full/blob/main/test/test_report.json
