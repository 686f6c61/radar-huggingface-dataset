# Xylolabs/Unlimited-SVG-MLX-6bit

## Resumen

Unlimited-SVG-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo multimodal baidu/Unlimited-SVG, publicada por Xylolabs. El modelo base, desarrollado por Baidu, convierte una imagen de entrada en un SVG estructurado y editable, tarea en la que generar un SVG completo para imágenes complejas puede superar los 10.000 tokens. La versión cuantizada está pensada para ejecutarse con la librería `mlx-vlm` en hardware Apple Silicon.

La cuantización aplica 6 bits afines (grupo de 64) a los expertos enrutados y 8 bits (grupo de 64) a la atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida, manteniendo BF16 en el codificador de visión, proyector, router de expertos y normalizaciones. El repositorio ocupa 3,3 GB y presenta una divergencia KL media de 0,006358 frente al modelo BF16, con un 95,94 % de acuerdo top-1 sobre ocho imágenes de evaluación.

Su relevancia actual reside en que permite ejecutar localmente en equipos Mac una tarea de conversión imagen-a-SVG de contexto largo con una degradación de precisión muy reducida frente a la versión BF16, algo relevante para flujos de diseño y vectorización sin depender de GPUs de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en DeepSeek-OCR, con codificador de visión DeepEncoder y proyector |
| Parametros totales | no disponible |
| Parametros activos | aproximadamente 0,5B por token (según el modelo base) |
| Longitud de contexto | no disponible (el modelo base procesa imágenes de 2048 × 2048 comprimidas a 1024 tokens de visión; las salidas SVG pueden superar los 10.000 tokens) |
| Tipos de cuantizacion | MLX 6 bits afín, grupo 64 (expertos enrutados); 8 bits afín, grupo 64 (atención, expertos compartidos, primera capa densa, embeddings, cabeza de salida); BF16 (codificador de visión, proyector, router, normalizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo base baidu/Unlimited-SVG, de arquitectura Mixture of Experts construida sobre DeepSeek-OCR. En la entrada, el codificador de visión DeepEncoder comprime una imagen completa de 2048 × 2048 en 1024 tokens de visión, preservando texto pequeño, trazos finos y coordenadas espaciales exactas, lo que reduce de forma notable el prefijo visual antes de la decodificación. En la salida, la arquitectura MoE activa únicamente unos 0,5B de parámetros por token, lo que hace viable la generación de secuencias SVG muy largas.

Esta variante concreta ha sido producida por Xylolabs mediante cuantización de los pesos del modelo base (commit `b75458ab68df`) para `mlx-vlm`. Los expertos enrutados se cuantifican a 6 bits y el resto de los componentes a 8 bits o se mantienen en BF16, según los criterios indicados en la model card. No se dispone de información sobre el conjunto de datos de entrenamiento del modelo base, el número de tokens utilizados ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Conversión de imagen a SVG: dada una imagen, genera un SVG estructurado, editable y basado en texto que reconstructa el contenido visual.
- Modelo multimodal de tipo image-text-to-text con tareas conversacionales.
- Preservación de detalles finos en la imagen de entrada, como texto pequeño, trazos finos y coordenadas espaciales exactas, gracias al codificador DeepEncoder.
- Generación de secuencias largas que pueden superar los 10.000 tokens, necesaria para SVG de escenas complejas.
- Uso conversacional con etiqueta de imagen `<image>` y prompt `SVG:`.
- Capacidad de control de muestreo: Baidu recomienda `--temperature 0.6` para fotografías.
- Soporte de tool calling, function calling y capacidades de vision/audio adicionales: no disponible.

## Casos de uso

- Vectorización de logotipos y marcas: el usuario convierte un bitmap a SVG editable para retocar trazos, colores y jerarquía de grupos en una herramienta de diseño vectorial; el modelo mantiene coordenadas espaciales exactas gracias al codificador de visión.
- Digitalización de diagramas técnicos y esquemas: permite extraer componentes, etiquetas y conectores como elementos SVG editables para documentación o planos.
- Recuperación de activos gráficos existentes: a partir de una captura o fotografía de un gráfico, se obtiene un SVG de calidad suficiente como punto de partida para producir recursos de la marca.
- Automatización de pipelines de diseño en CI: la versión 6-bit cabe en un Mac moderno y puede invocarse en scripts para generar variantes de figuras o iconos sin coste de API.
- Prototipado de contenido para sitios web: conversión de ilustraciones o capturas a SVG ligero que se puede incrustar directamente en HTML y editar en CSS.
- Investigación en generación de código estructurado: el modelo es un banco de pruebas para estudiar la generación de lenguajes de marcado largo (más de 10.000 tokens) con MoE y baja activación de parámetros.
- Educación y documentación: conversión de pizarras o gráficos de libros de texto a SVG editable para material didáctico.

## Benchmarks y rendimiento

Datos de cuantización del propio repositorio (media de divergencia KL desde BF16 y acuerdo top-1 en `mlx-vlm` 0.8.1 sobre ocho imágenes reservadas, 9.066 tokens SVG con la imagen en contexto; el SVG de una fotografía se trunca a sus primeros 4.000 tokens; "SVG válido" cuenta salidas greedy que cierran `` y se parsean como XML):

| Cuantización | Tamaño | KL media | Top-1 | SVG válido |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29 % | 8/8 |
| **Xylolabs MLX 6-bit** | 3,32 GB | 0,006358 | 95,94 % | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,010589 | 95,21 % | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,030217 | 92,76 % | 8/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/espacio de memoria: el repositorio pesa 3,3 GB en pesos cuantizados a 6 bits; la inferencia con `mlx-vlm` requiere además memoria para el codificador de visión (ejecutado en float32 según el script de referencia), el proyecto y las cachés KV para secuencias SVG largas, por lo que el consumo real será superior a los 3,3 GB de pesos.
- GPU recomendadas: no se especifican GPU de NVIDIA ni AMD; el modelo está diseñado para Apple Silicon con MLX y `mlx-vlm` 0.8.1.
- Cabe en consumer: sí, previsiblemente en Mac con Apple Silicon con memoria unificada suficiente (al menos 8-16 GB considerando overhead), aunque no se publica un requisito mínimo explícito.
- Opciones de despliegue: `mlx-vlm` 0.8.1 con el script `unlimited_svg_mlx.py` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles. El script de referencia aplica preprocesado específico: aplanado de transparencia sobre blanco, orientación EXIF, padding a 2048 × 2048 sobre gris (127, 127, 127) con remuestreo bicúbico, prompt `<image> SVG:` y codificador de visión/proyector en float32.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Unlimited-SVG-MLX-6bit | 3,32 GB | no disponible | KL 0,006358; top-1 95,94 % (vs BF16) | MIT | Hugging Face, MLX |
| Unlimited-SVG-MLX-8bit | 3,92 GB | no disponible | KL 0,005305; top-1 96,29 % | MIT | Hugging Face, MLX |
| Unlimited-SVG-MLX-4bit | 2,71 GB | no disponible | KL 0,030217; top-1 92,76 % | MIT | Hugging Face, MLX |
| baidu/Unlimited-SVG | no disponible | no disponible | Modelo base BF16 de referencia | MIT | Hugging Face, ModelScope, demo en HF Spaces |

No se dispone de datos de otros modelos comparables de conversión imagen-a-SVG en la información proporcionada.

## Limitaciones y advertencias

- Existe una pérdida de precisión respecto al modelo BF16 (KL media 0,006358; acuerdo top-1 del 95,94 %), cuantificada sobre ocho imágenes, una muestra reducida.
- La evaluación de validez SVG se hizo con una de las imágenes truncada a 4.000 tokens, no con la salida completa.
- El modelo está orientado a entornos Apple Silicon con `mlx-vlm`; no es directamente desplegable en vLLM ni llama.cpp sin conversión.
- La licencia MIT (heredada del modelo base) permite uso comercial, pero los modelos derivados deben cumplir el aviso NOTICE del repositorio sobre cambios de conversión.
- Riesgo de alucinación y sesgos: no disponible; no se han publicado análisis específicos.
- Idiomas soportados: no disponible; no hay garantía de multilingüismo en las etiquetas del SVG de salida.
- Requiere preprocesado específico (padding a 2048 × 2048 sobre gris, orientación EXIF, aplanado de transparencia) para reproducir los resultados; sin él la calidad puede degradarse.
- El número de parámetros totales no está publicado y no debe inferirse del tamaño del repo.
- Las recomendaciones de muestreo (`--temperature 0.6` para fotografías) provienen del autor del modelo base y no se han validado en todos los escenarios.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio de código del modelo base: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-6bit/
- Librería mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Versión 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Versión 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Versión 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
