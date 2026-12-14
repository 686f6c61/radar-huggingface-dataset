# Xylolabs/Kandinsky-ImageSR-2.0-NVFP4

## Resumen

Kandinsky-ImageSR-2.0-NVFP4 es una versión cuantizada en formato NVFP4 (4 bits) del modelo de superresolución de imágenes Kandinsky-ImageSR-2.0, desarrollado originalmente por KandinskyLab y empaquetado por Xylolabs. El modelo base resuelve la mejora de resolución nativa (x1) y el reescalado x2/x4 de imágenes mediante un transformer de difusión (DiT) con acondicionamiento de texto cero precalculado y modulación visual para 26 pasos de tiempo. Esta variante reduce el peso en disco desde los 7,39 GiB del transformer BF16 hasta aproximadamente 2,28 GB, manteniendo las tres escalas (x1, x2, x4) horneadas en el checkpoint.

La relevancia de esta build radica en que permite ejecutar un modelo de superresolución de 2.238 millones de parámetros en hardware con VRAM limitada, empleando el formato `nvfp4-pack-quantized` de `compressed-tensors` (pesos empaquetados en `uint8`, escalas en `float8_e4m3fn` con grupo de tamaño 16). Es una opción orientada a despliegue en GPUs de consumo y a pipelines de mejora de imagen donde el ahorro de memoria y el throughput importan más que la fidelidad absoluta.

No obstante, la cuantización a 4 bits introduce una degradación medible: el build NVFP4-W4A16 obtiene un PSNR de 32,41 dB frente a los 45,41 dB del Q8_0, y la variante W4A4 cae hasta 28,18 dB. Por tanto, es adecuada para casos donde se tolera una pérdida moderada de calidad a cambio de reducir a la mitad el footprint respecto a las builds de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para superresolucion, con acondicionamiento de texto cero y modulacion visual precalculados para 26 timesteps |
| Parametros totales | 2.238.631.576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), formato `nvfp4-pack-quantized` de `compressed-tensors`, grupo de tamano 16 |
| Idiomas soportados | No disponible (modelo de imagen; el acondicionamiento de texto es cero) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos empaquetados `uint8`, escalas `float8_e4m3fn`, escalas globales `float32`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión (DiT) para superresolución de imágenes que incorpora en el propio checkpoint el acondicionamiento de texto cero y la modulación visual para los 26 pasos de tiempo, de modo que no requiere un codificador de texto externo en inferencia. Soporta tres modos de escala: x1 (mejora a resolución nativa), x2 y x4. El transformer original en BF16 ocupa 7,39 GiB en disco.

Esta build concreta aplica cuantización post-entrenamiento de tipo OBS/GPTQ al checkpoint base, empaquetando los pesos en NVFP4 con grupo de tamaño 16. El proceso conserva las tres escalas horneadas (x1, x2, x4) y se distribuye en el formato estándar `compressed-tensors` `nvfp4-pack-quantized`. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento original ni sobre si hubo RLHF/DPO, ya que la model card no detalla el pipeline de entrenamiento del modelo base.

## Capacidades

- Superresolución de imágenes con escalas x1 (resolución nativa), x2 y x4.
- Mejora de detalle y reducción de artefactos en imágenes de baja resolución.
- Procesamiento image-to-image mediante el pipeline `KandinskyImageSRPipeline` de diffusers.
- Ejecución con acondicionamiento de texto cero precalculado, sin necesidad de prompt textual.
- Inferencia cuantizada a 4 bits compatible con el ecosistema `compressed-tensors`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo aplica x2 o x4 para recuperar detalle en imágenes escaneadas, con un footprint de 2,28 GB que permite ejecutarlo en GPUs de consumo.
- Mejora de miniaturas y assets web: integrado en un pipeline de preprocesado, reescala imágenes pequeñas a resoluciones de visualización antes de publicarlas, reduciendo el coste de almacenamiento de originales.
- Preparación de datasets de visión por computador: se puede usar para aumentar la resolución de imágenes de entrenamiento de forma batch, aprovechando el bajo uso de VRAM para procesar lotes grandes.
- Postprocesado en pipelines de generación de imagen: tras un modelo texto-a-imagen, se aplica la superresolución x2/x4 para obtener salidas de mayor resolución sin reentrenar el generador.
- Mejora de capturas y documentos escaneados: el modo x1 a resolución nativa permite limpiar y afinar detalle sin cambiar dimensiones, útil en digitalización de documentos.
- Despliegue en entornos con VRAM limitada: al ocupar aproximadamente 2,28 GB, cabe en GPUs de 8 GB o menos, lo que habilita superresolución en estaciones de trabajo modestas o en el borde.
- Prototipado rápido en demos y notebooks: el formato `compressed-tensors` y la integración con diffusers facilitan pruebas en entornos de investigación sin infraestructura dedicada.

## Benchmarks y rendimiento

La model card incluye métricas de reconstrucción comparando las distintas builds de la familia Xylolabs sobre el mismo conjunto de evaluación. Se reproduce la comparativa relevante:

| Build | Formato | Tamano (GB) | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|
| Tensix-bfp8 | Tenstorrent-Tensix | 4,260 | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| Q8_0 | GGUF | 4,244 | 0,001071 | 0,999790 | 45,41 | 0,99787 | 0,00072 |
| MLX-8bit | MLX | 4,244 | 0,001108 | 0,999783 | 45,35 | 0,99780 | 0,00075 |
| Q6_K | GGUF | 3,296 | 0,002609 | 0,999520 | 41,43 | 0,99460 | 0,00184 |
| Q5_K_M | GGUF | 2,774 | 0,006372 | 0,998858 | 37,66 | 0,98777 | 0,00419 |
| Q4_K_M | GGUF | 2,283 | 0,020458 | 0,996404 | 33,41 | 0,97082 | 0,00973 |
| NVFP4-W4A16 (esta build) | NVFP4 | 2,278 | 0,027288 | 0,995242 | 32,41 | 0,96370 | 0,01202 |
| MLX-4bit | MLX | 2,278 | 0,029251 | 0,994928 | 32,01 | 0,96225 | 0,01246 |
| NVFP4-W4A4 | NVFP4 | 2,278 | 0,089959 | 0,983936 | 28,18 | 0,91985 | 0,02588 |
| Q3_K_M | GGUF | 2,042 | 0,029930 | 0,994782 | 31,89 | 0,96122 | 0,01256 |
| Q2_K | GGUF | 1,362 | 0,178715 | 0,967963 | 25,57 | 0,86944 | 0,04541 |

La build NVFP4-W4A16 se sitúa en la banda de calidad de las cuantizaciones de 4 bits (PSNR 32,41 dB, SSIM 0,96370), ligeramente por encima de MLX-4bit y Q3_K_M, y claramente por debajo de las builds de 8 bits (45 dB). La variante W4A4 es notablemente peor y no se recomienda para producción. No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a otros modelos de superresolución) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB solo para pesos, más overhead de activaciones y buffers del pipeline; se recomienda al menos 4-6 GB de VRAM en total.
- GPU recomendadas: cualquier GPU con soporte para operaciones de 4 bits y `compressed-tensors`; en la práctica, GPUs NVIDIA Ampere o superiores (RTX 3060, RTX 4090, A100, H100) para aprovechar NVFP4.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o incluso menos, dado el reducido tamaño de pesos.
- Opciones de despliegue: diffusers con `KandinskyImageSRPipeline` y el compresor NVFP4 de `compressed-tensors`; el modelo base cuenta con builds GGUF (llama.cpp) y MLX para otras plataformas, pero esta build concreta está pensada para el ecosistema `compressed-tensors`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | PSNR (dB) | Licencia |
|---|---|---:|---:|---:|---|
| Kandinsky-ImageSR-2.0-NVFP4 (esta build) | 2.238 M | NVFP4 W4A16 | 2,278 GB | 32,41 | MIT |
| Kandinsky-ImageSR-2.0 Q8_0 (Xylolabs) | 2.238 M | GGUF | 4,244 GB | 45,41 | MIT |
| Kandinsky-ImageSR-2.0 Q4_K_M (Xylolabs) | 2.238 M | GGUF | 2,283 GB | 33,41 | MIT |
| Kandinsky-ImageSR-2.0 MLX-4bit (Xylolabs) | 2.238 M | MLX | 2,278 GB | 32,01 | MIT |

La comparativa se limita a las builds de la misma familia, ya que no se dispone de datos de otros modelos de superresolución en la información proporcionada. Frente a Q4_K_M, esta build NVFP4 ofrece un tamaño idéntico con un PSNR ligeramente inferior (32,41 frente a 33,41 dB); frente a Q8_0, sacrifica unos 13 dB de PSNR a cambio de la mitad de footprint.

## Limitaciones y advertencias

- La cuantización a 4 bits degrada la calidad de reconstrucción de forma apreciable: PSNR de 32,41 dB frente a 45,41 dB del Q8_0, con aumento de LPIPS de 0,00072 a 0,01202.
- La variante W4A4 del mismo formato es sustancialmente peor (PSNR 28,18 dB) y no debería usarse en producción.
- Riesgo de artefactos y pérdida de detalle fino en imágenes con texturas complejas o texto, típico de cuantizaciones agresivas.
- No es un modelo de texto: no soporta tool calling, agentes ni capacidades multilingües.
- Al ser un modelo de imagen, no hay datos de sesgos lingüísticos; sin embargo, puede heredar sesgos del dataset de entrenamiento del modelo base, no documentados en la información disponible.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base `kandinskylab/Kandinsky-ImageSR-2.0`.
- Requiere el stack `compressed-tensors` para cargar los pesos NVFP4; no es directamente compatible con llama.cpp ni con MLX.
- No se dispone de información sobre el dataset de entrenamiento ni sobre evaluaciones fuera del conjunto reportado, lo que limita la generalización de las métricas.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Demo en HF Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Sitio de KandinskyLab: https://kandinskylab.ai/
- Build GGUF Q8_0 del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Build INT8 ConvRot del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Build W4A8 ConvRot del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Build Tensix-bfp8 de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Build GGUF de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Build MLX-8bit de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Build MLX-4bit de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
