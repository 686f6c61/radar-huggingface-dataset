# Xylolabs/Unlimited-SVG-MLX-bf16

## Resumen

Unlimited-SVG MLX BF16 es una conversión a formato MLX (Apple Silicon) del modelo baidu/Unlimited-SVG, desarrollada por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text especializado en una tarea muy concreta: recibir una imagen rasterizada y generar como salida un gráfico vectorial SVG. El modelo base lo publica Baidu y esta conversión mantiene la precisión bfloat16 original, empaquetada para ejecutarse con la librería mlx-vlm sobre el framework MLX de Apple.

La arquitectura combina un codificador de visión con un modelo de mezcla de expertos (MoE), según las etiquetas del repositorio (deepseekocr, moe). El modelo cuenta con 3.336.106.240 parámetros totales y un peso de repositorio de 6,7 GB en bf16. La ventana de contexto y el número de parámetros activos no están documentados en la información disponible.

Su relevancia actual radica en que permite ejecutar localmente en hardware Apple Silicon una tarea de vectorización imagen-a-SVG con licencia MIT, algo poco común en el ecosistema. Xylolabs publica además variantes cuantizadas a 8, 5 y 4 bits con métricas de fidelidad (divergencia KL y acuerdo top-1) frente a la versión bf16, lo que facilita elegir el equilibrio entre tamaño y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con codificador de visión (según etiquetas deepseekocr, moe); detalles no disponibles |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta versión); variantes 8-bit, 5-bit y 4-bit publicadas por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), librería mlx |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es de tipo mezcla de expertos (MoE) e incorpora un codificador de visión junto con un proyector, ya que el pipeline es image-text-to-text y el script de inferencia ejecuta el codificador visual y el proyector en float32. La etiqueta deepseekocr sugiere una base relacionada con modelos OCR de DeepSeek, si bien no se detalla la composición exacta de la arquitectura ni el número de expertos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. Lo que sí se conoce del proceso de inferencia: la imagen se aplana sobre fondo blanco, se aplica la orientación EXIF, se rellena a una vista única de 2048 × 2048 sobre gris (127, 127, 127) con remuestreo bicúbico y sin mosaicos, se usa el prompt `<image> SVG:` y se decodifica de forma voraz hasta 30.000 tokens.

## Capacidades

- Generación de SVG a partir de imágenes: la función principal del modelo es convertir una imagen de entrada en código SVG de salida.
- Procesamiento de imagen-texto: pipeline image-text-to-text con codificador de visión.
- Conversión de diagramas, gráficos y planos CAD: Baidu recomienda temperaturas de 0 a 0,3 para este tipo de entradas.
- Vectorización de fotografías: con temperaturas recomendadas de 0,5 a 0,8.
- Salida de hasta 30.000 tokens en decodificación voraz, adecuada para SVG complejos.
- Ejecución local en Apple Silicon mediante MLX y mlx-vlm.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Vectorización de logotipos y marcas: se introduce el PNG o JPG del logotipo y el modelo devuelve un SVG editable, útil para equipos de diseño que necesitan escalabilidad sin pérdida.
- Conversión de diagramas técnicos a SVG: con temperatura baja (0-0,3) el modelo es adecuado para diagramas de flujo, esquemas eléctricos o gráficos, generando vectores limpios y escalables.
- Digitalización de planos CAD y esquemas: Baidu indica explícitamente el uso con CAD a temperaturas bajas, lo que permite obtener representaciones vectoriales de documentación técnica.
- Vectorización de ilustraciones y fotografías: con temperaturas de 0,5 a 0,8 se pueden vectorizar imágenes fotográficas para estilización o impresión a gran formato.
- Prototipado local en Mac: al ejecutarse con MLX en Apple Silicon, permite a desarrolladores probar pipelines de vectorización sin depender de servicios en la nube ni de GPU dedicadas.
- Integración en flujos de diseño automatizados: el script de línea de comandos permite procesar imágenes por lotes y generar archivos SVG, integrándose en pipelines de conversión de activos gráficos.
- Preparación de material para impresión o corte: los SVG generados sirven para vinilos, serigrafía o corte láser, donde se requiere geometría vectorial.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de las cuantizaciones frente a la versión MLX BF16, medidas sobre los SVG de ocho imágenes reservadas (9.066 tokens, con la imagen en contexto; el SVG de la fotografía se corta en sus primeros 4.000 tokens). La columna «Valid SVG» cuenta las salidas voraces que cierran y parsean como XML.

| Cuantización | Tamaño | KL | top-1 | SVG válidos |
|---|---:|---:|---:|---:|
| MLX BF16 | 6,68 GB | — | — | 7/8 |
| MLX 8-bit | 3,93 GB | 0,0053 | 96,3% | 8/8 |
| MLX 5-bit | 3,02 GB | 0,0106 | 95,2% | 8/8 |
| MLX 4-bit | 2,72 GB | 0,0302 | 92,8% | 8/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio bf16 ocupa 6,7 GB, por lo que se recomienda al menos 8-10 GB de memoria unificada para inferencia. Las variantes cuantizadas reducen el requisito a 3,93 GB (8-bit), 3,02 GB (5-bit) y 2,72 GB (4-bit).
- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte para GPU NVIDIA o AMD en esta conversión.
- Cabe en equipos consumer Apple: cualquier Mac con memoria unificada suficiente (por ejemplo, 16 GB o más) puede ejecutar la versión bf16; las cuantizadas amplían la compatibilidad a configuraciones de 8 GB.
- Opciones de despliegue: mlx-vlm 0.8.1 (requerido) junto con el script `unlimited_svg_mlx.py` incluido en el repositorio; se instala con `pip install mlx-vlm==0.8.1 pillow`.
- Latencia y throughput: no disponibles. La decodificación voraz de hasta 30.000 tokens implica generaciones potencialmente largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG MLX BF16 (este) | 3.336.106.240 | no disponible | Imagen a SVG | MIT | Hugging Face, MLX |
| baidu/Unlimited-SVG | no disponible | no disponible | Imagen a SVG | MIT | Hugging Face (modelo base) |
| Unlimited-SVG MLX 4-bit (mismo autor) | 3.336.106.240 | no disponible | Imagen a SVG | MIT | Hugging Face, MLX |

No se dispone de información sobre otros modelos comparables de la misma categoría (vectorización imagen-a-SVG) en la documentación proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está diseñado exclusivamente para generar SVG a partir de imágenes; no es un modelo de propósito general.
- Calidad variable: en la evaluación del autor, la versión bf16 produjo 7 de 8 SVG válidos en decodificación voraz, frente a 8 de 8 de las cuantizadas; la validez del XML no garantiza fidelidad visual.
- Preprocesado obligatorio: requiere aplanar transparencia sobre blanco, aplicar orientación EXIF y rellenar a 2048 × 2048 sobre gris con remuestreo bicúbico; desviarse de este pipeline puede degradar los resultados.
- Dependencia de versión: exige mlx-vlm 0.8.1 y el script específico del repositorio; cambios de versión pueden romper la compatibilidad.
- Plataforma limitada: solo Apple Silicon vía MLX; no hay soporte documentado para CUDA, ROCm ni CPU convencional.
- Idiomas: no hay información sobre capacidades multilingües; la tarea es principalmente visual.
- Sesgos y alucinación: no documentados, pero al ser un modelo generativo puede producir geometrías o atributos SVG incorrectos o inventados.
- Licencia MIT: permite uso comercial, pero el archivo LICENSE corresponde al modelo base de Baidu y los cambios se listan en NOTICE; conviene revisar ambos.
- Fechas del repositorio: la model card indica creación y actualización en diciembre de 2026, dato que conviene verificar directamente en la página del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Variante 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Variante 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Licencia: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16/blob/main/LICENSE
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Framework MLX: https://github.com/ml-explore/mlx
