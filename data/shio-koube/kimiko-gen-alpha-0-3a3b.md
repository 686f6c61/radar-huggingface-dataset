# Shio-Koube/Kimiko-gen-alpha-0.3A3B

## Resumen

Kimiko-gen-alpha-0.3A3B es un modelo de generación de imágenes texto-a-imagen desarrollado por Shio-Koube, basado en una arquitectura Mixture-of-Experts Flow-Matching DiT construida sobre el framework HDM (en la variante `hdm-latent-moe`). Cuenta con 2.898.575.488 parámetros totales y 350,5 millones activos por token, y emplea el VAE de 128 canales de FLUX.2 (`p=1`), un stem espacial TinyResCNN y condicionamiento textual multi-escala de 3 capas derivado de Qwen3-0.6B con `max_txt_len=256`.

El modelo está orientado a la generación de ilustración de estilo anime en resolución nativa de 512 px, con capacidad declarada de escalado a 1024x1024 mediante atención dispersa, TeaCache e inferencia cuantizada en INT8. Su relevancia actual reside en que demuestra una arquitectura MoE esparsa aplicada a difusión que reduce drásticamente el coste de inferencia (la variante INT8 con megakernel ocupa unos 3,3 GB de VRAM en una RTX 3050 de 8 GB, y el modo CPU oneDNN unos 2,9 GB de RAM), lo que la sitúa al alcance de hardware de consumo.

Se trata de una versión alpha (step 232.950 de entrenamiento) publicada bajo licencia Apache 2.0, con 58 descargas y 2 likes en el Hub en el momento de redactar esta ficha. El repositorio ocupa 11,7 GB y los pesos se distribuyen en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts Flow-Matching DiT (LatentMoE-HDM), con VAE FLUX.2 de 128 canales (`p=1`), stem espacial TinyResCNN y texto condicionante Qwen3-0.6B de 3 capas multi-escala |
| Parámetros totales | 2.898.575.488 (2,90B) |
| Parámetros activos | 350,5M |
| Longitud de contexto | `max_txt_len=256` tokens de texto condicionante |
| Tipos de cuantización | BF16 (estándar), INT8 (megakernel MoE, modo CPU oneDNN Expert-Parallel) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Resolución de entrenamiento | 256 px (220.140 steps) y 512 px (12.810 steps); escalado a 1024x1024 vía atención dispersa y TeaCache |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo es un DiT (Diffusion Transformer) de flow-matching con capas MoE (LatentMoE) sobre el framework HDM. La canalización de la imagen latente emplea el VAE de 128 canales de FLUX.2 con factor de parcheo `p=1`, un stem espacial TinyResCNN y condicionamiento textual multi-escala de 3 capas basado en Qwen3-0.6B con ventana de 256 tokens. El MoE reduce el cómputo por paso de 2,90B a 350,5M parámetros activos, lo que explica el coste de inferencia contenido para su tamaño total.

El entrenamiento se realizó en dos fases: 220.140 steps a 256 px (99,3B tokens) y 12.810 steps a 512 px sobre `nyanko-devs/danbooru2026` en flujo continuo (13,2B tokens), sumando 112,5B tokens visuales en total, equivalentes a 38,8 TPP brutos o 321 TPP activos. El checkpoint publicado corresponde al paso 232.950. El entrenamiento se limita a datos de Danbooru (estética anime), sin mezcla multimodales declarada.

Innovaciones técnicas destacables incluyen el megakernel MoE en Triton (disponible en la rama `hdm-latent-moe` del repositorio nruaif/HDM), la atención 2D block-sparse con pooling global, y el uso de TeaCache para reducir el número de evaluaciones del DiT en resoluciones altas.

## Capacidades

- Generación de imágenes texto-a-imagen de estilo anime/ilustración a 512 px nativa, con escalado experimental a 1024x1024.
- Condicionamiento textual mediante Qwen3-0.6B en 3 capas multi-escala, con prompts al estilo Danbooru (tags como `year 2025, newest, masterpiece, best quality, 1girl...`).
- Muestreo por flow-matching con diferente número de pasos (se mencionan 24 Euler steps en los benchmarks y 20 pasos en la configuración CPU).
- Inferencia cuantizada en INT8 con megakernel MoE y offload secuencial para GPUs de 8 GB.
- Modo CPU con oneDNN Expert-Parallel e hilos configurables.
- Atención 2D block-sparse/pooled-global y TeaCache para mitigar coste en altas resoluciones.
- Soporte de CFG por intervalos (`--cfg_interval 0.15,0.85`).
- No se declara soporte de tool calling, agentes, visión de entrada, audio ni multi-turno conversacional (no aplica a un modelo text-to-image).

## Casos de uso

- Generación de ilustraciones anime para pipelines de contenido: el modelo acepta prompts basados en etiquetas Danbooru y produce imágenes a 512 px, adecuado para creadores que generan ilustraciones repetitivas con hardware de consumo.
- Producción editorial y portadas: usando el escalado a 1024x1024 con atención dispersa y TeaCache, puede generar portadas o piezas editoriales con coste de memoria inferior a 4 GB en GPU consumer.
- Prototipado de personajes y variaciones: el condicionamiento multi-escala de Qwen3-0.6B permite controlar atributos finos (color de pelo, ojos, pose) con prompts densos en etiquetas para generar variantes de un mismo personaje.
- Investigación sobre MoE en difusión: el modelo expone pesos y kernels Triton, útil para experimentar con enrutado MoE, atención dispersa y TeaCache sobre una arquitectura DiT reproducible.
- Inferencia en entornos sin GPU: el modo CPU oneDNN Expert-Parallel permite generar imágenes en máquinas con unos 2,9 GB de RAM, útil para prototipos en entornos sin acceleradores.
- Integración en notebooks o demos web ligeras: al ocupar el repo 11,7 GB y disponer de un script `infer.py` con flags de cuantización y bajo consumo de VRAM, sirve para demos educativas o herramientas personales autohospedadas.
- Evaluación comparativa de calidad visual en investigación de flow-matching: los benchmarks held-out con DINOv2-Large permiten reproducir métricas (KDD, FDD, PairedCos) frente a checkpoints oficiales de HDM-xut-340M-512px.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden a evaluación held-out sobre raw pixels del conjunto `Shio-Koube/new-dan`, usando DINOv2-Large y 24 pasos Euler:

| Modelo / checkpoint | Resolución | N | KDD (↓) | FDD (↓) | PairedCos (↑) |
|---|---|---:|---:|---:|---:|
| Kimiko-gen-alpha (step 229.310, 512 px, shift=3.0) | 512→256 px | 10.000 | 0,2472 ± 0,0199 | 76,29 | 0,7206 |
| Kimiko-gen-alpha (step 215.340, 256 px) | 256 px | 10.000 | 0,2891 ± 0,0181 | 86,01 | 0,7111 |
| HDM-xut-340M-512px oficial (CFG=3.0) | 512→256 px | 5.000 | 0,5124 ± 0,0315 | 191,22 | 0,6545 |

No se publican resultados de benchmarks estándar tipo FID, CLIPScore, MMLU o HumanEval en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 completo requiere entorno a los 6 GB de VRAM solo para pesos (2,90B × 2 bytes), más activaciones y VAE; el modo INT8 con megakernel MoE ocupa unos 3,3 GB de VRAM según la model card.
- GPU recomendadas: A100, H100 o RTX 4090 para BF16 a 512 px y 1024 px sin compromisos; RTX 3050 de 8 GB validada explícitamente en modo INT8 con offload secuencial.
- Configuración consumer: cabe en GPUs de 8 GB (RTX 3050, RTX 3060 Ti, RTX 4060) usando INT8 y `--low_vram`; a 1024x1024 requiere añadir atención dispersa y TeaCache (`--cache_thresh 0.12`).
- CPU: opción viable con oneDNN Expert-Parallel INT8, unos 2,9 GB de RAM y `--cpu_threads 12`, 20 pasos, CFG en intervalos 0,15-0,85 y TeaCache.
- Despliegue: script `infer.py` propio del repositorio (PyTorch + diffusers + transformers + safetensors); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no aplican directamente a un text-to-image DiT).
- Latencia y throughput: no disponibles en la información proporcionada; solo se conocen los 24 pasos Euler empleados en benchmarks y los 20 pasos usados en la configuración CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto textual | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimiko-gen-alpha-0.3A3B | 2,90B totales / 350,5M activos (MoE) | 256 tokens (Qwen3-0.6B) | 512 nativa, 1024 vía sparse/TeaCache | Apache 2.0 | Hugging Face (58 descargas) |
| HDM-xut-340M-512px oficial | 340M | no disponible | 512 px | no disponible | Referenciado en la model card |
| FLUX.2 VAE (componente) | no aplicable (VAE) | no aplicable | no disponible | no disponible en la información | Empleado como VAE |
| Qwen3-0.6B (componente condicionante) | 0,6B | 256 tokens (`max_txt_len`) | texto | no disponible en la información | Empleado como text encoder |

No se dispone de datos comparativos frente a otros modelos de generación anime (por ejemplo, Stable Diffusion anime checkpoints o modelos tipo Pony) en la información proporcionada, por lo que esa comparación queda como no disponible.

## Limitaciones y advertencias

- Se trata de una versión alpha (step 232.950) con solo 58 descargas y 2 likes; no hay evidencia de estabilidad o calidad en producción.
- Orientado exclusivamente a estética anime; los prompts de otros dominios (fotografía realista, ilustración occidental) probablemente degraden la calidad sin que exista evaluación publicada.
- Sesgos conocidos: al entrenar sobre Danbooru 2026, el modelo hereda los sesgos y estéticas de esa fuente, incluyendo posibles contenidos no aptos si el filtrado del dataset no es estricto; el dataset no documenta filtrado en la información disponible.
- No hay información sobre idiomas soportados ni sobre robustez en prompts en castellano; el condicionamiento textual es Qwen3-0.6B entrenado mayoritariamente en inglés, por lo que se recomienda usar prompts en inglés al estilo Danbooru.
- Riesgo de alucinación: en modelos de difusión el equivalente es la deriva compositiva o artefactos anatómicos; no se han publicado métricas de fidelidad tipo CLIPScore.
- Licencia Apache 2.0 permite uso comercial, pero no hay indicación explícita sobre las restricciones heredadas de los datos de entrenamiento (Danbooru) ni del VAE FLUX.2, que puede tener términos propios no recogidos en la información disponible.
- El escalado a 1024x1024 se documenta como modo experimental con atención dispersa y TeaCache, sin validación de benchmarks publicada a esa resolución.
- La inferencia en CPU no dispone de cifras de latencia publicadas.
- La librería de inferencia es un script propio (`infer.py`) y kernels Triton en una rama no principal (`hdm-latent-moe`); puede requerir cambios de compatibilidad con versiones de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shio-Koube/Kimiko-gen-alpha-0.3A3B
- Código y kernels Triton (rama `hdm-latent-moe`): https://github.com/nruaif/HDM/tree/hdm-latent-moe
- Dataset de entrenamiento citado: `nyanko-devs/danbooru2026` (en Hugging Face, sin URL directa en la información)
- Conjunto de evaluación held-out: `Shio-Koube/new-dan` (en Hugging Face, sin URL directa en la información)
