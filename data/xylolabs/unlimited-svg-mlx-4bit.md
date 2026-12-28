# Xylolabs/Unlimited-SVG-MLX-4bit

## Resumen

Unlimited-SVG-MLX-4bit es una cuantización en 4 bits del modelo multimodal Unlimited-SVG de Baidu, realizada por Xylolabs para su uso con la librería `mlx-vlm` en Apple Silicon. El modelo resuelve la tarea de image-to-SVG: recibe una imagen y genera un SVG estructurado y editable, incluyendo casos complejos que pueden exceder los 10.000 tokens de salida.

Está construido sobre DeepSeek-OCR y emplea una arquitectura MoE (mixture of experts) con solo 0,5B parámetros activos. El DeepEncoder comprime imágenes de hasta 2048×2048 píxeles en únicamente 1024 tokens visuales, preservando detalles finos como texto pequeño y trazos delgados. La cuantización 4-bit de Xylolabs aplica cuantización affine de 4 bits (grupo 64) a los expertos enrutados, 8 bits a atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida, y mantiene BF16 en el codificador de visión, proyector, router y normalizaciones.

Es relevante ahora porque permite ejecutar en hardware Apple un modelo que originalmente tendría requisitos de memoria considerablemente mayores, con un tamaño de repositorio de 2,7 GB y métricas de fidelidad verificadas frente a la versión BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en DeepSeek-OCR (vision encoder + projector + transformer MoE) |
| Parametros totales | no disponible |
| Parametros activos | 0,5B (según model card de baidu/Unlimited-SVG) |
| Longitud de contexto | no disponible (el modelo puede generar más de 10.000 tokens SVG) |
| Tipos de cuantizacion | 4-bit affine grupo 64 (expertos enrutados), 8-bit affine grupo 64 (atención, expertos compartidos, primera capa densa, embeddings, cabeza de salida), BF16 (encoder de visión, proyector, router, normas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG está construido sobre DeepSeek-OCR. Utiliza una arquitectura MoE con 0,5B parámetros activos. El componente DeepEncoder comprime una imagen completa de 2048×2048 píxeles en 1024 tokens de visión, preservando texto pequeño, trazos finos y detalles exactos. El pipeline es image-text-to-text: entra una imagen y sale un SVG estructurado y editable.

La cuantización de Xylolabs es selectiva: los expertos enrutados se cuantizan a 4 bits con cuantización affine y grupo de 64, mientras que atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida usan 8 bits, y el encoder de visión, proyector, router y normas permanecen en BF16. La conversión se apoya en `mlx-vlm` 0.8.1. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de SVG a partir de imágenes (image-text-to-text).
- Conversión de imágenes complejas a SVG estructurado y editable, con soporte para salidas que superan los 10.000 tokens.
- Procesamiento de imágenes de alta resolución: el DeepEncoder comprime 2048×2048 píxeles en 1024 tokens visuales.
- Preservación de detalles finos: texto pequeño, trazos delgados y detalles exactos.
- Capacidad conversacional (tag `conversational`).
- No se dispone de información sobre tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking o audio.

## Casos de uso

- Vectorización de logotipos e iconos: el modelo convierte una imagen rasterizada de un icono o logotipo en un SVG editable, aprovechando la compresión de 2048×2048 a 1024 tokens del DeepEncoder para mantener trazos finos.
- Recreación de ilustraciones y diagramas técnicos: permite generar SVG de diagramas con texto pequeño legible, útil para documentación técnica y esquemas.
- Digitalización de infografías y carteles: dado que el modelo puede manejar trazos y texto pequeño, se presta a convertir infografías en SVG reutilizables en diseño web.
- Generación de activos vectoriales para front-end: un pipeline que tome capturas de diseño y produzca SVG limpios que los desarrolladores puedan incrustar en aplicaciones web.
- Conversión de fotografías a SVG estilizado: la model card sugiere usar `--temperature 0.6` para fotografías, indicando que admite inputs fotográficos.
- Herramientas creativas sobre Apple Silicon: ejecutable localmente con MLX en Mac, adecuado para integraciones en flujos de diseño sin depender de servidores externos.

## Benchmarks y rendimiento

La model card proporciona métricas de precisión de la cuantización respecto a BF16 en `mlx-vlm` 0.8.1 sobre ocho imágenes de validación (9.066 tokens SVG con la imagen en contexto; la fotografía SVG se trunca a sus primeros 4.000 tokens). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantización | Tamaño | KL medio | Top-1 | SVG válidos |
|---|---:|---:|---:|---:|
| MLX 8-bit | 3,92 GB | 0,005305 | 96,29% | 8/8 |
| MLX 6-bit | 3,32 GB | 0,006358 | 95,94% | 8/8 |
| MLX 5-bit | 3,01 GB | 0,010589 | 95,21% | 8/8 |
| **MLX 4-bit** | 2,71 GB | 0,030217 | 92,76% | 8/8 |

## Requisitos de hardware

- El repositorio ocupa 2,7 GB, lo que corresponde al tamaño de los pesos cuantizados en 4 bits.
- Diseñado para hardware Apple Silicon mediante la librería `mlx` y `mlx-vlm` 0.8.1; no es directamente ejecutable en GPU NVIDIA con vLLM o TGI.
- No se dispone de datos sobre VRAM exacta ni sobre el modelo en otros formatos.
- Opciones de despliegue: `mlx-vlm` 0.8.1, con el script `unlimited_svg_mlx.py` incluido en el repositorio. No se indica soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponiblesson.
- Requiere `pip install mlx-vlm==0.8.1 pillow`. El script aplana transparencia sobre blanco, aplica orientación EXIF, rellena a una vista de 2048×2048 sobre gris (127,127,127) con remuestreo bicúbico, y ejecuta encoder y proyector en float32.

## Comparativa con modelos similares

| Modelo | Tamaño | KL medio | Top-1 | SVG válidos | Licencia |
|---|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29% | 8/8 | MIT |
| Xylolabs MLX 6-bit | 3,32 GB | 0,006358 | 95,94% | 8/8 | MIT |
| Xylolabs MLX 5-bit | 3,01 GB | 0,010589 | 95,21% | 8/8 | MIT |
| **Xylolabs MLX 4-bit** | 2,71 GB | 0,030217 | 92,76% | 8/8 | MIT |

Las alternativas en la misma familia son las cuantizaciones 5-bit, 6-bit y 8-bit del mismo modelo publicadas por Xylolabs. La 4-bit es la más pequeña y la que mayor divergencia KL presenta (0,030217) y menor top-1 (92,76%), aunque mantiene 8/8 SVG válidos.

## Limitaciones y advertencias

- La versión 4-bit presenta una divergencia KL media de 0,030217 y un top-1 de 92,76%, inferior a las variantes de mayor precisión de la misma familia.
- Requiere `mlx-vlm` 0.8.1 y el script `unlimited_svg_mlx.py`; no funciona con el pipeline estándar de transformers.
- Depende de Apple Silicon; no se documenta ejecución en GPU NVIDIA.
- Las métricas se basan en solo ocho imágenes de validación, lo que limita la generalización de las cifras.
- La fotografía SVG de la evaluación se trunca a sus primeros 4.000 tokens, lo que puede indicar limitaciones en la longitud de salida para ciertas imágenes.
- No se dispone de información sobre sesgos, riesgos de alucinación, limitaciones de contexto o de idioma.
- La licencia es MIT, permitiendo uso comercial, pero deben revisarse el archivo LICENSE y NOTICE de la conversión para conocer los cambios realizados.

## Enlaces

- [Xylolabs/Unlimited-SVG-MLX-4bit](https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit)
- [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-4bit/)
- [Neywa-Labs/mlx-vlm](https://github.com/Neywa-Labs/mlx-vlm)
- [Repositorio GitHub de Unlimited-SVG](https://github.com/baidu/Unlimited-SVG)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU)
- [ModelScope](https://modelscope.cn/models/baidu/Unlimited-SVG)
- [Blog de Unlimited-SVG](https://Unlimited-SVG.github.io)
- [Xylolabs MLX 8-bit](https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit)
- [Xylolabs MLX 6-bit](https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit)
- [Xylolabs MLX 5-bit](https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit)
- [Repositorio de conversión Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
