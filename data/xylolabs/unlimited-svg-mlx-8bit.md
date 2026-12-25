# Xylolabs/Unlimited-SVG-MLX-8bit

## Resumen

Unlimited-SVG-MLX-8bit es una cuantización en 8 bits para MLX de baidu/Unlimited-SVG, un modelo multimodal imagen-texto a texto desarrollado por Baidu que convierte una imagen de entrada en un SVG estructurado y editable. La ficha corresponde al trabajo de cuantización de Xylolabs, publicado el 1 de diciembre de 2026, que adapta los pesos originales para su ejecución en Apple Silicon mediante `mlx-vlm` 0.8.1.

El modelo resuelve un cuello de botella concreto: generar un SVG completo de una imagen compleja puede superar los 10.000 tokens, un régimen de contexto largo en el que los modelos grandes se vuelven lentos y costosos. Unlimited-SVG lo aborda comprimiendo la imagen de entrada (hasta 2048 x 2048 píxeles) a 1024 tokens visuales con DeepEncoder y activando solo unos 0,5B parámetros por token gracias a una arquitectura MoE construida sobre DeepSeek-OCR.

La relevancia de esta variante concreta es práctica: el repositorio ocupa 3,9 GB, se distribuye en formato safetensors con licencia MIT y permite ejecutar la tarea de vectorización de imágenes en equipos con memoria unificada de Apple, manteniendo una divergencia KL media de 0,005305 respecto a BF16 y un 96,29 % de acuerdo top-1 en la evaluación publicada por el cuantizador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal basada en DeepSeek-OCR (codificador visual DeepEncoder + decoder MoE) |
| Parametros totales | no disponible |
| Parametros activos | ~0,5B por token (según la model card del modelo base) |
| Longitud de contexto | no disponible (la generación de SVG puede superar los 10.000 tokens según el autor) |
| Tipos de cuantizacion | 8-bit afín con grupo 64 en capas lineales del decoder, embeddings y output head; BF16 en encoder visual, projector, router de expertos y normalizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Unlimited-SVG se construye sobre DeepSeek-OCR. En el lado de la entrada, DeepEncoder comprime una imagen completa de 2048 x 2048 píxeles en 1024 tokens visuales, preservando detalles finos como texto pequeño, trazos delgados y coordenadas espaciales exactas. En el lado de la decodificación, el decoder utiliza una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B parámetros por token, lo que permite sostener la generación en tiempo real incluso en el régimen de más de 10.000 tokens que exigen los SVG complejos.

La cuantización de Xylolabs aplica 8 bits con cuantización afín y grupo de tamaño 64 a las capas lineales del decoder, los embeddings y la output head, mientras que el encoder visual, el projector, el router de expertos y las normalizaciones se mantienen en BF16. El script de inferencia incluido aplana la transparencia sobre blanco, aplica la orientación EXIF, rellena la imagen hasta una vista única de 2048 x 2048 sobre gris (127, 127, 127) con remuestreo bicúbico, usa el prompt `<image> SVG:` y ejecuta el encoder visual y el projector en float32. Baidu recomienda `--temperature 0.6` para fotografías. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de SVG estructurado y editable a partir de una imagen de entrada (pipeline image-text-to-text).
- Vectorización de imágenes complejas, incluidas fotografías, con soporte para salidas de más de 10.000 tokens.
- Comprensión de imágenes de alta resolución: el codificador comprime hasta 2048 x 2048 píxeles en 1024 tokens visuales.
- Preservación de texto pequeño, trazos finos y coordenadas espaciales exactas en el SVG generado.
- Ejecución conversacional según la etiqueta `conversational` del repositorio.
- Soporte de cuantización en 4, 5, 6 y 8 bits dentro de la misma familia de conversiones de Xylolabs.
- No se documentan capacidades de tool calling, agentes, visión adicional, audio ni modo de razonamiento extendido.

## Casos de uso

- Vectorización automática de logotipos e iconos: el modelo recibe una imagen rasterizada y devuelve un SVG editable, lo que permite a estudios de diseño convertir activos heredados en vectores sin redibujado manual.
- Digitalización de diagramas técnicos y esquemas: gracias a la preservación de texto pequeño y trazos finos, es adecuado para convertir planos, esquemas de circuitos o diagramas de flujo escaneados en SVG con coordenadas precisas.
- Generación de ilustraciones vectoriales para web: un pipeline puede transformar fotografías o bocetos en SVG ligeros y escalables, y el autor recomienda `--temperature 0.6` para entradas fotográficas.
- Prototipado en equipos Apple Silicon: al ser una conversión MLX de 3,9 GB, permite a desarrolladores ejecutar la tarea en un Mac sin GPU dedicada, integrándola en aplicaciones de escritorio o flujos locales.
- Extracción de contenido de infografías y carteles: el modelo puede reconstruir la disposición espacial y el texto de una infografía como SVG, útil para procesos de reutilización de material editorial.
- Investigación en generación de secuencias largas: con salidas que superan los 10.000 tokens y solo ~0,5B parámetros activos, sirve como banco de pruebas para estudiar decodificación eficiente en contexto largo.
- Conversión de activos para impresión y señalética: la salida vectorial editable facilita el escalado a gran formato sin pérdida de calidad.

## Benchmarks y rendimiento

Métricas publicadas por Xylolabs en `mlx-vlm` 0.8.1 sobre ocho imágenes reservadas (9.066 tokens SVG con la imagen en contexto; el SVG de la fotografía truncado a sus primeros 4.000 tokens). La divergencia KL se mide respecto a BF16 y el acuerdo top-1 corresponde a la comparación con BF16. Un SVG válido es una salida greedy que cierra `` y se parsea como XML.

| Cuantización | Tamaño | KL | Top-1 | SVG válidos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29 % | 8/8 |
| Xylolabs MLX 6-bit | 3,32 GB | 0,006358 | 95,94 % | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,010589 | 95,21 % | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,030217 | 92,76 % | 8/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El repositorio incluye métricas adicionales de SSIM y PSNR sobre imágenes renderizadas en `BENCHMARKS.md` y `accuracy-by-size.csv`.

## Requisitos de hardware

- Tamaño del repositorio: 3,9 GB; la cuantización 8-bit ocupa 3,92 GB según la tabla de precisión del autor.
- Hardware objetivo: Apple Silicon con MLX y `mlx-vlm` 0.8.1; no se documenta soporte para GPUs CUDA en esta conversión.
- VRAM o memoria unificada estimada: no disponible de forma explícita; el peso de 3,92 GB más activaciones y el encoder visual en float32 deben considerarse en la planificación.
- GPU recomendadas: no disponible; el formato MLX está orientado a chips de Apple.
- Opciones de despliegue: `mlx-vlm` 0.8.1 con el script `unlimited_svg_mlx.py` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor del modelo base afirma generación en tiempo real con ~0,5B parámetros activos, pero no se aportan cifras para esta conversión.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | KL vs BF16 | Top-1 | Licencia |
|---|---|---:|---:|---:|---|
| Xylolabs/Unlimited-SVG-MLX-8bit | 8-bit | 3,92 GB | 0,005305 | 96,29 % | MIT |
| Xylolabs/Unlimited-SVG-MLX-6bit | 6-bit | 3,32 GB | 0,006358 | 95,94 % | MIT |
| Xylolabs/Unlimited-SVG-MLX-5bit | 5-bit | 3,01 GB | 0,010589 | 95,21 % | MIT |
| Xylolabs/Unlimited-SVG-MLX-4bit | 4-bit | 2,71 GB | 0,030217 | 92,76 % | MIT |

Alternativas de otras familias orientadas a vectorización de imágenes: no disponible en la información proporcionada. El modelo base baidu/Unlimited-SVG es la referencia de precisión BF16 frente a la cual se evalúan estas conversiones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación; al derivar de un modelo entrenado por Baidu sobre datos no especificados, no puede descartarse sesgo en la interpretación de imágenes.
- Riesgo de alucinación: el modelo reconstruye la imagen como SVG generado, por lo que puede omitir, inventar o distorsionar elementos; el autor solo reporta 8/8 SVG válidos en una muestra de ocho imágenes, insuficiente para garantizar robustez.
- Limitaciones de entrada: el script rellena a una vista única de 2048 x 2048 sobre gris y aplana la transparencia sobre blanco, lo que altera imágenes con canal alfa o proporciones extremas.
- Contexto y salida: las salidas pueden superar los 10.000 tokens; en la evaluación, el SVG de la fotografía se truncó a 4.000 tokens, lo que indica riesgo de truncamiento en imágenes muy complejas.
- Licencia: MIT, permisiva para uso comercial; el repositorio incluye un archivo NOTICE que documenta los cambios de conversión.
- Producción: requiere MLX y `mlx-vlm` 0.8.1 exactamente; el flujo de conversión no está soportado por los runtimes de inferencia convencionales basados en CUDA.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe en el texto reconstruido.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio de código de Baidu: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-8bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Cuantización 6-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit
- Cuantización 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Cuantización 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Métricas completas: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit/blob/main/BENCHMARKS.md
- Precisión por tamaño: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit/blob/main/LICENSE
- Avisos de conversión: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit/blob/main/NOTICE
