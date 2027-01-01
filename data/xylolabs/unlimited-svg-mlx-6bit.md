# Xylolabs/Unlimited-SVG-MLX-6bit

## Resumen

Unlimited-SVG-MLX-6bit es una cuantización en 6 bits para el framework MLX del modelo baidu/Unlimited-SVG, desarrollada por Xylolabs. El modelo base es un sistema multimodal de tipo imagen-a-texto (image-text-to-text) especializado en la conversión de imágenes a SVG: recibe una imagen como entrada y genera código SVG como salida. La arquitectura es de tipo MoE (mixture of experts) y está basada en deepseekocr según las etiquetas del repositorio.

La relevancia de esta versión cuantizada radica en que reduce el peso del repositorio a 3,3 GB (frente a 3,92 GB en 8 bits), haciendo viable la inferencia en hardware Apple Silicon mediante MLX. Según las métricas publicadas por el autor, la cuantización a 6 bits mantiene un 95,97 % de acuerdo top-1 y 8/8 salidas SVG válidas respecto al modelo en BF16, con una divergencia KL media de 0,011779.

La ficha se centra en esta versión cuantizada publicada por Xylolabs, que requiere mlx-vlm 0.8.1 y un script específico de inferencia incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), basada en deepseekocr |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (grupo 64) en expertos enrutados; 8-bit affine (grupo 64) en atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida; BF16 en codificador de visión, proyector, router de expertos y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG emplea una arquitectura MoE multimodal con codificador de visión, proyector y un decodificador de lenguaje de tipo transformer (según las etiquetas deepseekocr y moe). El pipeline es image-text-to-text: la imagen se procesa con el codificador de visión, se proyecta al espacio del decodificador y este genera tokens SVG auto-regresivamente bajo el prompt `<image> SVG:`.

Esta versión de Xylolabs no entrenó el modelo, sino que aplicó cuantización post-entrenamiento con esquemas mixtos: 6 bits afines (grupo 64) para los expertos enrutados, 8 bits afines (grupo 64) para atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida, y precisión BF16 para el codificador de visión, el proyector, el router de expertos y las normas. El autor indica que las métricas de exactitud se midieron frente a la versión BF16 en mlx-vlm 0.8.1 sobre ocho imágenes reservadas (9.174 tokens SVG con imagen en contexto; el SVG de fotografía truncado a sus primeros 4.000 tokens). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de código SVG a partir de imágenes (image-to-SVG).
- Comprensión visual multimodal mediante codificador de visión con proyector.
- Generación auto-regresiva de SVG completo, con cierre `` y XML válido en 8 de 8 salidas codiciosas evaluadas.
- Procesamiento de tres canales con gestión de transparencia (aplanado sobre blanco) y orientación EXIF.
- Ajuste de imágenes a una vista de 2048×2048 con relleno gris (127, 127, 127) y remuestreo bicúbico.
- Inferencia con control de temperatura (el autor recomienda 0,6 para fotografías).
- Resto de capacidades conversacionales, tool calling o agentes multimodales: no disponibles en la información proporcionada.

## Casos de uso

- Vectorización automatizada de logotipos e iconos: el modelo permite convertir activos raster en SVG editable para su uso en pipelines de diseño web, manteniendo la imagen en el contexto durante la generación.
- Generación de ilustraciones vectoriales en flujos de producción: integrable en scripts de línea de comandos que reciben una imagen y producen un SVG, con opciones de temperatura para controlar la fidelidad frente a la creatividad.
- Prototipado rápido de contenido para marcas: conversión de bocetos rasterizados a SVG para su posterior ajuste manual en editores vectoriales, aprovechando el cierre y validación XML de las salidas.
- Automatización de documentación técnica: generación de diagramas SVG desde capturas de pizarra o fotografías de papel, útiles para informes y manuales reproducibles.
- Digitalización de patrimonio gráfico: conversión de fotografías de acabados artísticos a SVG como paso previo a la reimpresión o archivo, con la puntualización del autor de usar temperatura 0,6 en fotografías.
- Experimentación en investigación sobre image-to-SVG: uso del modelo como referencia comparativa contra el benchmark Unlimited SVG Bench (500 imágenes y 22.796 comprobaciones), al habilitar MLX la ejecución en portátiles Apple Silicon sin GPU dedicada.
- Puntos de integración para herramientas de diseño asistido: invocables desde un script Python con mlx-vlm 0.8.1, lo que permite incorporar la conversión como paso de un pipeline mayor de publicación de contenido.

## Benchmarks y rendimiento

Métricas publicadas por el autor de la cuantización frente a BF16 en mlx-vlm 0.8.1 sobre ocho imágenes reservadas (9.174 tokens SVG; SVG de fotografía truncado a 4.000 tokens):

| Cuantizacion | Tamaño | KL media | Top-1 | SVG valido |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,010599 | 96,29 % | 8/8 |
| **Xylolabs MLX 6-bit** | 3,32 GB | 0,011779 | 95,97 % | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,016969 | 95,24 % | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,045011 | 93,31 % | 8/8 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni del benchmark propio Unlimited SVG Bench aplicados a esta versión cuantizada. El autor enlaza métricas completas y SSIM/PSNR renderizados en BENCHMARKS.md y accuracy-by-size.csv del repositorio.

## Requisitos de hardware

- Tamaño del repositorio: 3,3 GB (pesos en 6 bits mezclados con capas en BF16 y 8 bits).
- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los pesos permite deducir un consumo mínimo del orden de 3-4 GB, aunque no se especifica en la información proporcionada.
- GPU recomendadas: el modelo está preparado exclusivamente para MLX (Apple Silicon). No hay soporte documentado para CUDA ni para GPUs como A100, H100 o RTX 4090.
- Ejecución en GPU de consumo: MLX está orientado a Apple Silicon; no se confirma compatibilidad con GPUs de consumo NVIDIA o AMD.
- Opciones de despliegue: mlx-vlm 0.8.1 con el script `unlimited_svg_mlx.py` incluido en el repositorio; el autor indica que el codificador de visión y el proyector se ejecutan en float32. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamaño | KL media | Top-1 | SVG valido | Licencia | Plataforma |
|---|---|---:|---:|---:|---:|---|---|
| Xylolabs Unlimited-SVG-MLX-8bit | 8-bit | 3,92 GB | 0,010599 | 96,29 % | 8/8 | MIT | MLX (Apple Silicon) |
| **Xylolabs Unlimited-SVG-MLX-6bit** | 6-bit | 3,32 GB | 0,011779 | 95,97 % | 8/8 | MIT | MLX (Apple Silicon) |
| Xylolabs Unlimited-SVG-MLX-5bit | 5-bit | 3,01 GB | 0,016969 | 95,24 % | 8/8 | MIT | MLX (Apple Silicon) |
| Xylolabs Unlimited-SVG-MLX-4bit | 4-bit | 2,71 GB | 0,045011 | 93,31 % | 8/8 | MIT | MLX (Apple Silicon) |

La 6-bit ofrece un equilibrio entre el tamaño (3,32 GB) y la fidelidad respecto a BF16: mantiene 8/8 salidas SVG válidas y pierde 0,32 puntos de top-1 frente a la 8-bit, con un tamaño un 15 % menor. No se dispone de comparativas con modelos de conversión imagen-a-SVG alternativos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una divergencia KL media de 0,011779 y un 4,03 % de tokens con top-1 distinto respecto a la versión BF16; en producción conviene monitorizar la validez estructural de los SVG generados.
- La salida SVG de fotografías se truncó a los primeros 4.000 tokens en la evaluación, por lo que el comportamiento en imágenes complejas con SVG muy largos está menos validado.
- La versión requiere mlx-vlm 0.8.1 y depende del script `unlimited_svg_mlx.py` del repositorio; no hay integración documentada con vLLM, llama.cpp u otros motores de inferencia.
- Solo está disponible para MLX (Apple Silicon); no se ha publicado una ruta equivalente en CUDA, lo que limita su despliegue en clústeres NVIDIA.
- Idiomas soportados no declarados; no se ha documentado el comportamiento multilingüe del prompt ni de las etiquetas SVG generadas.
- El modelo puede alucinar contenido visual o introducir Errores estructurales en XML/SVG; el autor recomienda temperatura 0,6 para fotografías, sin garantía de validez XML en todas las salidas.
- La licencia es MIT tanto en este repositorio como en baidu/Unlimited-SVG, pero el repositorio advierte de que las versiones se actualizaron el 30 de diciembre de 2026 a partir de la actualización de Baidu del 14 de diciembre; descargas previas pueden diferir.
- El recuento de parámetros no está verificado y el autor del repositorio no proporciona el tamaño de parámetros totales ni activos, ni la longitud de contexto.
- Sesgos y riesgos de contenido generado (SVG) no están documentados en la información proporcionada.

## Enlaces

- Hugging Face (repositorio): https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio del proyecto base en GitHub: https://github.com/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Paper arXiv: https://arxiv.org/abs/2612.24780
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Benchmark Unlimited SVG Bench: https://github.com/ernie-research/Unlimited-SVG-Bench
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Versión MLX 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Versión MLX 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Versión MLX 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
