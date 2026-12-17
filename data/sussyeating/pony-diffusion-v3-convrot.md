# SUSSYEATING/Pony-Diffusion-V3-ConvRot

## Resumen

Pony Diffusion V3 ConvRot es una cuantización en un solo archivo (single-file) del modelo de difusión text-to-image AstraliteHeart/pony-diffusion-v3, publicada por el usuario SUSSYEATING. El objetivo es ofrecer checkpoints ligeros (entre 1,75 y 1,87 GB) listos para cargar directamente en ComfyUI mediante el nodo estándar Load Checkpoint, sin nodos adicionales ni dependencias externas. Se distribuye en tres niveles de precisión: INT8, INT6 y INT4, todos con capas Conv2d, el codificador de texto CLIP ViT-L/14 y el VAE mantenidos en FP16.

El modelo subyacente es un derivado de Stable Diffusion v1.5 afinado sobre Waifu-Diffusion, con soporte nativo para resoluciones 768 px y 512×768, y compatible tanto con CLIP skip 1 como CLIP skip 2. La cuantización emplea una técnica denominada ConvRot, orientada a preservar la fidelidad visual tras reducir el peso de los tensores a 8, 6 o 4 bits. Es relevante para desarrolladores que despliegan generación de imágenes en GPU de gama media (por ejemplo, RTX 5070 de 12 GB) y buscan reducir el uso de VRAM y disco con una pérdida de calidad controlada y medida.

La licencia es CreativeML Open RAIL-M, lo que impone restricciones de uso basadas en el modelo original. El repositorio tiene 5,4 GB e incluye los tres checkpoints, comparativas visuales y métricas de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión (derivada de Stable Diffusion v1.5, afinada sobre Waifu-Diffusion) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusión text-to-image) |
| Tipos de cuantización | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | no disponible (el prompt se procesa con CLIP ViT-L/14, principalmente inglés) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo base es Pony Diffusion V3, un modelo de difusión latente derivado de Stable Diffusion v1.5 y afinado sobre Waifu-Diffusion. La cuantización ConvRot transforma los pesos FP32 del modelo original en tres variantes de precisión reducida, manteniendo en FP16 las capas Conv2d, el codificador de texto CLIP ViT-L/14 y el VAE. Cada nivel está empaquetado con un ancho de bits estricto, sin capas de reserva en INT8 mezcladas.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta publicación es el esquema ConvRot, que permite obtener checkpoints de menor tamaño (hasta un 59 % menos que FP32) manteniendo métricas de similitud perceptual (SSIM, LPIPS, PSNR) cercanas a la referencia FP16, según las mediciones reportadas por el autor.

## Capacidades

- Generación de imágenes text-to-image a partir de prompts en lenguaje natural.
- Resoluciones nativas de 768×768, 512×512, 512×768 y 768×512.
- Compatibilidad con CLIP skip 1 y CLIP skip 2.
- Carga directa en ComfyUI mediante el nodo Load Checkpoint (ComfyUI >= v0.45.0) con kernels nativos `comfy-kitchen`.
- Ejecución en GPU CUDA; requiere `comfy-kitchen` para los kernels cuantizados.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento (no aplica a un modelo de difusión).
- No se documenta soporte multilingüe explícito.

## Casos de uso

- Generación de ilustraciones para proyectos personales o de aficionados: el modelo puede producir imágenes en 768 px con un solo archivo de 1,75–1,87 GB, lo que simplifica el flujo de trabajo en ComfyUI y reduce el espacio en disco respecto al checkpoint FP32 (4,27 GB).
- Despliegue en GPU de gama media: con un checkpoint INT8 de 1,87 GB y tiempos de 2,43 s por imagen en una RTX 5070 de 12 GB, es adecuado para estaciones de trabajo con VRAM limitada.
- Prototipado rápido de pipelines text-to-image: la carga mediante Load Checkpoint sin nodos adicionales permite integrar el modelo en flujos existentes de ComfyUI con cambios mínimos.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas (SSIM, PSNR, LPIPS, similitud coseno) y comparativas visuales de 4 vías, útiles para decidir entre INT8, INT6 e INT4 según el equilibrio calidad/velocidad requerido.
- Generación por lotes en entornos con restricciones de memoria: la variante INT4 (1,75 GB) reduce el peso en un 59 % respecto a FP32, lo que facilita ejecutar el modelo junto con otros componentes en la misma GPU.
- Investigación sobre cuantización de modelos de difusión: los checkpoints y sus métricas asociadas sirven como referencia reproducible para estudiar el impacto de la cuantización en la calidad visual.

## Benchmarks y rendimiento

Evaluación medida en RTX 5070 de 12 GB sobre 10 casos (768×768, 512×512, 512×768, 768×512, CLIP Skip 1 y 2, I2I) frente a FP16 sin cuantizar:

| Nivel | Coseno medio / mín. | SSIM medio / mín. | PSNR medio / mín. | LPIPS medio / máx. | Tiempo/imagen (caliente) |
|---|---|---|---|---|---|
| FP16 Baseline | referencia | referencia | referencia | referencia | 2,54 s |
| BF16 Reference | 0,99218 / 0,96168 | 0,95396 / 0,77826 | 33,08 / 20,97 dB | 0,0293 / 0,1392 | 2,52 s |
| INT8 ConvRot | 0,99276 / 0,96353 | 0,95509 / 0,83425 | 32,20 / 22,95 dB | 0,0291 / 0,0986 | 2,43 s |
| INT6 ConvRot | 0,99406 / 0,97252 | 0,94513 / 0,82973 | 30,59 / 22,46 dB | 0,0347 / 0,0925 | 3,63 s |
| INT4 ConvRot | 0,97598 / 0,92921 | 0,85108 / 0,70123 | 23,67 / 20,18 dB | 0,1061 / 0,1855 | 3,50 s |

Los datos muestran que INT8 mantiene métricas muy cercanas a la referencia FP16 y BF16 con un tiempo por imagen ligeramente inferior; INT6 ofrece una similitud coseno superior pero mayor tiempo de generación; INT4 presenta una degradación clara en SSIM y LPIPS.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica de forma explícita; el autor reporta mediciones en una RTX 5070 de 12 GB con los tres niveles de cuantización.
- GPU recomendadas: no se especifican modelos concretos aparte de la RTX 5070 de 12 GB usada en las pruebas; se requiere GPU CUDA.
- Compatibilidad con GPU de consumo: sí, según las pruebas reportadas en RTX 5070 de 12 GB.
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo Load Checkpoint y kernels `comfy-kitchen`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: 2,43 s/imagen (INT8), 3,63 s/imagen (INT6) y 3,50 s/imagen (INT4) en RTX 5070 de 12 GB, en ejecución en caliente.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Resolución nativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pony Diffusion V3 ConvRot INT8 | Cuantizado single-file | 1,87 GB | 768 px / 512×768 | CreativeML Open RAIL-M | Hugging Face (este repo) |
| Pony Diffusion V3 ConvRot INT6 | Cuantizado single-file | 1,82 GB | 768 px / 512×768 | CreativeML Open RAIL-M | Hugging Face (este repo) |
| Pony Diffusion V3 ConvRot INT4 | Cuantizado single-file | 1,75 GB | 768 px / 512×768 | CreativeML Open RAIL-M | Hugging Face (este repo) |
| AstraliteHeart/pony-diffusion-v3 (FP16) | Modelo base | 2,13 GB | 768 px / 512×768 | CreativeML Open RAIL-M | Hugging Face |

No se dispone de datos de benchmarks frente a otros modelos de difusión de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 degrada notablemente la calidad visual (SSIM medio 0,85108 y LPIPS medio 0,1061 frente a 0,95396 y 0,0293 en BF16); no es recomendable para producción con requisitos de fidelidad alta.
- El modelo base es un derivado de Stable Diffusion v1.5 con licencia CreativeML Open RAIL-M, que impone restricciones de uso basadas en el modelo original; cualquier redistribución debe incluir LICENSE.md y NOTICE.
- No se documentan sesgos específicos, pero al tratarse de un modelo afinado sobre Waifu-Diffusion es probable que herede sesgos estilísticos y de contenido del dataset original.
- El prompt se procesa con CLIP ViT-L/14, por lo que el soporte multilingüe no está documentado y se espera un rendimiento principal en inglés.
- Requiere ComfyUI >= v0.45.0 y kernels `comfy-kitchen` en GPU CUDA; no hay soporte documentado para CPU ni para otros backends.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de los resultados reportados.
- Riesgo de alucinación visual (artefactos o detalles incoherentes) no cuantificado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V3-ConvRot
- Modelo base: https://huggingface.co/AstraliteHeart/pony-diffusion-v3
