# SUSSYEATING/Pony-Soup-V2-ConvRot

## Resumen
Pony-Soup-V2-ConvRot es un conjunto de checkpoints cuantizados en un único archivo de tipo `safetensors` del modelo de difusión text-to-image AstraliteHeart/pony-soup-v2, una variante de Stable Diffusion v1.5 especializada en el estilo Pony Diffusion. Lo publica el usuario SUSSYEATING y su propósito es ofrecer versiones de precisión reducida (INT8, INT6 y INT4) que se ejecutan de forma nativa en ComfyUI mediante el nodo estándar `Load Checkpoint` y los kernels `comfy-kitchen`, sin nodos adicionales.

El interés actual radica en que reduce el peso del checkpoint desde los 2,13 GB de FP16 (4,27 GB en FP32) hasta 1,87 GB (INT8), 1,82 GB (INT6) y 1,75 GB (INT4), manteniendo el codificador de texto CLIP ViT-L/14, las capas Conv2d y el VAE en FP16. Incluye métricas de fidelidad frente a FP16 (coseno, SSIM, PSNR y LPIPS) y tiempos de inferencia medidos en una RTX 5070 de 12 GB, además de comparativas visuales y flujos de trabajo JSON para ComfyUI.

Con 333 descargas y creado en diciembre de 2026, el repositorio ocupa 5,4 GB e incluye los tres niveles de cuantización junto con sus informes de métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión tipo Stable Diffusion v1.5 con encoder de texto CLIP ViT-L/14 y VAE personalizado de Pony Soup V2 |
| Parametros totales | no disponible |
| Longitud de contexto | no disponible (resoluciones soportadas: 512×512, 768×768, 512×768 y 768×512) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`), sin capas mixtas de respaldo INT8 |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (single-file para ComfyUI) |
| Tamaño de archivo | 1,87 GB (INT8), 1,82 GB (INT6) y 1,75 GB (INT4), frente a 2,13 GB en FP16 |
| Biblioteca | diffusion-single-file |
| Modelo base | AstraliteHeart/pony-soup-v2 (relación: quantized) |

## Arquitectura y entrenamiento
El modelo es una cuantización posterior al entrenamiento (PTQ) de los pesos FP32 de AstraliteHeart/pony-soup-v2, un checkpoint de difusión basado en Stable Diffusion v1-5 con ajuste fino al estilo Pony Diffusion. La cuantización aplica el método ConvRot, que rota las activaciones y pesos antes deconsultar la cuantización entera para reducir el error de reconstrucción en las capas convolucionales. Las capas Conv2d, el encoder de texto CLIP ViT-L/14 y el VAE propio de Pony Soup V2 se conservan en FP16 para preservar la calidad de generación.

Los tres niveles publicados son estrictamente de ancho de bits único: INT8 con pesos `int8_tensorwise`, INT6 con esquema `w6a8_int8` y INT4 con esquema asimétrico `asym_w4a8_int8`. No hubo entrenamiento adicional; se trata de derivados cuantizados de los pesos de precisión completa del modelo base. La evaluación se realizó con 30 pasos, muestreadores `euler`/`normal`, resoluciones de 512, 768 y rectangular, y tanto CLIP skip 1 como CLIP skip 2.

## Capacidades
- Generación de imágenes text-to-image con estilo Pony Diffusion.
- Imagen a imagen (I2I), según los casos de evaluación incluidos.
- Soporte para CLIP skip 1 (`CLIP Set Last Layer = -1`) y CLIP skip 2 (`-2`).
- Resoluciones soportadas: 512×512, 768×768, 512×768 y 768×512.
- Ejecución nativa en ComfyUI >= v0.45.0 mediante el nodo `Load Checkpoint` con kernels `comfy-kitchen` (requiere GPU CUDA).
- Tres niveles de compresión intercambiables según presupuesto de VRAM y calidad deseada.
- VAE propio en FP16 integrado en el checkpoint.

## Casos de uso
- Generación de arte conceptual en equipos con VRAM limitada: la versión INT8 de 1,87 GB cabe en GPU de 8 GB y mantiene una similitud coseno media de 0,99147 frente a FP16, adecuada para iteración rápida.
- Producción de ilustraciones con flujos guardados: los JSON de workflow incluidos permiten cargar el pipeline text-to-image directamente en ComfyUI sin reconstruir la cadena de nodos.
- Prototipado de estilos en resoluciones rectangulares: soporta 512×768 y 768×512, útil para personajes de cuerpo entero o paisajes sin recortes adicionales.
- Despliegue en entornos con almacenamiento reducido: la versión INT4 ocupa 1,75 GB, un 59 % menos que FP32, para distribuir checkpoints en contenedores o nodos de cómputo con disco limitado.
- Pipelines de variación de imagen: el soporte I2I evaluado permite servir actualizaciones sobre imágenes existentes manteniendo CLIP skip 1 o 2 según la preferencia del flujo.
- Comparación y selección de niveles de cuantización: los informes JSON de métricas permiten estimar la pérdida de fidelidad (SSIM, PSNR, LPIPS) antes de decidir entre INT8, INT6 e INT4.
- Servicio de generación con latencia controlada: en una RTX 5070 de 12 GB el nivel INT8 calienta 1,77 s por imagen (frente a 1,83 s en FP16), un dato útil para planificar throughput en entornos de baja concurrencia.

## Benchmarks y rendimiento
Evaluación en RTX 5070 de 12 GB sobre 10 casos (512×512, 768×768, 512×768, 768×512, CLIP skip 1 y 2, I2I) frente a FP16 de AstraliteHeart/pony-soup-v2:

| Nivel | Coseno media / mín. | SSIM media / mín. | PSNR media / mín. | LPIPS media / máx. | Tiempo caliente por imagen |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 1,83 s |
| BF16 (referencia) | 0,99539 / 0,98557 | 0,96522 / 0,90825 | 34,00 / 24,99 dB | 0,0247 / 0,0809 | 1,85 s |
| INT8 ConvRot | 0,99147 / 0,94233 | 0,96054 / 0,85699 | 33,20 / 19,16 dB | 0,0307 / 0,1460 | 1,77 s |
| INT6 ConvRot | 0,98286 / 0,92494 | 0,92348 / 0,82772 | 29,26 / 18,46 dB | 0,0626 / 0,1667 | 2,78 s |
| INT4 ConvRot | 0,96062 / 0,85212 | 0,80271 / 0,54056 | 22,78 / 13,37 dB | 0,1643 / 0,3877 | 2,66 s |

## Requisitos de hardware
- Almacenamiento: 1,87 GB (INT8), 1,82 GB (INT6) y 1,75 GB (INT4) por checkpoint; repositorio completo de 5,4 GB.
- Inferencia en ComfyUI >= v0.45.0 con kernels `comfy-kitchen` y GPU CUDA.
- GPU de referencia de la evaluación: RTX 5070 de 12 GB.
- Latencia medida (tiempo caliente por imagen, 10 casos): 1,77 s en INT8, 2,78 s en INT6 y 2,66 s en INT4.
- VRAM mínima recomendada: no disponible de forma explícita; los checkpoints compactos son aptos para GPU de consumo, aunque no se publica un umbral exacto.
- Opciones de despliegue: ComfyUI nativo con `Load Checkpoint`; no se listan soportes para vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de difusión.
- Throughput: no disponible más allá de los tiempos por imagen anteriores.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de checkpoint | Contexto/resolución | Fidelidad frente a FP16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pony-Soup-V2-ConvRot (este) | Cuantizado INT8/INT6/INT4 de SD1.5 Pony | 1,75–1,87 GB | Hasta 768×768 y 512×768 | Coseno 0,99147 (INT8), 0,96062 (INT4) | CreativeML Open RAIL-M | Hugging Face, ComfyUI |
| AstraliteHeart/pony-soup-v2 | Modelo base FP16/FP32 | 2,13 GB FP16 | Mismas resoluciones | Referencia | CreativeML Open RAIL-M | Hugging Face |
| Stable Diffusion v1.5 original | Difusión SD1.5 | ~2 GB FP16 | 512×512 nativo | No aplica | CreativeML Open RAIL-M | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos cuantizados de Pony Diffusion en la información proporcionada.

## Limitaciones y advertencias
- La pérdida de fidelidad crece con la compresión: el nivel INT6 cae a SSIM media de 0,92348 y PSNR de 29,26 dB, y el INT4 a SSIM 0,80271 y LPIPS 0,1643, lo que puede degradar detalles finos y texturas.
- Los tiempos de inferencia de INT6 (2,78 s) e INT4 (2,66 s) son peores que los de INT8 (1,77 s) en la configuración medida.
- La cuantización es posterior al entrenamiento y no se han publicado evaluaciones cualitativas exhaustivas de sesgos del modelo base en esta ficha.
- El uso está sujeto a las restricciones de la licencia CreativeML Open RAIL-M (Use-Based Restrictions), que se deben propagar junto con el archivo `NOTICE` en cualquier redistribución.
- Requiere ComfyUI >= v0.45.0 con GPU CUDA para aprovechar los kernels nativos; no se documenta compatibilidad fuera de ese ecosistema.
- No se especifican idiomas soportados por el encoder de texto; las descripciones deben escribirse principalmente en inglés, como es habitual en SD1.5.
- Es un derivado de Pony Diffusion con sesgos heredados no medidos en la documentación disponible; el modelo no es adecuado para contenido sujeto a las restricciones de la licencia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot
- Modelo base: https://huggingface.co/AstraliteHeart/pony-soup-v2
- Checkpoint INT8: https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/pony-soup-v2-int8-convrot.safetensors
- Checkpoint INT6: https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/pony-soup-v2-int6-convrot.safetensors
- Checkpoint INT4: https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/pony-soup-v2-int4-convrot.safetensors
- Métricas INT8: https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/metrics/pony_soup_v2_int8.json
- Métricas INT6: https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/metrics/pony_soup_v2_int6.json
- Métricas INT4: https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/metrics/pony_soup_v2_int4.json
- Workflow text-to-image (JSON): https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/workflows/pony_soup_v2_t2i.json
- Licencia: https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/LICENSE.md
- Aviso de atribución: https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/NOTICE
