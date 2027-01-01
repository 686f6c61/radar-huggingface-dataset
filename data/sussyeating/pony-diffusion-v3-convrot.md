# SUSSYEATING/Pony-Diffusion-V3-ConvRot

## Resumen

Pony-Diffusion-V3-ConvRot es un conjunto de checkpoints cuantizados en un único archivo de tipo safetensors del modelo de difusión texto-a-imagen AstraliteHeart/pony-diffusion-v3, publicado por el usuario SUSSYEATING. El modelo base deriva de Stable Diffusion v1.5 y Waifu-Diffusion, y esta versión aplica cuantización ConvRot en tres niveles: INT8, INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`), manteniendo las capas Conv2d, el codificador de texto CLIP ViT-L/14 y el VAE en FP16.

El objetivo de esta publicación es reducir el peso del checkpoint respecto a los pesos FP32 originales (4,27 GB) y FP16 (2,13 GB) para facilitar su ejecución en ComfyUI con kernels nativos `comfy-kitchen`, sin nodos adicionales. Los archivos resultantes ocupan entre 1,75 GB (INT4) y 1,87 GB (INT8), con una reducción de entre el 56 % y el 59 % frente a FP32.

Es relevante ahora para desarrolladores y creadores que despliegan modelos de difusión en GPUs de consumo: el repositorio incluye métricas de fidelidad frente a la referencia FP16 (coseno, SSIM, PSNR y LPIPS) y tiempos de generación por imagen medidos en una RTX 5070 de 12 GB, además de resoluciones nativas de 768 px y 512×768 y soporte de CLIP skip 1 y 2.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de tipo UNet (Stable Diffusion v1.5, derivado de Waifu-Diffusion) con codificador de texto CLIP ViT-L/14 y VAE |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; no aplica ventana de contexto de tokens) |
| Tipos de cuantizacion | INT8 tensorwise (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 asimétrico (`asym_w4a8_int8`); Conv2d, CLIP ViT-L/14 y VAE en FP16 |
| Idiomas soportados | No disponible |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | Safetensors de archivo único (`diffusion-single-file`) para ComfyUI |

## Arquitectura y entrenamiento

El modelo base AstraliteHeart/pony-diffusion-v3 es una variante de Stable Diffusion v1.5 afinada sobre Waifu-Diffusion, con pipeline texto-a-imagen y resoluciones nativas de 768 px y 512×768. Esta publicación no entrena un modelo nuevo: parte de los pesos FP32 de upstream y aplica una transformación de cuantización denominada ConvRot, que reduce el peso de los checkpoints a un único archivo safetensors cargable con el nodo `Load Checkpoint` de ComfyUI (versión igual o superior a v0.45.0) mediante kernels `comfy-kitchen`.

Las tres variantes publicadas son estrictamente de un único ancho de bits, sin capas de reserva INT8 mezcladas. La variante INT8 mantiene los pesos en `int8_tensorwise`; la INT6 usa el esquema `w6a8_int8` y la INT4 el esquema asimétrico `asym_w4a8_int8`. En todas ellas las capas Conv2d, el codificador de texto CLIP ViT-L/14 y el VAE permanecen en FP16. El autor no proporciona detalles sobre el conjunto de datos de entrenamiento del modelo upstream, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información no está disponible en la model card.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con resoluciones nativas de 768×768, 512×512, 512×768 y 768×512.
- Soporte de CLIP skip 1 (`CLIP Set Last Layer = -1`) y CLIP skip 2 (`-2`).
- Compatible con generación texto-a-imagen e imagen-a-imagen (I2I), según los casos evaluados por el autor.
- Ejecución directa en ComfyUI mediante el nodo nativo `Load Checkpoint`, sin nodos adicionales.
- Compatible con los workflows publicados en el repositorio (text-to-image a 768 px en JSON y PNG).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión o audio; no aplican a un modelo de difusión de este tipo.
- No se documenta soporte multilingüe ni conjunto de idiomas; el prompt se procesa con el codificador CLIP ViT-L/14 del modelo base.

## Casos de uso

- Generación de ilustraciones en ComfyUI en GPUs de consumo: los checkpoints INT8, INT6 e INT4 ocupan entre 1,75 GB y 1,87 GB, lo que permite cargarlos en GPUs con 8-12 GB de VRAM manteniendo un tiempo de generación de 2,43-3,63 s por imagen (30 pasos, euler/normal) según las mediciones del autor en una RTX 5070 de 12 GB.
- Flujos de trabajo de imagen-a-imagen: el autor evalúa casos I2I junto con T2I, de modo que estos checkpoints sirven para pipelines de refinamiento y variación de imágenes con CLIP skip 1 o 2.
- Despliegue en equipos con VRAM limitada: la variante INT4 reduce el archivo a 1,75 GB (-59 % frente a FP32) y es la opción para entornos con menos memoria, a costa de una caída de fidelidad (SSIM medio 0,85108; LPIPS medio 0,1061).
- Producción con máxima fidelidad dentro de los cuantizados: la variante INT8 obtiene coseno medio 0,99276, SSIM medio 0,95509 y LPIPS medio 0,0291 frente a la referencia FP16, con 2,43 s por imagen, por lo que es la opción recomendada cuando la calidad visual es prioritaria.
- Evaluación de cuantización en pipelines de difusión: los informes JSON de métricas (`metrics/pony_v3_int8.json`, `pony_v3_int6.json`, `pony_v3_int4.json`) permiten comparar coseno, SSIM, PSNR y LPIPS entre niveles y reproducir la evaluación de 10 casos.
- Integración en instalaciones existentes de ComfyUI: al ser safetensors de archivo único y cargarse con el nodo `Load Checkpoint` estándar (ComfyUI >= v0.45.0), se pueden sustituir checkpoints FP16 sin cambiar el grafo del workflow.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a la referencia FP16 (AstraliteHeart/pony-diffusion-v3) medidas en una RTX 5070 de 12 GB sobre 10 casos (768×768, 512×512, 512×768, 768×512, CLIP skip 1 y 2, e I2I). No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de difusión.

| Nivel | Coseno medio / mínimo | SSIM medio / mínimo | PSNR medio / mínimo | LPIPS medio / máximo | Tiempo en caliente por imagen |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 2,54 s |
| BF16 (referencia) | 0,99218 / 0,96168 | 0,95396 / 0,77826 | 33,08 / 20,97 dB | 0,0293 / 0,1392 | 2,52 s |
| INT8 ConvRot | 0,99276 / 0,96353 | 0,95509 / 0,83425 | 32,20 / 22,95 dB | 0,0291 / 0,0986 | 2,43 s |
| INT6 ConvRot | 0,99406 / 0,97252 | 0,94513 / 0,82973 | 30,59 / 22,46 dB | 0,0347 / 0,0925 | 3,63 s |
| INT4 ConvRot | 0,97598 / 0,92921 | 0,85108 / 0,70123 | 23,67 / 20,18 dB | 0,1061 / 0,1855 | 3,50 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica un valor explícito en la model card; los checkpoints pesan entre 1,75 GB (INT4) y 1,87 GB (INT8) en disco, más la memoria de activaciones y del VAE/CLIP en FP16.
- GPU recomendadas: el autor solo documenta mediciones en una RTX 5070 de 12 GB; no menciona A100, H100 ni otras GPUs.
- GPU de consumo: el modelo está pensado para ejecutarse en GPUs CUDA de consumo; la referencia del autor es una RTX 5070 de 12 GB, y los archivos de 1,75-1,87 GB son compatibles con GPUs de 8-12 GB de VRAM (no se publica medición en GPUs de 8 GB).
- Opciones de despliegue: ComfyUI >= v0.45.0 con kernels nativos `comfy-kitchen` y nodo `Load Checkpoint`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un checkpoint de difusión de este formato).
- Latencia y throughput: entre 2,43 s (INT8) y 3,63 s (INT6) por imagen en caliente con 30 pasos, sampler `euler`, scheduler `normal`, medidos en RTX 5070 de 12 GB; la referencia FP16 tarda 2,54 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pony Diffusion V3 ConvRot (esta ficha) | No disponible | No aplica | Fidelidad frente a FP16: coseno 0,976-0,994; SSIM 0,851-0,955; PSNR 23,67-32,20 dB; 2,43-3,63 s/imagen | CreativeML Open RAIL-M | Hugging Face (SUSSYEATING/Pony-Diffusion-V3-ConvRot), 330 descargas, 0 likes |
| AstraliteHeart/pony-diffusion-v3 (FP32/FP16 upstream) | No disponible | No aplica | Referencia de las métricas anteriores; 2,54 s/imagen en FP16 | CreativeML Open RAIL-M | Hugging Face |
| Otras cuantizaciones de SD 1.5 / Pony Diffusion | No disponible | No aplica | No disponible | Variable según autor | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita a la referencia upstream.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos del modelo base ni de la cuantización en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de texto generativo, pero un modelo de difusión puede producir imágenes incoherentes o artefactos; la variante INT4 muestra la mayor degradación (SSIM medio 0,85108 y LPIPS medio 0,1061 frente a la referencia FP16).
- Limitaciones de contexto o idioma: no se documenta el conjunto de idiomas soportados; el prompt pasa por el codificador CLIP ViT-L/14 del modelo base y la model card no especifica cobertura idiomática.
- Restricciones de licencia: los checkpoints son derivados bajo CreativeML Open RAIL-M y sujetos a las restricciones de uso de la licencia (Sección III, párrafo 5 y Anexo A); cualquier redistribución debe incluir `LICENSE.md` y `NOTICE`.
- Requisito de versión: la carga directa con `Load Checkpoint` requiere ComfyUI >= v0.45.0, GPU CUDA y los kernels `comfy-kitchen`.
- Resoluciones: el modelo está validado para 768×768, 512×512, 512×768 y 768×512; no se documentan otras resoluciones.
- Repositorio con muy poca tracción (330 descargas, 0 likes) y actualizado el 31 de diciembre de 2026; conviene validar las métricas en el propio entorno antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V3-ConvRot
- Modelo base: https://huggingface.co/AstraliteHeart/pony-diffusion-v3
- Checkpoints: `pony-diffusion-v3-int8-convrot.safetensors`, `pony-diffusion-v3-int6-convrot.safetensors`, `pony-diffusion-v3-int4-convrot.safetensors`
- Informes de métricas: `metrics/pony_v3_int8.json`, `metrics/pony_v3_int6.json`, `metrics/pony_v3_int4.json`
- Workflow de texto a imagen: `workflows/pony_diffusion_v3_t2i.json` y `workflows/pony_diffusion_v3_t2i.png`
- Licencia y atribuciones: `LICENSE.md` y `NOTICE` en el repositorio
