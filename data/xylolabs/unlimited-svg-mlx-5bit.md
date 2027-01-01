# Xylolabs/Unlimited-SVG-MLX-5bit

## Resumen

Unlimited-SVG-MLX-5bit es una cuantización en 5 bits del modelo Baidu Unlimited-SVG, realizada por Xylolabs para su ejecución con la librería MLX de Apple. El modelo original resuelve la tarea de conversión de imágenes a SVG: recibe una imagen y genera un documento SVG vectorial como salida. Esta versión cuantizada reduce el peso del repositorio a 3,0 GB, lo que permite ejecutarlo en hardware Apple Silicon con memoria unificada.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con un codificador visual, etiquetado como deepseekocr en los metadatos. La cuantización aplica precisión de 5 bits (afín, grupo 64) a los expertos enrutados, 8 bits a la atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida, y mantiene BF16 en el codificador visual, proyector, router de expertos y normalizaciones.

La relevancia de esta versión radica en que permite ejecutar localmente en Mac un modelo de conversión de imagen a SVG vectorial de calidad, con una pérdida de fidelidad medida respecto al modelo BF16 de aproximadamente un 0,017 de divergencia KL media y un 95,24 % de acuerdo top-1 en tareas de generación SVG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con codificador visual; etiquetado como deepseekocr |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit afín (grupo 64) en expertos enrutados; 8-bit afín (grupo 64) en atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida; BF16 en codificador visual, proyector, router y normalizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Unlimited-SVG de Baidu emplea una arquitectura transformer de tipo Mixture of Experts con un codificador visual y un proyector que adapta las características visuales al espacio del modelo de lenguaje. Los metadatos lo etiquetan como deepseekocr, lo que sugiere que la arquitectura de backbone sigue el diseño de DeepSeek-OCR. El flujo de inferencia procesa una imagen de entrada, la codifica en un espacio latente visual y genera una secuencia de tokens que corresponden a un documento SVG.

Los detalles concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La cuantización de Xylolabs se realizó específicamente para `mlx-vlm` versión 0.8.1, con el script `unlimited_svg_mlx.py` incluido en el repositorio, que aplica un preprocesado concreto: aplanamiento de transparencia sobre blanco, corrección de orientación EXIF, relleno a una vista de 2048 x 2048 sobre gris (127, 127, 127) con remuestreo bicúbico, y prompt `<image> SVG:`. Baidu recomienda temperatura 0,6 para fotografías.

## Capacidades

- Conversión de imagen a SVG: genera documentos SVG vectoriales a partir de imágenes de entrada.
- Generación estructurada: produce código SVG válido que se puede renderizar como gráfico vectorial.
- Procesamiento multimodal imagen-texto: pipeline image-text-to-text.
- Soporte de código XML/SVG: el modelo genera etiquetas SVG y cierra el documento con ``.
- No dispone de capacidades de tool calling o function calling documentadas.
- No dispone de capacidades de agentes o razonamiento multi-paso documentadas.
- Capacidades multilingües no disponibles en la información.
- No hay modo de razonamiento (thinking mode), visión avanzada ni audio documentados.

## Casos de uso

- Digitalización de logotipos y marcas: el modelo convierte una imagen PNG o JPG de un logotipo en un SVG escalable, útil para equipos de diseño que necesitan reutilizar activos visuales en múltiples resoluciones sin pérdida de calidad.
- Vectorización de iconos para interfaces: a partir de capturas o recursos rasterizados, se generan iconos SVG que se integran directamente en proyectos web o aplicaciones móviles, reduciendo el mantenimiento de assets.
- Automatización de ilustraciones para documentación técnica: se transforman diagramas e ilustraciones rasterizadas en SVG editables, lo que facilita su mantenimiento y localización en documentación de producto.
- Generación de SVG para gráficos de visualización: a partir de imágenes de gráficos o plots, el modelo puede regenerar el código SVG subyacente para su posterior edición programática.
- Conversión de bocetos a vectores para flujos de impresión: un boceto fotografiado se convierte en SVG apto para impresión a gran escala o corte láser, donde los formatos rasterizados no son adecuados.
- Procesamiento local en Apple Silicon: al estar cuantizado para MLX, se puede ejecutar en Mac con memoria unificada (3,0 GB de pesos), lo que permite integrarlo en flujos de trabajo de escritorio sin depender de servicios en la nube.
- Generación de activos SVG para aplicaciones de diseño generativo: el modelo puede servir como componente en pipelines que transforman referencias visuales en código vectorial editable por herramientas de diseño.

## Benchmarks y rendimiento

La información proporcionada incluye métricas de fidelidad respecto al modelo BF16 original, medidas en `mlx-vlm` 0.8.1 sobre ocho imágenes retenidas (9.174 tokens SVG con la imagen en contexto; el SVG de la fotografía se trunca a los primeros 4.000 tokens). Se reportan divergencia KL media, acuerdo top-1 y recuento de SVG válidos (salidas greedy que cierran `` y se parsean como XML).

| Cuantizacion | Tamano | KL media | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,010599 | 96,29 % | 8/8 |
| Xylolabs MLX 6-bit | 3,32 GB | 0,011779 | 95,97 % | 8/8 |
| **Xylolabs MLX 5-bit** | 3,01 GB | 0,016969 | 95,24 % | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,045011 | 93,31 % | 8/8 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,0 GB para los pesos cuantizados en 5 bits; el pico de memoria durante la inferencia es superior por el estado de atención y el procesamiento del codificador visual en float32.
- El modelo está pensado para ejecutarse con MLX en Apple Silicon (memoria unificada), no en GPUs NVIDIA con CUDA.
- En GPUs consumer NVIDIA no es directamente ejecutable sin una conversión previa a otro formato (por ejemplo, GGUF), algo que no está documentado en la información disponible.
- Opciones de despliegue documentadas: `mlx-vlm` 0.8.1 con el script `unlimited_svg_mlx.py` incluido en el repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- El script de referencia procesa el codificador visual y el proyector en float32, lo que incrementa los requisitos de memoria respecto a la carga pura de pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La información disponible no incluye modelos comparables de conversión de imagen a SVG. La única comparación disponible es con otras cuantizaciones del mismo modelo base realizadas por el mismo autor:

| Modelo | Tamano | KL media | Top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Unlimited-SVG-MLX-8bit | 3,92 GB | 0,010599 | 96,29 % | MIT | Hugging Face |
| Unlimited-SVG-MLX-6bit | 3,32 GB | 0,011779 | 95,97 % | MIT | Hugging Face |
| **Unlimited-SVG-MLX-5bit** | 3,01 GB | 0,016969 | 95,24 % | MIT | Hugging Face |
| Unlimited-SVG-MLX-4bit | 2,71 GB | 0,045011 | 93,31 % | MIT | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado explícitamente; el modelo genera SVG a partir de una imagen y puede producir representaciones que no correspondan fielmente a la imagen de entrada.
- Limitación de idioma: no disponible.
- Limitación de contexto: no disponible; el benchmark menciona truncado del SVG de fotografía a los primeros 4.000 tokens en el cómputo de métricas, lo que sugiere que las salidas SVG pueden exceder ese límite.
- Restricciones de licencia: licencia MIT, compatible con uso comercial. El modelo base también es MIT, por lo que no hay restricciones de licencia documentadas.
- La cuantización es específica de MLX y de `mlx-vlm` 0.8.1; cambios de versión de MLX o de `mlx-vlm` pueden afectar la compatibilidad.
- Para fotografías, Baidu recomienda temperatura 0,6; no se especifican recomendaciones para otros tipos de imagen.
- El script de referencia procesa el codificador visual y el proyector en float32, lo que puede requerir más memoria que la indicada por el tamaño de los pesos.
- Los pesos pueden haber cambiado: el changelog indica una actualización el 2026-12-30 con nuevos pesos derivados de la actualización de Baidu del 14 de diciembre.
- El tamaño de los pesos no debe inferirse de los recuentos de parámetros, que no se han verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio GitHub de Baidu: https://github.com/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Paper en arXiv: https://arxiv.org/abs/2612.24780
- Benchmark Unlimited SVG Bench: https://github.com/ernie-research/Unlimited-SVG-Bench
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-5bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Cuantización 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Cuantización 6-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit
- Cuantización 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
