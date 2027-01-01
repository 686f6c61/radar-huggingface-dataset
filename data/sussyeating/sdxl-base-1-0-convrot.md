# SUSSYEATING/SDXL-Base-1.0-ConvRot

## Resumen

SDXL Base 1.0 ConvRot es una familia de checkpoints cuantizados en un único archivo del modelo de difusión text-to-image `stabilityai/stable-diffusion-xl-base-1.0` de Stability AI, publicada por el usuario SUSSYEATING en Hugging Face. El autor ofrece tres niveles de cuantización (INT8, INT6 y INT4) mediante el esquema propietario ConvRot, que reduce el peso de los archivos desde los 6,94 GB del FP16 original hasta 3,77 GB (-45,6 %) en el tier INT4.

El objetivo del proyecto es ejecutar SDXL Base en ComfyUI con kernels nativos de `comfy-kitchen` sin necesitar nodos adicionales ni flujos de trabajo modificados: los checkpoints se cargan directamente desde el nodo estándar `Load Checkpoint` de ComfyUI (versión ≥ v0.45.0). Las capas Conv2d, los text encoders CLIP y el VAE se mantienen en FP16, y solo las capas lineales del UNet se cuantizan.

Es relevante ahora para desarrolladores y artistas técnicos que quieren desplegar SDXL en GPUs con menos VRAM o con requisitos de almacenamiento y ancho de banda más estrictos, manteniendo una fidelidad visual medible frente al modelo original: el tier INT8 reporta SSIM medio de 0,95612 y PSNR medio de 33,28 dB frente al FP16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet + doble text encoder CLIP + VAE (modelo de difusión latente, cuantización ConvRot sobre el UNet; Conv2d, CLIP y VAE en FP16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; resolución nativa 1024x1024) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); capas lineales pequeñas sin soporte w6a8/w4a8 permanecen en INT8 |
| Idiomas soportados | no disponible (prompts en texto libre; no se declara lista de idiomas) |
| Licencia | CreativeML Open RAIL++-M (derivados de Stability AI) |
| Formato de pesos | safetensors de archivo único (`diffusion-single-file`) |

Detalle de checkpoints:

| Tier | Archivo | Tamano | Reduccion vs FP16 (6,94 GB) | Formato |
|---|---|---|---|---|
| INT8 ConvRot | `sdxl-base-1.0-int8-convrot.safetensors` | 4,72 GB | -32,0 % | `int8_tensorwise` |
| INT6 ConvRot | `sdxl-base-1.0-int6-convrot.safetensors` | 4,31 GB | -37,8 % | `w6a8_int8` |
| INT4 ConvRot | `sdxl-base-1.0-int4-convrot.safetensors` | 3,77 GB | -45,6 % | `asym_w4a8_int8` |

## Arquitectura y entrenamiento

SDXL Base 1.0 es un modelo de difusión latente text-to-image con arquitectura UNet, un par de text encoders CLIP y un VAE que codifica y decodifica las imágenes en el espacio latente. ConvRot actúa solo sobre las capas lineales del UNet, cuantizando pesos a 8, 6 o 4 bits según el tier, mientras mantiene las convoluciones Conv2d, los CLIP y el VAE en FP16. Los kernels de `comfy-kitchen` ejecutan las operaciones cuantizadas de forma nativa en ComfyUI a partir de la versión v0.45.0.

El autor no documenta en la model card datos de entrenamiento (número de tokens, composición del dataset, técnicas de RLHF/DPO) ni el proceso de calibración de ConvRot (tamaño de dataset de calibración, número de pasos, método exacto de rotación/transformación). Tampoco indica si hubo entrenamiento adicional o ajuste fino más allá de la cuantización post-entrenamiento del checkpoint base. Toda esta información figura como no disponible.

Las evaluaciones publicadas se realizaron con 8 prompts a 1024x1024 durante 50 pasos (`normal`), comparando cada tier contra el FP16 de referencia (`sd_xl_base_1.0.safetensors`) y contra una referencia BF16.

## Capacidades

- Generación text-to-image con SDXL Base 1.0 a resolución 1024x1024, con prompts en texto libre y negativo opcional.
- Compatible con flujos de trabajo estándar de SDXL en ComfyUI (incluye workflow JSON de ejemplo de text-to-image en el repositorio).
- Carga directa con el nodo `Load Checkpoint` de ComfyUI (≥ v0.45.0) mediante kernels `comfy-kitchen`; no requiere nodos custom ni extensiones.
- Ejecutable en GPUs con CUDA; el repositorio indica esta dependencia para los kernels cuantizados.
- Tres niveles de compromiso tamaño/calidad seleccionables (INT8, INT6, INT4), permitiendo intercambiar fidelidad frente a huella de memoria y almacenamiento.
- Compatible como tier base con el resto del ecosistema SDXL (p. ej. el autor publica también variantes ConvRot de SDXL Refiner y SDXL Lightning bajo la misma licencia).
- No se declaran capacidades de visión, audio, tool calling ni agentes: es exclusivamente un modelo de generación de imagen.
- Modo "thinking" u otras capacidades conversacionales: no aplica.

## Casos de uso

- Despliegue de SDXL en ComfyUI con VRAM limitada: en el tier INT4 el checkpoint ocupa 3,77 GB frente a 6,94 GB en FP16, lo que permite cargar el modelo en GPUs consumer de 8-12 GB junto con los CLIP y el VAE en FP16 sin recurrir a offloading adicional.
- Servicios de generación de imagen en producción con presupuesto de almacenamiento ajustado: los archivos INT8 (4,72 GB) o INT6 (4,31 GB) reducen el tamaño del artefacto en un 32-38 % respecto al FP16, lo que abarata el despliegue en infraestructuras con múltiples réplicas.
- Investigación en cuantización de modelos de difusión: los informes JSON de métricas por tier (cosine, SSIM, PSNR, tiempo por imagen) permiten reproducir y comparar el impacto de INT8/INT6/INT4 sobre SDXL sin reentrenar.
- Pipelines de generación de assets gráficos en lote (ilustraciones, fondos, mockups) integrados en ComfyUI: el modelo se inserta con el nodo estándar `Load Checkpoint` y se reutilizan los workflows SDXL existentes sin modificar la grafo.
- Bases para fine-tuning o adapters (LoRA): al ser un checkpoint derivado de SDXL Base 1.0 con el mismo contrato de fichero safetensors, se puede usar como punto de partida de pipelines que ya consumen checkpoints de archivo único en ComfyUI, siempre respetando las restricciones de la Open RAIL++-M.
- Evaluación comparativa de infraestructuras: la tabla de tiempos por imagen del autor (FP16 2,92 s, INT8 4,76 s, INT6 5,32 s, INT4 5,40 s en una RTX PRO 6000 Blackwell de 96 GB) sirve para decidir si el ahorro de memoria compensa la penalización de latencia en un entorno concreto.
- Prototipado rápido en estaciones de trabajo con GPU consumer: al eliminar dependencias de nodos custom y usar kernels nativos de ComfyUI, el setup se reduce a copiar el safetensors en `ComfyUI/models/checkpoints/`.

## Benchmarks y rendimiento

Evaluación del autor sobre RTX PRO 6000 Blackwell de 96 GB, 8 prompts x 1024x1024, 50 pasos, modo `normal`, comparada contra FP16 sin cuantizar (`sd_xl_base_1.0.safetensors`):

| Tier | Cosine Mean / Min | SSIM Mean / Min | PSNR Mean / Min | Warm Time/Img |
|---|---|---|---|---|
| FP16 Baseline | ref | ref | ref | 2,92 s |
| BF16 Reference | 0,99186 / 0,96847 | 0,94269 / 0,85051 | 32,20 / 26,31 dB | 2,90 s |
| INT8 ConvRot | 0,99459 / 0,98156 | 0,95612 / 0,89355 | 33,28 / 27,24 dB | 4,76 s |
| INT6 ConvRot | 0,99381 / 0,98645 | 0,95011 / 0,91579 | 32,19 / 28,54 dB | 5,32 s |
| INT4 ConvRot | 0,97411 / 0,96053 | 0,87257 / 0,82174 | 26,18 / 22,86 dB | 5,40 s |

Observaciones directamente derivadas de la tabla: INT8 y INT6 superan al BF16 de referencia en SSIM y PSNR medios (SSIM 0,95612 y 0,95011 frente a 0,94269), mientras que INT4 cae notablemente (SSIM 0,87257, PSNR 26,18 dB). El coste en latencia del esquema ConvRot es apreciable: entre 1,6x y 1,85x el tiempo por imagen del FP16 en el hardware medido (4,76-5,40 s frente a 2,92 s).

No se han publicado en la información disponible resultados de benchmarks estándar (FID, CLIP Score, MMLU, HumanEval u otros) para estos checkpoints. La model card solo incluye comparativas visuales de 4 prompts y las métricas de reconstrucción de la tabla anterior.

## Requisitos de hardware

- VRAM estimada: el repositorio no publica cifras de VRAM. Como referencia práctica, el tamaño del checkpoint es de 4,72 GB (INT8), 4,31 GB (INT6) y 3,77 GB (INT4), más CLIP y VAE en FP16, lo que deja el pico de memoria por debajo del FP16 de 6,94 GB, aunque no hay medición oficial de VRAM pico.
- GPU recomendadas: el fabricante del benchmark empleó una RTX PRO 6000 Blackwell de 96 GB (tiempos de 4,76-5,40 s/imagen). El requisito funcional declarado es una GPU CUDA que soporte `comfy-kitchen`.
- GPU consumer: por tamaño de archivo, los tiers INT8/INT6/INT4 son plausibles en GPUs de 8-12 GB en ComfyUI, pero el autor no lista modelos concretos ni confirma que quepa en cada tarjeta. Modelos consumer como RTX 4070 (12 GB) o RTX 4080/4090 (16-24 GB) son los candidatos naturales; no hay confirmación oficial en la información disponible.
- Opciones de despliegue: ComfyUI ≥ v0.45.0 con kernels `comfy-kitchen` (nativo, sin nodos custom) es el flujo documentado. No se documenta soporte para vLLM, llama.cpp, TGI, Ollama ni diffusers: son modelos de difusión, no de lenguaje.
- Latencia/throughput: 2,92 s/imagen (FP16), 4,76 s (INT8), 5,32 s (INT6), 5,40 s (INT4) en RTX PRO 6000 Blackwell, medición "warm" sobre 8 prompts a 1024x1024 con 50 pasos.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL Base 1.0 FP16 (`stabilityai/stable-diffusion-xl-base-1.0`) | 6,94 GB | 1024x1024 | Referencia (base del benchmark) | CreativeML Open RAIL++-M | Hugging Face |
| SDXL Base 1.0 ConvRot INT8 (este repo) | 4,72 GB | 1024x1024 | SSIM 0,95612 / PSNR 33,28 dB / 4,76 s | CreativeML Open RAIL++-M | Hugging Face |
| SDXL Base 1.0 ConvRot INT6 (este repo) | 4,31 GB | 1024x1024 | SSIM 0,95011 / PSNR 32,19 dB / 5,32 s | CreativeML Open RAIL++-M | Hugging Face |
| SDXL Base 1.0 ConvRot INT4 (este repo) | 3,77 GB | 1024x1024 | SSIM 0,87257 / PSNR 26,18 dB / 5,40 s | CreativeML Open RAIL++-M | Hugging Face |
| SDXL Refiner 1.0 ConvRot (`SUSSYEATING/SDXL-Refiner-1.0-ConvRot`) | no disponible | 1024x1024 | no disponible | Open RAIL++-M | Hugging Face |
| SDXL Lightning ConvRot (`SUSSYEATING/SDXL-Lightning-ConvRot`) | no disponible | 1024x1024 | no disponible | Open RAIL++-M | Hugging Face |

La información disponible no incluye datos de cuantizaciones alternativas de SDXL (GGUF, fp8 u otras) con los que hacer una comparación cuantitativa; por tanto, la tabla se limita al modelo base y a los derivados del mismo autor. Tampoco se reportan métricas FID/CLIP que permitan comparar con otros modelos de difusión como SD 1.5 o SDXL Turbo.

## Limitaciones y advertencias

- Sesgos: al heredar el checkpoint base SDXL 1.0, el modelo arrastra los sesgos conocidos de su dataset de entrenamiento (no documentados en la model card). La cuantización ConvRot no corrige ni modifica este sesgo.
- Riesgo de alucinación visual y deriva: las métricas publicadas muestran degradación notable en INT4 (SSIM 0,87257, PSNR 26,18 dB), muy por debajo de INT8/INT6. Se recomienda no usar INT4 en producción cuando la fidelidad al modelo original sea crítica.
- Coste de latencia: ConvRot es más lento que el FP16 original (4,76-5,40 s frente a 2,92 s/imagen en la RTX PRO 6000 Blackwell), pese a la reducción de tamaño. No se han publicado mediciones de throughput con batch >1 ni en otras GPUs.
- Requisitos de ComfyUI: se exige ComfyUI ≥ v0.45.0 con soporte de `comfy-kitchen` y GPU CUDA; no hay soporte documentado para otras plataformas (CPU, Apple Silicon/MPS) ni para pipelines fuera de ComfyUI.
- Licencia Open RAIL++-M: uso comercial permitido sujeto a las Use-Based Restrictions; cualquier redistribución debe pasar también `LICENSE.md` y `NOTICE`. Hay restricciones específicas de uso (no se permite, entre otros, vigilancia biométrica ni uso policial según el texto estándar de RAIL++-M).
- Idioma y prompts: no se declara lista de idiomas soportados; la calidad con prompts en castellano no está evaluada en la model card.
- Documentación incompleta: no hay información sobre datos de calibración, número de parámetros, tokens de entrenamiento ni resultados de benchmarks estándar (FID, CLIP Score), lo que limita la reproducibilidad de la comparativa más allá de las métricas de reconstrucción.
- Trazabilidad: el autor publica tres checkpoints de SDXL en tres repositorios distintos (Base, Refiner, Lightning); conviene verificar la procedencia y fijar versiones al desplegar.
- Reputación del repositorio: el autor tiene 0 "likes" y 321 descargas en el momento de la información, y no aparece afiliado a Stability AI. No existe revisión independiente de las métricas más allá de los JSON del propio repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Repositorio hermano (Refiner): https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot
- Repositorio hermano (Lightning): https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot
- Licencia: ./LICENSE.md (Open RAIL++-M, Copyright © 2023 Stability AI)
- Avisos de atribución: ./NOTICE
- Informes de métricas (INT8/INT6/INT4): ./metrics/sdxl_base_int8.json, ./metrics/sdxl_base_int6.json, ./metrics/sdxl_base_int4.json
- Workflow ComfyUI de ejemplo: ./workflows/sdxl_base_1_0_t2i.json y ./workflows/sdxl_base_1_0_t2i.png
- Comparativas visuales: ./comparisons/base_p0_s42_4way.png, base_p2_s42_4way.png, base_p5_s42_4way.png, base_p6_s42_4way.png
