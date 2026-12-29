# Xylolabs/Unlimited-SVG-MLX-5bit

## Resumen

Unlimited-SVG-MLX-5bit es una cuantización en 5 bits, en formato MLX y safetensors, de baidu/Unlimited-SVG (commit `b75458ab68df`), un modelo multimodal de tipo image-text-to-text que convierte una imagen de entrada en un SVG estructurado y editable. La publica Xylolabs como derivado cuantizado del modelo original de Baidu, manteniendo la licencia MIT. El modelo base está construido sobre DeepSeek-OCR y emplea una arquitectura MoE con solo 0,5B parámetros activados, pensada para generar SVG completos que a menudo superan los 10.000 tokens sin incurrir en el coste computacional de modelos de contexto largo mucho mayores.

La relevancia de este derivado está en el compromiso entre tamaño y fidelidad: el repositorio ocupa 3,0 GB y, según la model card, la cuantización de 5 bits conserva una divergencia KL media de 0,010589 frente a BF16, un 95,21% de acuerdo top-1 y 8/8 SVG válidos en el conjunto de evaluación del autor. Está orientado a ejecución local en hardware Apple Silicon mediante `mlx-vlm` 0.8.1, lo que rebaja el coste de inferencia de un pipeline de vectorización de imágenes a SVG.

El pipeline declarado es image-text-to-text, con soporte conversacional y entrada de imagen más texto; en la práctica, la model card describe el flujo «entra una imagen, sale un SVG» junto con un script de inferencia (`unlimited_svg_mlx.py`) que normaliza la imagen a una vista de 2048 × 2048 y aplica el prompt `<image> SVG:`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal derivada de DeepSeek-OCR (encoder de visión DeepEncoder, projector y modelo de lenguaje con expertos enrutados); el modelo base declara 0,5B parámetros activados |
| Parametros totales | No disponible (el recuento de parámetros del Hub aparece sin verificar) |
| Parametros activos | 0,5B (según la model card del modelo base; no disponible el desglose por componente de esta cuantización) |
| Longitud de contexto | No disponible de forma explícita; la model card menciona la compresión de una imagen 2048 × 2048 en 1024 tokens de visión y generaciones de más de 10.000 tokens SVG en el modelo base |
| Tipos de cuantizacion | MLX 5-bit affine (grupo 64) en los expertos enrutados; MLX 8-bit affine (grupo 64) en atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida; BF16 en encoder de visión, projector, router de expertos y normalizaciones. Existen variantes hermanas de 8, 6 y 4 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT (igual que baidu/Unlimited-SVG) |
| Formato de pesos | safetensors (formato MLX), biblioteca `mlx`; repositorio de 3,0 GB, con script Python de inferencia incluido |

## Arquitectura y entrenamiento

El modelo base, baidu/Unlimited-SVG, se apoya en DeepSeek-OCR: un encoder de visión («DeepEncoder») que comprime una imagen completa de 2048 × 2048 en 1024 tokens de visión preservando detalle fino como texto pequeño, trazos finos y coordenadas espaciales, seguido de un projector y un modelo de lenguaje con arquitectura de mezcla de expertos (MoE) de aproximadamente 0,5B parámetros activados. La generación resultante es texto SVG estructurado y editable, no un mapa de píxeles. La propia model card del modelo base describe el objetivo como «Trace On — Projection of Visual Worlds into SVG-Anything» y justifica la arquitectura por el régimen de contexto largo que exige un SVG complejo, que puede superar los 10.000 tokens.

Esta versión concreta es una cuantización post-entrenamiento realizada por Xylolabs: asigna 5 bits affine con grupo de tamaño 64 a los expertos enrutados, 8 bits affine (grupo 64) a la atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida, y conserva en BF16 el encoder de visión, el projector, el router de expertos y las normalizaciones. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. El script de inferencia ejecuta el encoder de visión y el projector en float32, aplica orientación EXIF, aplana transparencia sobre blanco y rellena con bicúbica hasta una vista de 2048 × 2048 sobre gris (127, 127, 127).

## Capacidades

- Conversión de imagen a SVG: recibe una imagen (fotografía, diagrama, captura) y produce un SVG estructurado, editable y, según la evaluación del autor, con cierre válido de la etiqueta de cierre correspondiente en los 8 casos evaluados con salida greedy.
- Generación de texto condicionada y pipeline image-text-to-text de tipo conversacional.
- Comprensión de detalle espacial y de texto pequeño en la imagen: la compressión a 1024 tokens de visión del DeepEncoder está diseñada para conservar trazos finos y coordenadas exactas.
- Generación de secuencias largas de tokens (por encima de 10.000 tokens en el modelo base) sin el coste de un modelo denso de contexto largo.
- Control de temperatura en muestreo: la model card recomienda `--temperature 0.6` para fotografías.
- No se declara soporte de tool calling, function calling, agentes ni modos de razonamiento en la información disponible.

## Casos de uso

- Vectorización de logotipos y marcas para diseño: se introduce un PNG de baja resolución y el modelo devuelve un SVG con trazos vectoriales, lo que permite escalado sin pérdida y edición en Illustrator o Figma sin redibujar a mano.
- Digitalización de diagramas técnicos y planos: capturas de esquemas, organigramas o planos se convierten en SVG con texto y geometría seleccionables, aprovechando la preservación de texto pequeño del encoder de visión.
- Recreación de iconografía para interfaces: generar iconos SVG a partir de bocetos o referencias fotográficas para integrarlos directamente en repositorios de componentes, con la ventaja de que la salida es XML parseable y versionable en Git.
- Extracción de gráficos de publicaciones y artículos: convertir figuras de PDF o imágenes de papers en SVG editables para su reutilización en presentaciones o en la web con calidad vectorial.
- Generación aumentada de datos para entrenamiento de modelos de visión: usar pares imagen–SVG producidos por el modelo como corpus sintético para tareas de vectorización, detección de primitivas geométricas o autoría de gráficos.
- Pipeline local en Apple Silicon para prototipado: con 3,0 GB de pesos en formato MLX y `mlx-vlm`, se puede ejecutar en un Mac para validar un flujo de conversión por lotes sin subir imágenes privadas a servicios en la nube.
- Conversión de activos de aplicaciones a formato escalable: digitalizar recortes de pantalla y assets heredados a SVG para sustituir bitmaps en interfaces responsivas.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por Xylolabs para la familia de cuantizaciones MLX del modelo, medidos en `mlx-vlm` 0.8.1 sobre ocho imágenes reservadas (9.066 tokens SVG con la imagen en contexto; el SVG de la fotografía se trunca a sus primeros 4.000 tokens). KL se refiere a la divergencia media respecto a BF16, top-1 al acuerdo con el modelo BF16 y «SVG válido» cuenta salidas greedy que cierran el SVG y parsean como XML.

| Cuantizacion | Tamano | KL media | Top-1 | SVG valido |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29% | 8/8 |
| Xylolabs MLX 6-bit | 3,32 GB | 0,006358 | 95,94% | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,010589 | 95,21% | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,030217 | 92,76% | 8/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card menciona métricas adicionales de SSIM/PSNR sobre imágenes renderizadas en `BENCHMARKS.md` y `accuracy-by-size.csv`, cuyos valores concretos no se incluyen en la información proporcionada.

## Requisitos de hardware

- Peso del repositorio: 3,0 GB en safetensors (formato MLX), lo que da una referencia directa del tamaño de pesos a cargar en memoria unificada.
- Orientación de ejecución: formato MLX con biblioteca `mlx` y `mlx-vlm` 0.8.1, es decir, pensado para Apple Silicon (memoria unificada de la familia M); no se proporcionan estimaciones específicas de VRAM para GPU CUDA.
- El modelo funciona en hardware de consumo tipo Mac con memoria unificada suficiente para cargar los 3,0 GB de pesos más el encoder de visión y las activaciones en float32 del encoder y el projector; no se publican requisitos concretos de memoria ni GPU recomendadas.
- Opciones de despliegue declaradas: `mlx-vlm` 0.8.1 con el script `unlimited_svg_mlx.py` del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Unlimited-SVG-MLX-5bit | 0,5B activos (MoE, totales no disponibles) | No disponible; imagen 2048 × 2048 a 1024 tokens de visión | KL 0,010589 y 95,21% top-1 frente a BF16; 8/8 SVG válidos | MIT | MLX safetensors, 3,0 GB, 400 descargas |
| Xylolabs/Unlimited-SVG-MLX-8bit | Igual que el anterior | Igual que el anterior | KL 0,005305 y 96,29% top-1; 8/8 SVG válidos | MIT | MLX safetensors, 3,92 GB |
| Xylolabs/Unlimited-SVG-MLX-4bit | Igual que el anterior | Igual que el anterior | KL 0,030217 y 92,76% top-1; 8/8 SVG válidos | MIT | MLX safetensors, 2,71 GB |
| baidu/Unlimited-SVG (original) | 0,5B activos | Mismo encoder; contexto no disponible | Referencia BF16 de las cifras anteriores | MIT | Pesos originales del autor; disponible en Hugging Face y ModelScope |

No se dispone de datos de otros modelos comparables de image-to-SVG en la información proporcionada.

## Limitaciones y advertencias

- El alcance del recuento de parámetros que muestra el Hub está sin verificar; no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria. El tamaño real del repositorio es de 3,0 GB.
- No hay datos sobre idiomas soportados; la interacción se describe con el prompt fijo `<image> SVG:` y la salida es SVG, no texto libre multilingüe.
- La evaluación publicada es pequeña (ocho imágenes reservadas) y no incluye benchmarks estándar; generalizar su calidad a dominios muy distintos (fotografía real compleja, ilustraciones con muchos gradientes) no está respaldado por los datos.
- La cuantización de 5 bits degrada la fidelidad frente a BF16 (KL 0,010589, acuerdo top-1 del 95,21%), aunque mantiene SVG válidos en la muestra evaluada. Para máxima fidelidad, el autor ofrece la variante de 8 bits.
- Modelo Python/MLX: el script de inferencia fuerza procesamiento de imagen específico (aplanado de transparencia sobre blanco, reescalado bicúbico, relleno sobre gris 127, encoder y projector en float32); cambiar ese preprocesado puede alterar la calidad de la salida.
- Riesgo de alucinación y de artefactos en la geometría del SVG no cuantificado en la información disponible; la model card agradece limitaciones de generación en contextos de más de 10.000 tokens y trunca la salida de la fotografía a 4.000 tokens en su evaluación.
- No se documenta soporte de tool calling, agentes ni uso como modelo de chat general; el uso previsto es la conversión imagen a SVG.
- La licencia MIT del modelo base y del derivado permite uso comercial, pero se recomienda revisar `NOTICE` para conocer los cambios de conversión introducidos por Xylolabs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio del modelo base: https://github.com/baidu/Unlimited-SVG
- Blog del modelo base: https://Unlimited-SVG.github.io
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-5bit/
- Biblioteca de inferencia: https://github.com/Neywa-Labs/mlx-vlm
- Variantes cuantizadas: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit · https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit · https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
