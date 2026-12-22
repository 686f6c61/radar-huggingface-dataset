# Xylolabs/Unlimited-SVG-MLX-4bit

## Resumen

Unlimited-SVG-MLX-4bit es una cuantización en 4 bits para MLX del modelo baidu/Unlimited-SVG, un modelo multimodal de Baidu que convierte una imagen de entrada en un SVG estructurado y editable. El modelo original está construido sobre DeepSeek-OCR y emplea una arquitectura de mezcla de expertos (MoE) con unos 0,5B de parámetros activos por token, junto con DeepEncoder, que comprime una imagen de 2048 x 2048 en solo 1024 tokens de visión.

La relevancia de esta versión concreta radica en que permite ejecutar el modelo en hardware Apple Silicon mediante la librería mlx-vlm, reduciendo el tamaño del repositorio a 2,7 GB gracias a una cuantización mixta: 4 bits afines (grupo 64) en los expertos enrutados, 8 bits en atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida, y BF16 en el codificador de visión, proyector, router y normalizaciones.

El caso de uso principal es la vectorización automática de imágenes complejas: generar SVG completos puede superar los 10.000 tokens, un régimen de contexto largo donde los modelos grandes se vuelven lentos. La combinación de un prefijo visual mínimo y un cálculo activo disperso permite sostener la generación en tiempo real más allá de esa longitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal basada en DeepSeek-OCR (DeepEncoder + mezcla de expertos) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | ~0,5B por token (según el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (grupo 64) en expertos enrutados; 8-bit affine (grupo 64) en atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida; BF16 en codificador de visión, proyector, router y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG se apoya en DeepSeek-OCR y combina dos componentes. En la entrada, DeepEncoder comprime una imagen completa de 2048 x 2048 en 1024 tokens de visión, preservando detalles finos como texto pequeño, trazos finos y coordenadas espaciales exactas. En la decodificación, una arquitectura MoE activa aproximadamente 0,5B de parámetros por token, lo que reduce el coste computacional durante generaciones largas de SVG.

Esta versión de Xylolabs es una cuantización del modelo base (relación `quantized`), no un reentrenamiento. La conversión aplica precisión reducida de forma selectiva: los expertos enrutados, que concentran la mayor parte de los parámetros, se cuantizan a 4 bits, mientras que las capas más sensibles (atención, expertos compartidos, embeddings, cabeza de salida) se mantienen a 8 bits, y el codificador de visión, el proyector, el router y las normas permanecen en BF16. Los detalles de los cambios de conversión se documentan en el archivo NOTICE del repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de SVG a partir de imágenes (pipeline image-text-to-text): una imagen entra y sale un SVG estructurado y editable.
- Manejo de imágenes de alta resolución (2048 x 2048) comprimidas a 1024 tokens de visión, con preservación de texto pequeño, trazos finos y coordenadas espaciales.
- Generación de secuencias largas: sostiene la generación más allá de 10.000 tokens, suficiente para SVG complejos.
- Conversacional: el tag del repositorio indica pipeline conversacional.
- Capacidad multimodal de visión: codificador de visión en BF16 dentro de la cuantización.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento.

## Casos de uso

- Vectorización de logotipos e iconos: el modelo convierte una imagen raster de un logotipo en un SVG editable que puede retocarse en Illustrator, Inkscape o Figma, aprovechando la preservación de trazos finos y coordenadas del DeepEncoder.
- Digitalización de diagramas técnicos y esquemas: al mantener texto pequeño y relaciones espaciales, es adecuado para convertir diagramas de arquitectura, esquemas de circuitos o mapas mentales en SVG escalables.
- Recreación de ilustraciones para web: genera SVG ligeros y escalables para sitios web, reduciendo el peso frente a imágenes raster y permitiendo animación CSS posterior.
- Conversión de gráficos de documentación técnica: transforma capturas de gráficos y tablas en SVG editables para manuales y documentación, con la ventana de contexto larga necesaria para figuras complejas.
- Prototipado de assets en pipelines de diseño: integrado en un flujo local sobre Apple Silicon vía mlx-vlm, permite generar borradores SVG de forma automática antes de la revisión humana.
- Extracción de estructuras vectoriales de fotografías o capturas: con temperatura recomendada de 0,6 para fotografías, puede producir representaciones SVG estilizadas de imágenes complejas para usar como base de ilustración.
- Procesamiento por lotes en local: al caber en 2,7 GB y ejecutarse con MLX, es viable procesar carpetas de imágenes en un Mac sin depender de servicios en la nube.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs comparan la cuantización con el modelo en BF16 en mlx-vlm 0.8.1 sobre ocho imágenes reservadas (9.066 tokens SVG con la imagen en contexto; la foto SVG truncada a sus primeros 4.000 tokens). La columna "SVG válido" cuenta salidas greedy que cierran `` y parsean como XML.

| Cuantizacion | Tamano | KL medio | Top-1 | SVG valido |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29% | 8/8 |
| Xylolabs MLX 6-bit | 3,32 GB | 0,006358 | 95,94% | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,010589 | 95,21% | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,030217 | 92,76% | 8/8 |

La versión de 4 bits mantiene un 92,76% de acuerdo top-1 con BF16 y un 8/8 de SVG válidos, con una divergencia KL de 0,030217. Los datos completos de métricas y SSIM/PSNR renderizados están en BENCHMARKS.md y accuracy-by-size.csv del repositorio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,7 GB en disco; la inferencia en MLX requiere memoria unificada de Apple Silicon, no VRAM dedicada de GPU.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA/AMD.
- Cabe en equipos consumer de Apple: Mac con chip M-series con al menos 8 GB de memoria unificada; se recomienda 16 GB o más para margen durante la generación de secuencias largas.
- Despliegue: librería mlx-vlm 0.8.1 junto con el script `unlimited_svg_mlx.py` del repositorio. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo base afirma sostener generación en tiempo real más allá de 10.000 tokens gracias a los ~0,5B de parámetros activos, pero no se publican cifras concretas para esta cuantización.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Tamano repo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Unlimited-SVG-MLX-4bit | ~0,5B | no disponible | 2,71 GB | MIT | Hugging Face (MLX) |
| Xylolabs/Unlimited-SVG-MLX-8bit | ~0,5B | no disponible | 3,92 GB | MIT | Hugging Face (MLX) |
| baidu/Unlimited-SVG (BF16) | ~0,5B | no disponible | no disponible | MIT | Hugging Face, ModelScope |

Las tres variantes comparten arquitectura y licencia; difieren en precisión, tamaño y fidelidad respecto a BF16 (KL de 0,030217 en 4 bits frente a 0,005305 en 8 bits). No se dispone de información sobre modelos comparables de otros autores en la misma tarea (imagen a SVG) dentro de la información proporcionada.

## Limitaciones y advertencias

- Alucinación: como todo modelo generativo, puede producir SVG con elementos inexistentes en la imagen o con coordenadas imprecisas; la métrica de SVG válido (8/8) solo garantiza XML bien formado, no fidelidad visual.
- Degradación por cuantización: la versión de 4 bits reduce el acuerdo top-1 al 92,76% frente al 96,29% de 8 bits; para máxima fidelidad conviene usar 6 u 8 bits.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: no se especifican idiomas soportados; el prompt de ejemplo es en inglés (`<image> SVG:`).
- Restricción de plataforma: requiere MLX y Apple Silicon; no es ejecutable en GPU NVIDIA/AMD con las herramientas documentadas.
- Contexto: la longitud máxima de contexto no está documentada; el ejemplo de la model card trunca la foto SVG a 4.000 tokens, lo que sugiere límites prácticos en imágenes muy complejas.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE con los cambios de conversión.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio GitHub de Baidu: https://github.com/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-4bit/
- Librería mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de conversión de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
