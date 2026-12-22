# SUSSYEATING/GLM-Image-ConvRot

## Resumen

GLM-Image ConvRot es una coleccion de checkpoints cuantizados en un solo archivo (single-file) del modelo zai-org/GLM-Image, publicados por el usuario SUSSYEATING para su uso en ComfyUI y en pipelines de difusion. El modelo base es una arquitectura hibrida que combina un VLM autorregresivo de 9B parametros con un decoder de difusion DiT de 7B, orientado a generacion de imagen a partir de texto (text-to-image), edicion de imagen (image-to-image) y transferencia de estilo.

La aportacion principal de esta ficha es la cuantizacion ConvRot aplicada a las capas lineales tanto del DiT de 7B como del VLM/ViT de 9B, ofreciendo tres niveles: INT8, INT6 (w6a8_int8) e INT4 (asym_w4a8_int8). Se mantienen sin cuantizar los embeddings, las cabezas de salida, el encoder tipografico ByT5 y el VAE, que se descargan del repositorio original en la primera ejecucion (aproximadamente 1,68 GB de archivos de soporte). El resultado son checkpoints entre 11,10 GB y 18,10 GB frente a los 34,08 GB en BF16, con reducciones de tamano de entre el 46,9 % y el 67,4 %.

El interes actual radica en que permite ejecutar un modelo hibrido VLM+DiT de 16B parametros totales en GPUs de consumo con VRAM limitada, manteniendo una fidelidad de reconstruccion alta en INT8 (PSNR de 40-46 dB en modo DiT aislado) y una degradacion controlada en INT4. El repo incluye un pack de nodos personalizados para ComfyUI con streaming de pesos DynamicVRAM y un script independiente para diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: VLM autorregresivo (9B) + decoder de difusion DiT (7B) |
| Parametros totales | 16B (9B VLM/ViT + 7B DiT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 tensorwise, INT6 (w6a8_int8), INT4 (asym_w4a8_int8), con ConvRot |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-Image emplea una arquitectura hibrida poco habitual en generacion de imagen: un VLM autorregresivo de 9B parametros que actua como prior (generacion de tokens de imagen o representaciones) y un decoder de difusion DiT de 7B que refina o genera la imagen final. La cuantizacion ConvRot se aplica a las capas lineales de ambos componentes, mientras que el encoder tipografico ByT5, el VAE, los embeddings y las cabezas de salida permanecen en precision completa para preservar la calidad de reconstruccion.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta publicacion es el metodo ConvRot de cuantizacion, que permite cuantizar los pesos de ambos submodelos con precision mixta (pesos en 8/6/4 bits y activaciones en 8 bits) manteniendo un rendimiento cercano al BF16, junto con el soporte de streaming de pesos DynamicVRAM de ComfyUI para GPUs de 8 a 96 GB.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) en resoluciones como 1024x1024 y 1280x768.
- Edicion de imagen (image-to-image) y transferencia de estilo.
- Preservacion de identidad de sujetos de referencia en escenas nuevas.
- Consistencia multi-imagen y multi-sujeto.
- Tipografia y renderizado de texto en imagenes (posters, infografias densas) gracias al encoder ByT5.
- Generacion bilingue chino/ingles (zh, en).
- Generacion de prior autorregresivo aislado mediante el nodo GLM-Image AR Prior Only (VLM).
- Integracion con ComfyUI mediante nodos dedicados para cada modalidad.
- Ejecucion independiente con diffusers y comfy-kitchen.

## Casos de uso

- Generacion de imagenes de producto para comercio electronico: el modelo puede producir imagenes 1024x1024 a partir de descripciones textuales en ingles o chino, con calidad suficiente para catalogos y fichas de producto, usando la cuantizacion INT8 para maximizar fidelidad.
- Edicion de imagenes en flujos de diseno grafico: la modalidad image-to-image permite transformar escenas (por ejemplo, cambiar iluminacion o estacion del ano) manteniendo la composicion, integrable en ComfyUI como nodo dentro de un grafo de produccion.
- Creacion de posters y material tipografico: el encoder ByT5 y las capacidades bilingues permiten renderizar texto legible en posters e infografias densas, util para marketing en mercados chino e ingles.
- Transferencia de estilo artistico: la modalidad de style transfer permite convertir fotografias a estilos como acuarela o tinta, adecuada para ilustracion editorial y contenido creativo.
- Preservacion de identidad en retratos: el modelo puede insertar un sujeto de referencia en escenas nuevas manteniendo rasgos faciales, util para pruebas de concepto en publicidad o prototipado de personajes.
- Generacion multi-sujeto consistente: permite componer escenas con varios objetos o sujetos de referencia, util para mockups y composiciones complejas.
- Despliegue en entornos con VRAM limitada: la cuantizacion INT4 reduce el modelo a 11,10 GB, permitiendo ejecucion en GPUs de consumo de 16-24 GB mediante el streaming DynamicVRAM de ComfyUI.

## Benchmarks y rendimiento

Evaluacion realizada en RTX PRO 6000 Blackwell 96 GB, 1024x1024, 50 pasos DiT, comparada con BF16 sin cuantizar:

| Nivel | VRAM pico | Tiempo DiT | PSNR DiT-only (cabin / poster / watch) | SSIM DiT-only | VLM Teacher-Forced Top-1 / KL |
|---|---|---|---|---|---|
| BF16 baseline | 40,56 GB | 22,05 s | referencia | 1,0000 | 100,0 % / 0,0000 |
| INT8 ConvRot | 24,60 GB | 17,70 s | 45,92 / 43,44 / 40,26 dB | 0,9981 / 0,9970 / 0,9968 | 92,40 % / 0,0902 |
| INT6 ConvRot | 21,98 GB | 18,41 s | 40,76 / 38,25 / 35,98 dB | 0,9967 / 0,9927 / 0,9934 | 91,55 % / 0,0941 |
| INT4 ConvRot | 18,54 GB | 17,74 s | 32,41 / 28,56 / 29,46 dB | 0,9836 / 0,9607 / 0,9761 | 89,85 % / 0,1017 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un modelo de generacion de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia (segun medicion del autor en RTX PRO 6000): 24,60 GB en INT8, 21,98 GB en INT6 y 18,54 GB en INT4, con 1024x1024 y 50 pasos DiT.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (medicion de referencia); el autor indica que ComfyUI DynamicVRAM permite streaming de pesos en GPUs de 8 a 96 GB.
- Compatibilidad con GPU de consumo: si cabe en GPUs de 24 GB (RTX 4090, RTX 3090) en INT8/INT6, y en GPUs de 16 GB en INT4 con streaming DynamicVRAM.
- Opciones de despliegue: ComfyUI (>= v0.45.0) con el pack ComfyUI-GLM-Image y comfy-kitchen; ejecucion independiente con diffusers + comfy-kitchen (>= 0.2.41).
- Requiere GPU CUDA con comfy-kitchen para la ejecucion cuantizada.
- Latencia y throughput: tiempo DiT de 17,70 s (INT8), 18,41 s (INT6) y 17,74 s (INT4) frente a 22,05 s en BF16, en RTX PRO 6000 Blackwell 96 GB a 1024x1024 y 50 pasos.
- Archivos de soporte adicionales: aproximadamente 1,68 GB descargados de zai-org/GLM-Image en la primera ejecucion (embeddings, cabezas de salida, ByT5, VAE).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-Image ConvRot INT8 | 16B (9B + 7B) | no disponible | MIT | Hugging Face (SUSSYEATING) | 18,10 GB, PSNR 40-46 dB |
| GLM-Image ConvRot INT6 | 16B (9B + 7B) | no disponible | MIT | Hugging Face (SUSSYEATING) | 15,10 GB, PSNR 36-41 dB |
| GLM-Image ConvRot INT4 | 16B (9B + 7B) | no disponible | MIT | Hugging Face (SUSSYEATING) | 11,10 GB, PSNR 29-32 dB |
| zai-org/GLM-Image (BF16) | 16B (9B + 7B) | no disponible | MIT | Hugging Face (zai-org) | 34,08 GB, referencia sin cuantizar |

No se dispone de datos de comparacion con otros modelos de generacion de imagen de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo base es de zai-org y no se detallan sesgos en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos de imagen; la cuantizacion INT4 degrada notablemente la fidelidad (PSNR de 28-32 dB frente a 40-46 dB en INT8), por lo que se recomienda INT8 o INT6 para produccion.
- Limitaciones de idioma: solo se soportan chino (zh) e ingles (en); no hay soporte documentado para castellano.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones documentadas.
- Caveats para produccion: requiere GPU CUDA y comfy-kitchen; ComfyUI >= v0.45.0 para DynamicVRAM; la cuantizacion INT4 reduce la calidad de reconstruccion de forma apreciable; el repo ocupa 44,3 GB en total (incluye todos los niveles); los archivos de soporte (1,68 GB) se descargan del repositorio original en la primera ejecucion, lo que requiere acceso a zai-org/GLM-Image.
- El modelo no es un LLM de proposito general; su uso esta orientado a generacion y edicion de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/GLM-Image-ConvRot
- Modelo base: https://huggingface.co/zai-org/GLM-Image
- Pack de nodos ComfyUI-GLM-Image: incluido en el repositorio (carpeta ComfyUI-GLM-Image/)
- Script independiente: glm_image_convrot.py (incluido en el repositorio)
- Informes de metricas: metrics/glm_bf16.json, metrics/glm_int8.json, metrics/glm_int6.json, metrics/glm_int4.json (incluidos en el repositorio)
- Comparativas visuales: carpeta comparisons/ del repositorio
