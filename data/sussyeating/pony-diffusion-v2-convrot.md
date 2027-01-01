# SUSSYEATING/Pony-Diffusion-V2-ConvRot

## Resumen

Pony-Diffusion-V2-ConvRot es un paquete de checkpoints cuantizados en un solo archivo del modelo de difusion text-to-image AstraliteHeart/pony-diffusion-v2, publicado por el usuario SUSSYEATING. El modelo base deriva de Stable Diffusion v1.4 y esta afinado sobre Waifu-Diffusion, orientado a la generacion de imagenes de estilo anime y personajes antropomorfos (pony, anthro). La aportacion de este repositorio es la cuantizacion ConvRot en tres niveles: INT8, INT6 y INT4, manteniendo Conv2d, el codificador de texto CLIP ViT-L/14 y el VAE en FP16.

La relevancia practica reside en que reduce el peso de los pesos de 2,13 GB en FP16 a entre 1,87 GB (INT8) y 1,75 GB (INT4), lo que facilita ejecutar el modelo en GPU de consumo con 12 GB de VRAM o menos. Los archivos se cargan directamente con el nodo nativo `Load Checkpoint` de ComfyUI (version 0.45.0 o superior) mediante los kernels `comfy-kitchen`, sin nodos adicionales.

El repositorio se publico el 17 de diciembre de 2026 y acumula 324 descargas y 0 "likes". La licencia es CreativeML Open RAIL-M, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion latente (hereda Stable Diffusion v1.4 / Waifu-Diffusion); no disponible el detalle de parametros |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion text-to-image); encoder de texto CLIP ViT-L/14 |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); ConvRot; Conv2d, encoder y VAE en FP16 |
| Idiomas soportados | no disponible (prompts en texto; no se documentan idiomas) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (single-file para ComfyUI) |

Tamano de los archivos: INT8 1,87 GB (-12,5 % frente a 2,13 GB FP16), INT6 1,82 GB (-14,9 %), INT4 1,75 GB (-18,0 %). Frente a los pesos FP32 (4,27 GB), las reducciones son del -56,3 %, -57,4 % y -59,0 % respectivamente. Cada tier contiene bit-width estricto, sin capas de fallback INT8 mezcladas.

## Arquitectura y entrenamiento

El modelo base Pony Diffusion V2 es un modelo de difusion text-to-image basado en Stable Diffusion v1.4, afinado sobre Waifu-Diffusion, segun los metadatos de la licencia del autor. Este repositorio no entrena un modelo nuevo: realiza una cuantizacion ConvRot de los pesos upstream en FP32 a tres formatos enteros, manteniendo en FP16 las capas Conv2d, el encoder de texto CLIP ViT-L/14 y el VAE.

No se ha publicado informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens o imagenes utilizadas, si hubo ajustes con RLHF/DPO (en modelos de difusion no aplica del mismo modo) ni detalles del proceso ConvRot (rotacion, escalado o calibracion) mas alla de la denominacion y los formatos resultantes. Los kernels nativos que ejecutan las operaciones cuantizadas son los de `comfy-kitchen`, integrados en ComfyUI.

## Capacidades

- Generacion de texto a imagen (text-to-image) con el pipeline `text-to-image`, segun los metadatos.
- Generacion de imagen a imagen (I2I) verificada en la evaluacion del propio autor ("real-render I2I").
- Compatibilidad con resoluciones cuadradas y no cuadradas: la evaluacion incluye 6 casos T2I cuadrados, 2 T2I no cuadrados y 2 I2I; la comparativa visual incluye 768x512 y 512x768.
- Estilo visual orientado a pony y personajes antropomorfos (anthro), heredado del fine-tuning sobre Waifu-Diffusion.
- Carga nativa en ComfyUI mediante `Load Checkpoint` (ComfyUI >= v0.45.0) sin nodos externos.
- Cuantizacion de un solo archivo (single-file) con tiers seleccionables por calidad y tamano.
- Soporte de prompts de texto y parametros de muestreo estandar (la comparativa visual usa 30 pasos, sampler `euler`, scheduler `normal`).
- No disponible: tool calling, agentes, razonamiento multipaso, vision de entrada, audio u otras capacidades de texto generativo; no son propias de un modelo de difusion de este tipo.

## Casos de uso

- Generacion de ilustraciones de personajes en estudio independiente: con 1,75-1,87 GB de pesos, el modelo cabe en GPU de 8-12 GB y permite iterar rapidamente sobre variantes de un personaje en ComfyUI.
- Integracion en pipelines de ComfyUI para produccion de assets de videojuego o proyectos de arte: los archivos usan el nodo nativo `Load Checkpoint` desde ComfyUI 0.45.0, lo que simplifica automatizar tiradas por lotes con el JSON de workflow incluido.
- Prototipado en equipos con un solo consumidor (por ejemplo, RTX 5070 de 12 GB, GPU usada en la evaluacion del autor): el tier INT8 ofrece la mayor fidelidad (cosine 0,995) con un coste de tiempo caliente de 1,74 s/imagen frente a 1,68 s del FP16.
- Escenarios con restricciones de memoria en tarjetas de 8 GB: el tier INT4 reduce el peso a 1,75 GB, aunque con una caida clara de calidad (SSIM 0,828) que lo restringe a borradores o crops rapidos.
- Galerias o demos web con generacion neuronal en un unico host: el formato single-file de 1,82-1,87 GB facilita servir distintas calidades segun la carga con un cronograma de carga de checkpoints.
- Composicion con imagen de partida (I2I): la evaluacion del autor valida resultados en I2I, util para retoques o variaciones de un render existente.
- Experimentacion en investigacion sobre cuantizacion de modelos de difusion: el repositorio publica los JSON de metricas (`metrics/pony_v2_int8.json`, `int6.json`, `int4.json`) y comparativas visuales de cuatro vias, utiles como referencia reproducible.

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre una RTX 5070 de 12 GB, con 10 casos (6 T2I cuadrados, 2 T2I no cuadrados y 2 I2I), comparando contra FP16 sin cuantizar:

| Tier | Cosine Media / Min | SSIM Media / Min | PSNR Media / Min | LPIPS Media | Tiempo caliente por imagen |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 1,68 s |
| BF16 (referencia) | 0,99286 / 0,96912 | 0,94715 / 0,84941 | 32,74 / 22,18 dB | 0,0337 | 1,67 s |
| INT8 ConvRot | 0,99518 / 0,97946 | 0,95963 / 0,89223 | 33,35 / 23,65 dB | 0,0220 | 1,74 s |
| INT6 ConvRot | 0,99237 / 0,96768 | 0,94811 / 0,81810 | 31,21 / 22,24 dB | 0,0299 | 2,88 s |
| INT4 ConvRot | 0,96413 / 0,89283 | 0,82825 / 0,66731 | 23,69 / 18,45 dB | 0,1219 | 2,76 s |

No se han publicado resultados de benchmarks sobre el modelo base (por ejemplo FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica un dato explicito. Los pesos ocupan 1,87 GB (INT8), 1,82 GB (INT6) y 1,75 GB (INT4); el encoder CLIP ViT-L/14 y el VAE se mantienen en FP16, por lo que el pico de memoria supera ampliamente el tamano del archivo (no disponible la cifra exacta).
- GPU recomendadas: el autor evaluo sobre RTX 5070 de 12 GB. No se documentan otras GPUs.
- Cabe en GPU de consumo: el autor lo ejecuta en una RTX 5070 de 12 GB; no hay datos verificados para tarjetas de 8 GB u otras.
- Requisito de ejecucion: ComfyUI >= v0.45.0, GPU CUDA y los kernels `comfy-kitchen` (sin nodos adicionales).
- Opciones de despliegue: ComfyUI con `Load Checkpoint`; no se documenta soporte en llama.cpp, vLLM, Ollama ni TGI (modelo de difusion, no de lenguaje).
- Latencia y throughput: tiempo caliente por imagen de 1,74 s (INT8), 2,88 s (INT6) y 2,76 s (INT4) frente a 1,68 s en FP16 y 1,67 s en BF16, medidos a 30 pasos con `euler`/`normal` en RTX 5070 de 12 GB. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / encoder | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pony-Diffusion-V2-ConvRot (este repo) | 3 tiers: 1,87 / 1,82 / 1,75 GB (single-file) | CLIP ViT-L/14 | CreativeML Open RAIL-M | ComfyUI >= 0.45.0 |
| AstraliteHeart/pony-diffusion-v2 (upstream) | 2,13 GB FP16 / 4,27 GB FP32 | CLIP ViT-L/14 | CreativeML Open RAIL-M | Hugging Face |
| Stable Diffusion v1.4 | no disponible en la informacion proporcionada | CLIP ViT-L/14 | CreativeML Open RAIL-M | Hugging Face |
| Waifu-Diffusion | no disponible en la informacion proporcionada | CLIP ViT-L/14 | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; la unica comparacion numerica publicada es contra el upstream FP16 y BF16 del propio repo (ver seccion de benchmarks). Para otros modelos cuantizados de Stable Diffusion 1.x, no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible. El modelo base esta afinado sobre Waifu-Diffusion, con sesgo esperable hacia contenido artistico anime y personajes antropomorfos; no hay evaluacion publicada de sesgos.
- Riesgo de alucinacion: en modelos de difusion, artefactos visuales y resultados que no siguen el prompt; no se documenta analisis especifico.
- Perdida de calidad por cuantizacion: INT4 presenta caida notable (SSIM 0,828, LPIPS 0,122 frente a 0,034 del BF16 de referencia); INT8 es el tier mas fiel.
- Tiempo de inferencia: INT6 e INT4 son mas lentos que FP16 (2,88 s y 2,76 s frente a 1,68 s), por lo que la reduccion de memoria no se traduce en mayor velocidad.
- Restricciones de licencia: CreativeML Open RAIL-M impone restricciones de uso (Attachment A / Section III, Paragraph 5) y obliga a redistribuir `LICENSE.md` y `NOTICE` junto con cualquier copia; hay que revisar usos prohibidos antes de produccion comercial.
- Compatibilidad limitada de runtime: requiere ComfyUI >= v0.45.0, GPU CUDA y los kernels `comfy-kitchen`; no se garantiza funcionamiento en otras herramientas de inferencia.
- Repositorio con 0 "likes" y 324 descargas: validacion comunitaria escasa.
- No disponible: idiomas soportados, parametros totales, tamano de ventana de texto mas alla de los 77 tokens tipicos de CLIP ViT-L/14 (no confirmado en la informacion).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V2-ConvRot
- Modelo base: https://huggingface.co/AstraliteHeart/pony-diffusion-v2
- Archivos y metricas (referenciados en la model card): `pony-diffusion-v2-int8-convrot.safetensors`, `pony-diffusion-v2-int6-convrot.safetensors`, `pony-diffusion-v2-int4-convrot.safetensors`, `metrics/pony_v2_int8.json`, `metrics/pony_v2_int6.json`, `metrics/pony_v2_int4.json`, `workflows/pony_diffusion_v2_t2i.json`, `LICENSE.md`, `NOTICE`.
