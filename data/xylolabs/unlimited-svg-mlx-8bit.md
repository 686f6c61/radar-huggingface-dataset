# Xylolabs/Unlimited-SVG-MLX-8bit

## Resumen

Unlimited-SVG-MLX-8bit es una cuantización en 8 bits, en formato MLX, del modelo multimodal baidu/Unlimited-SVG. El modelo original, desarrollado por Baidu, convierte una imagen de entrada en un SVG estructurado y editable: recibe una fotografía o ilustración y genera el código vectorial correspondiente. Está construido sobre DeepSeek-OCR, con un codificador visual (DeepEncoder) que comprime una imagen de 2048 x 2048 en 1024 tokens de visión y una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B parámetros por token.

La relevancia de esta versión radica en que permite ejecutar el modelo en hardware Apple Silicon mediante la librería MLX y mlx-vlm, con un peso de repositorio de 3,9 GB. La cuantización 8-bit aplica cuantización afín de grupo 64 a las capas lineales del decodificador, los embeddings y la cabeza de salida, mientras mantiene en BF16 el codificador visual, el proyector, el router de expertos y las normalizaciones. Según la model card, conserva una divergencia KL media de 0,005305 respecto a BF16 y un 96,29% de acuerdo top-1 en ocho imágenes de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en DeepSeek-OCR, con DeepEncoder y decodificador de mezcla de expertos |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | aproximadamente 0,5B por token (segun la model card del modelo base) |
| Longitud de contexto | no disponible de forma explicita; la model card indica generacion sostenida mas alla de 10.000 tokens |
| Tipos de cuantizacion | 8-bit afin (grupo 64) en capas lineales del decodificador, embeddings y cabeza de salida; BF16 en codificador visual, proyector, router de expertos y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG se construye sobre DeepSeek-OCR. En la entrada, DeepEncoder comprime una imagen completa de 2048 x 2048 en 1024 tokens de visión, preservando detalles finos como texto pequeño, trazos delgados y coordenadas espaciales exactas. En la decodificación, la arquitectura MoE activa solo unos 0,5B parámetros por token, lo que permite sostener la generación de SVG largos (a menudo más de 10.000 tokens) sin la penalización de latencia de modelos densos de mayor tamaño.

La versión Xylolabs/Unlimited-SVG-MLX-8bit es una conversión de pesos para mlx-vlm 0.8.1. Aplica cuantización afín de 8 bits con grupo 64 a las capas lineales del decodificador, los embeddings y la cabeza de salida, y deja en BF16 el codificador visual, el proyector, el router de expertos y las normas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de SVG a partir de imágenes: entrada image-text-to-text, salida de código vectorial estructurado y editable.
- Compresión visual eficiente: 1024 tokens de visión para una imagen de 2048 x 2048.
- Generación de secuencias largas: sostiene más de 10.000 tokens de salida, necesario para SVG complejos.
- Procesamiento de imágenes con texto pequeño, trazos finos y coordenadas espaciales precisas.
- Conversación multimodal (pipeline conversational).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, audio ni modo thinking en la información disponible.

## Casos de uso

- Vectorización de logotipos e iconos: el modelo convierte una imagen rasterizada en SVG editable, adecuado para equipos de diseño que necesitan recuperar activos vectoriales a partir de capturas o escaneos.
- Digitalización de ilustraciones técnicas: gracias a la preservación de trazos finos y coordenadas, puede redibujar diagramas, planos o esquemas con texto pequeño.
- Generación de activos web: integrado en pipelines de diseño, produce SVG listos para insertar en páginas web sin dependencia de APIs externas.
- Procesamiento local en Apple Silicon: la cuantización MLX permite ejecutar la conversión en un Mac sin enviar imágenes a servicios en la nube, útil por privacidad de datos.
- Automatización de catálogos gráficos: conversión por lotes de fotografías o ilustraciones a SVG para catálogos, manuales o documentación.
- Prototipado de herramientas de edición vectorial: el modelo sirve como motor de conversión en aplicaciones de edición que requieren SVG estructurado como salida intermedia.
- Investigación en generación multimodal: base para experimentos sobre compresión visual y decodificación MoE en tareas de larga secuencia.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización respecto a BF16 en mlx-vlm 0.8.1, sobre ocho imágenes de validación (9.066 tokens SVG con la imagen en contexto; la foto SVG truncada a sus primeros 4.000 tokens):

| Cuantizacion | Tamano | KL media | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29% | 8/8 |
| Xylolabs MLX 6-bit | 3,32 GB | 0,006358 | 95,94% | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,010589 | 95,21% | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,030217 | 92,76% | 8/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card menciona métricas renderizadas de SSIM y PSNR en BENCHMARKS.md, pero no se incluyen sus valores en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repositorio ocupa 3,9 GB en pesos MLX 8-bit, por lo que se requiere al menos esa cantidad de memoria unificada más el overhead de inferencia.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (serie M); no se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para cargar 3,9 GB de pesos más el estado de inferencia.
- Opciones de despliegue: mlx-vlm 0.8.1 con el script unlimited_svg_mlx.py incluido en el repositorio; requiere el comando `pip install mlx-vlm==0.8.1 pillow`.
- Latencia y throughput: no disponibles; la model card afirma generación sostenida más allá de 10.000 tokens sin cifras concretas.
- Preprocesado: el script aplana la transparencia sobre blanco, aplica orientación EXIF, rellena a una vista de 2048 x 2048 sobre gris (127, 127, 127) con remuestreo bicúbico, usa el prompt `<image> SVG:` y ejecuta el codificador visual y el proyector en float32. Baidu sugiere `--temperature 0.6` para fotografías.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Unlimited-SVG-MLX-8bit | MoE, ~0,5B activos (totales no disponibles) | no disponible; >10.000 tokens de salida | MIT | Hugging Face, MLX |
| Xylolabs/Unlimited-SVG-MLX-6bit | MoE, ~0,5B activos | no disponible | MIT | Hugging Face, MLX |
| Xylolabs/Unlimited-SVG-MLX-4bit | MoE, ~0,5B activos | no disponible | MIT | Hugging Face, MLX |
| baidu/Unlimited-SVG (BF16) | MoE, ~0,5B activos | no disponible | MIT | Hugging Face, ModelScope |

Las variantes MLX difieren en tamaño (3,92 GB, 3,32 GB y 2,71 GB) y en fidelidad frente a BF16 (KL de 0,005305, 0,006358 y 0,030217 respectivamente, con 96,29%, 95,94% y 92,76% de acuerdo top-1). No se dispone de comparación con otros modelos de vectorización de imagen a SVG en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado; el modelo puede generar SVG que no correspondan fielmente a la imagen de entrada, aunque la model card reporta 8/8 SVG válidos en la validación.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; la longitud de contexto no está documentada explícitamente.
- Restricciones de licencia: licencia MIT, compatible con uso comercial según los términos de la licencia.
- Caveats para producción: requiere mlx-vlm 0.8.1 y el script incluido en el repositorio; está orientado a hardware Apple Silicon (MLX), no a GPU NVIDIA; el codificador visual y el proyector se ejecutan en float32, lo que añade coste de memoria; la cuantización 8-bit introduce una divergencia KL de 0,005305 respecto a BF16; el recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio GitHub de Baidu: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Variante 6-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit
- Variante 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Métricas: BENCHMARKS.md y accuracy-by-size.csv en el repositorio del modelo
