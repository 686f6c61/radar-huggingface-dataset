# Xylolabs/Unlimited-SVG-MLX-8bit

## Resumen

Unlimited-SVG-MLX-8bit es una conversión cuantizada en 8 bits para la librería MLX del modelo multimodelo baidu/Unlimited-SVG, desarrollado por Baidu. Resuelve la conversión de imagen a SVG estructurado y editable: entra una imagen y sale un archivo SVG completo, con trazos, texto y coordenadas exactas. Su relevancia radica en que demuestra que una tarea de contexto extremadamente largo (más de 10.000 tokens SVG por imagen compleja) se puede abordar con un modelo MoE de solo 0,5B parámetros activos.

Se trata de una cuantización afín de 8 bits (grupo 64) aplicada a las capas lineales del decodificador, embeddings y cabeza de salida, manteniendo BF16 en el codificador de visión, el proyector, el router de expertos y las capas de normalización. La versión 8 bits ocupa 3,92 GB y se distribuye en formato MLX safetensors, pensada para ejecutarse en Apple Silicon mediante mlx-vlm.

Esta ficha describe la conversión de Xylolabs sobre el modelo base de Baidu, con licencia MIT. La versión 8 bits logra una divergencia KL media de 0,005305 y un 96,29% de acuerdo top-1 frente al modelo BF16, generando SVG válidos en 8 de cada 8 imágenes evaluadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE basado en DeepSeek-OCR (codificador de visión DeepEncoder + decodificador MoE) |
| Parámetros totales | no disponible |
| Parámetros activos | 0,5B (según el autor del modelo base) |
| Longitud de contexto | no disponible (menciona régimen de >10.000 tokens SVG) |
| Tipos de cuantización | 8 bits afín, grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base, baidu/Unlimited-SVG, se construye sobre DeepSeek-OCR como arquitectura multimodal. En la entrada, el codificador de visión DeepEncoder comprime una imagen de 2048x2048 píxeles en 1024 tokens de visión, preservando texto pequeño, trazos finos y coordenadas espaciales exactas. El decodificador es un MoE con 0,5B parámetros activos, lo que permite generar secuencias SVG largas sin el coste computacional de modelos densos grandes.

La conversión de Xylolabs aplica cuantización de 8 bits afín (grupo 64) a las capas lineales del decodificador, embeddings y cabeza de salida, dejando en BF16 el codificador de visión, el proyector, el router de expertos y las normas. El script `unlimited_svg_mlx.py` ejecuta el codificador de visión y el proyector en float32, aplica orientación EXIF, rellena a 2048x2048 sobre gris (127,127,127) y usa el prompt `<image> SVG:`. Baidu recomienda temperatura 0,6 para fotografías.

No consta información detallada sobre tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO, dado que la model card solo describe el modelo base de forma general.

## Capacidades

- Generación de SVG completo a partir de una imagen (image-text-to-text): traza contornos, texto, formas y coordenadas exactas.
- Codificación visual eficiente: comprime imágenes 2048x2048 en 1024 tokens de visión.
- Manipulación de contexto largo para generar SVG de más de 10.000 tokens.
- Modelo conversacional/base (tag `conversational`) apto para prompting multimodal.
- No se documenta soporte de tool calling ni de agentes multi-paso más allá del prompt de arranque para agentes de código.
- No se documentan capacidades de visión general, audio u otras modalidades fuera de la conversión imagen-SVG.

## Casos de uso

- Vectorización de logotipos y marcas: introducir un PNG del logotipo y obtener un SVG editable con formas y texto reconocible, aprovechando la compresión de 1024 tokens y la fidelidad de trazos finos.
- Reconstrucción de diagramas técnicos: convertir planos o esquemas en SVG editable para editores vectoriales, útil en documentación técnica donde se requiere trimado de trazos y coordenadas precisas.
- Digitalización de texto en imágenes: el modelo reconoce texto pequeño gracias al codificador de visión, permitiendo extraer rótulos de carteles o capturas como texto SVG.
- Generación de iconografía a partir de fotografías o bocetos: con temperatura recomendada de 0,6 para fotografías, se obtienen vectores utilizables en interfaces.
- Automatización en pipelines de diseño: integrar mlx-vlm 0.8.1 en herramientas de diseño para convertir recursos raster a SVG en lote, con la cuantización 8 bits reduciendo memoria a 3,92 GB.
- Prototipado en Apple Silicon: desarrolladores en Mac pueden ejecutar la conversión localmente sin GPU dedicada, dado que el modelo usa MLX y cabe en memoria unificada.
- Evaluación rápida de conversiones SVG: usar los scripts de métricas KL y SSIM/PSNR del repo para comparar la fidelidad de distintas cuantizaciones (8, 6, 5 y 4 bits) en un flujo de selección.

## Benchmarks y rendimiento

Métricas de cuantización en mlx-vlm 0.8.1 sobre ocho imágenes de evaluación (9.066 tokens SVG, con la foto truncada a 4.000 tokens), comparando el 8 bits con otras cuantizaciones del mismo autor:

| Cuantización | Tamaño | KL media | Top-1 | SVG válido |
|---|---:|---:|---:|---:|
| MLX 8-bit (este modelo) | 3,92 GB | 0,005305 | 96,29% | 8/8 |
| MLX 6-bit | 3,32 GB | 0,006358 | 95,94% | 8/8 |
| MLX 5-bit | 3,01 GB | 0,010589 | 95,21% | 8/8 |
| MLX 4-bit | 2,71 GB | 0,030217 | 92,76% | 8/8 |

No se han publicado resultados de benchmarks de tareas generales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 3,92 GB en 8 bits; la inferencia añade overhead de activaciones y procesamiento float32 en visión, no cuantificado en la model card.
- GPU recomendadas: el modelo usa MLX, orientado a Apple Silicon (chips M-series). No se documentan GPUs NVIDIA (A100, H100, RTX 4090) para esta conversión concreta.
- Cabe en GPU consumer: sí, en equipos Apple Silicon con memoria unificada suficiente para 3,92 GB de pesos más overhead.
- Opciones de despliegue: mlx-vlm 0.8.1 con el script `unlimited_svg_mlx.py` incluido en el repo; se descarga con `hf download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | KL | Top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Xylolabs MLX 8-bit | 8 bits | 3,92 GB | 0,005305 | 96,29% | MIT | Hugging Face |
| Xylolabs MLX 6-bit | 6 bits | 3,32 GB | 0,006358 | 95,94% | MIT | Hugging Face |
| Xylolabs MLX 5-bit | 5 bits | 3,01 GB | 0,010589 | 95,21% | MIT | Hugging Face |
| Xylolabs MLX 4-bit | 4 bits | 2,71 GB | 0,030217 | 92,76% | MIT | Hugging Face |

No se dispone de comparativas con otros modelos de image-to-SVG en la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos; al ser un modelo multimodal entrenado probablemente con datos web, se esperan sesgos no cuantificados.
- Riesgo de alucinación: el prompt debe seguir el formato `<image> SVG:`; la fidelidad depende de la imagen (textos pequeños y trazos finos son el punto crítico) y del modo greedy frente a muestreo.
- Longitud de contexto: la model card menciona un régimen de más de 10.000 tokens SVG, pero no publica la ventana máxima exacta; la evaluación truncó la foto a 4.000 tokens.
- Idiomas: no disponibles; la extracción de texto en imágenes en idiomas distintos del entrenado no está garantizada.
- Licencia MIT permite uso comercial, pero la conversión debe respetar el NOTICE y la licencia del modelo base baidu/Unlimited-SVG.
- El alcance del recuento de parámetros está sin verificar; no se deben inferir tamaños de pesos o VRAM a partir de él.
- Requiere mlx-vlm 0.8.1 y el script `unlimited_svg_mlx.py`; no funciona con librerías estándar de HF Transformers sin adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio del modelo base: https://github.com/baidu/Unlimited-SVG
- Blog de Unlimited-SVG: https://Unlimited-SVG.github.io
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Recursos de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benckmarks del repo (BENCHMARKS.md): https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit/blob/main/BENCHMARKS.md
- Métricas por tamaño (accuracy-by-size.csv): https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit/blob/main/accuracy-by-size.csv
