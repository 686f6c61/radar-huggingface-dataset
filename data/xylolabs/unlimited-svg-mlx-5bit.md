# Xylolabs/Unlimited-SVG-MLX-5bit

## Resumen

Unlimited-SVG-MLX-5bit es una cuantización de 5 bits en formato MLX del modelo baidu/Unlimited-SVG de Baidu, orientada a la conversión de imágenes a gráficos vectoriales SVG. El modelo original es un transformer de tipo mezcla de expertos (MoE) con pipeline `image-text-to-text`, y esta versión ha sido producida por Xylolabs para ejecutarse en Apple Silicon mediante la librería `mlx-vlm` (versión 0.8.1), con un tamaño de repositorio de 3,0 GB.

La cuantización aplica precisión de 5 bits afín (grupo 64) a los expertos enrutados, 8 bits afín (grupo 64) a la atención, los expertos compartidos, la primera capa densa, los embeddings y la cabeza de salida, y mantiene en `bfloat16` el codificador de visión, el proyector, el enrutador de expertos y las normalizaciones. El objetivo es reducir el peso del modelo a la mitad aproximadamente respecto a BF16 (6,67 GB) conservando una fidelidad alta frente al modelo original.

Es relevante porque permite ejecutar localmente en hardware Apple un modelo de vectorización de imágenes a SVG con contexto de hasta 30.000 tokens de salida, algo útil para pipelines de diseño gráfico, diagramas técnicos y CAD sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con codificador de visión (pipeline image-text-to-text) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (decodificación configurada hasta 30.000 tokens de salida) |
| Tipos de cuantización | 5-bit afín (grupo 64) en expertos enrutados; 8-bit afín (grupo 64) en atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida; bfloat16 en codificador de visión, proyector, enrutador y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base, baidu/Unlimited-SVG, es un transformer de mezcla de expertos con un codificador de visión acoplado mediante un proyector, diseñado para recibir una imagen y generar un SVG como texto. La cuantización de Xylolabs preserva en `bfloat16` los componentes sensibles (codificador de visión, proyector, enrutador de expertos y normas) y aplica cuantización afín por grupos de 64 a las partes lineales: 5 bits en los expertos enrutados y 8 bits en el resto de capas densas y de atención. El script de inferencia incluido ejecuta el codificador de visión y el proyector en `float32`.

El preprocesamiento del script incluido normaliza la transparencia sobre fondo blanco, aplica la orientación EXIF, rellena la imagen a una vista única de 2048 × 2048 sobre gris (127, 127, 127) con remuestreo bicúbico y sin teselado, y utiliza el prompt `<image> SVG:` con decodificación voraz hasta 30.000 tokens. Baidu recomienda temperatura 0 a 0,3 para diagramas, gráficos y CAD, y 0,5 a 0,8 para fotografías. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de SVG a partir de una imagen de entrada (image-to-SVG).
- Adecuado para diagramas, gráficos y dibujos técnicos o CAD con temperatura baja (0–0,3).
- Adecuado para fotografías con temperatura moderada (0,5–0,8).
- Generación de secuencias largas: el script decodifica hasta 30.000 tokens de salida.
- Soporte de entrada de imagen con vista única de 2048 × 2048.
- Capacidades multilingües: no disponible.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Vectorización automática de diagramas técnicos: el modelo recibe una imagen de un esquema o diagrama y devuelve un SVG editable; con temperatura baja (0–0,3) se obtienen trazos más deterministas, adecuados para documentación técnica.
- Conversión de gráficos y charts a SVG: útil para reconstruir gráficas de informes en formato vectorial escalable, aprovechando la ventana de salida de hasta 30.000 tokens para gráficos complejos.
- Digitalización de planos CAD o croquis: Baidu recomienda expresamente el rango de temperatura 0–0,3 para CAD, lo que encaja en flujos de trabajo donde se necesita geometría limpia y reproducible.
- Vectorización de logotipos e ilustraciones: con temperatura 0,5–0,8 el modelo puede generar SVG a partir de fotografías o ilustraciones, apto para material de marca que luego se retoca en un editor vectorial.
- Pipeline local en Apple Silicon sin nube: al ejecutarse con `mlx-vlm` sobre MLX, permite procesar imágenes confidenciales (planos, diseños) en un Mac sin enviar datos a servicios externos.
- Integración en herramientas de diseño asistido: el script incluido acepta una imagen y produce un SVG en disco, por lo que puede encadenarse en scripts de procesamiento por lotes para convertir carpetas de imágenes a SVG.

## Benchmarks y rendimiento

La model card incluye una comparación de cuantizaciones frente a MLX BF16 sobre los SVG de ocho imágenes retenidas (9.066 tokens, imagen en contexto; el SVG de la fotografía se corta en sus primeros 4.000 tokens). La métrica de "Valid SVG" cuenta salidas voraces que cierran y parsean como XML.

| Cuantización | Tamaño | KL media | Top-1 | SVG válidos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 5-bit | 3,01 GB | 0,0106 | 95,2 % | 8/8 |
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29 % | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,030217 | 92,76 % | 8/8 |
| Xylolabs MLX BF16 | 6,67 GB | — | — | 7/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 3,0 GB, lo que da una estimación aproximada de memoria necesaria para los pesos en 5 bits.
- Hardware objetivo: Apple Silicon con MLX; requiere `mlx-vlm` 0.8.1 y el script `unlimited_svg_mlx.py` incluido en el repositorio.
- VRAM/unified memory estimada: no disponible de forma oficial; el tamaño de pesos (3,0 GB) más el codificador de visión y el proyector en `float32` sugieren varios GB adicionales de memoria unificada.
- GPU recomendadas: no disponible; el formato MLX está pensado para chips Apple (M-series), no para GPU NVIDIA.
- Cabe en GPU de consumo: no disponible; en equipos Apple con memoria unificada suficiente, sí es plausible, pero no hay cifras oficiales.
- Opciones de despliegue: `mlx-vlm` 0.8.1 con el script del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato MLX no es compatible con ellos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | KL media | Top-1 | SVG válidos | Licencia |
|---|---:|---|---:|---:|---:|---|
| Xylolabs MLX 5-bit | 3,01 GB | 5-bit / 8-bit afín | 0,0106 | 95,2 % | 8/8 | MIT |
| Xylolabs MLX 8-bit | 3,92 GB | 8-bit afín | 0,005305 | 96,29 % | 8/8 | MIT |
| Xylolabs MLX 4-bit | 2,71 GB | 4-bit afín | 0,030217 | 92,76 % | 8/8 | MIT |
| Xylolabs MLX BF16 | 6,67 GB | bfloat16 | — | — | 7/8 | MIT |

No se dispone de información sobre modelos comparables de otros autores para la tarea image-to-SVG.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado; el modelo genera SVG como texto y puede producir geometría incorrecta o no fiel a la imagen.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; la salida se limita a 30.000 tokens en la configuración del script.
- Restricciones de licencia: MIT, igual que el modelo base de Baidu; el archivo `LICENSE` es el del modelo base y los cambios están en `NOTICE`.
- Solo funciona en Apple Silicon con MLX; no es desplegable en GPU NVIDIA ni en entornos CUDA.
- Requiere una versión concreta de `mlx-vlm` (0.8.1) y el script `unlimited_svg_mlx.py` del repositorio; no es un checkpoint estándar de transformers.
- El preprocesamiento está fijado en el script (fondo blanco, relleno gris 127, vista única 2048 × 2048, sin teselado); imágenes fuera de ese flujo pueden degradar la calidad.
- La evaluación de fidelidad se basa en solo ocho imágenes retenidas y en métricas de divergencia KL y validez XML, no en calidad visual subjetiva ni en métricas de similitud perceptual.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño del modelo a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Cuantización 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Cuantización 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Cuantización BF16: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Benchmarks completos: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit/blob/main/BENCHMARKS.md
- MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
