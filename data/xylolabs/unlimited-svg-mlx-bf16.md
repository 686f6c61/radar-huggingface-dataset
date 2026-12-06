# Xylolabs/Unlimited-SVG-MLX-bf16

## Resumen

Unlimited-SVG MLX BF16 es una conversión a formato MLX del modelo baidu/Unlimited-SVG, desarrollada por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text especializado en una tarea muy concreta: recibir una imagen y generar como salida un gráfico vectorial SVG. El modelo original procede de Baidu y esta conversión mantiene los pesos en bfloat16, la misma precisión en la que se distribuye el modelo base.

La arquitectura es de tipo MoE (mixture of experts), según las etiquetas del repositorio, con un total de 3.336.106.240 parámetros. El repositorio pesa 6,7 GB, coherente con un modelo de ese tamaño almacenado en bf16. La conversión está pensada para ejecutarse en hardware Apple Silicon mediante la librería mlx-vlm sobre el framework MLX.

Su relevancia radica en que permite ejecutar localmente en Mac un modelo de vectorización de imágenes a SVG, una tarea útil para diseño, ingeniería y generación de diagramas, sin depender de servicios en la nube. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con encoder de visión y proyector, según etiquetas del repo |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (decodificación configurada hasta 30.000 tokens de salida) |
| Tipos de cuantizacion | bf16 (este repo); existen variantes 8-bit, 5-bit y 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es baidu/Unlimited-SVG, un modelo multimodal image-text-to-text con arquitectura MoE según las etiquetas del repositorio. La conversión de Xylolabs mantiene los pesos en bfloat16 y añade un script (`unlimited_svg_mlx.py`) para ejecutarlo con mlx-vlm 0.8.1. El pipeline procesa la imagen de entrada aplanando la transparencia sobre blanco, aplicando la orientación EXIF, redimensionando con bicubic a una vista única de 2048 × 2048 sobre fondo gris (127, 127, 127) y sin teselado. El encoder de visión y el proyector se ejecutan en float32.

El prompt utilizado es `<image> SVG:` y la decodificación es greedy hasta un máximo de 30.000 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card de esta conversión no los detalla.

## Capacidades

- Conversión de imagen a SVG: la función principal del modelo es tomar una imagen y generar un gráfico vectorial SVG como texto.
- Procesamiento de imágenes con orientación EXIF y transparencia.
- Generación de SVG para diagramas, gráficos y CAD (recomendado con temperatura 0 a 0,3).
- Generación de SVG a partir de fotografías (recomendado con temperatura 0,5 a 0,8).
- Salida de hasta 30.000 tokens en decodificación greedy.
- Ejecución local en Apple Silicon mediante MLX.
- Capacidades de conversación image-text-to-text según el pipeline declarado.

## Casos de uso

- Vectorización de diagramas técnicos: el modelo convierte capturas de diagramas de flujo o esquemas en SVG editable, adecuado por su recomendación de temperatura baja para este tipo de contenido.
- Digitalización de planos CAD: a partir de una imagen de un plano, genera un SVG que puede importarse en herramientas de diseño vectorial, aprovechando el modo de baja temperatura sugerido por Baidu.
- Recreación vectorial de logotipos e iconos: útil para obtener versiones escalables de imágenes rasterizadas con transparencia, ya que el script aplana la transparencia sobre blanco antes de procesar.
- Generación de ilustraciones vectoriales a partir de fotos: con temperatura 0,5 a 0,8 se pueden obtener SVG estilizados de fotografías para web o impresión.
- Automatización de pipelines de diseño en Mac: al ejecutarse localmente con mlx-vlm, permite integrar la conversión imagen-SVG en flujos de trabajo sin enviar datos a la nube.
- Prototipado rápido de assets gráficos: desarrolladores que necesitan SVGs de referencia a partir de bocetos pueden generar candidatos y validarlos con el conteo de SVG válidos reportado (7/8 en bf16).
- Investigación en generación de código estructurado: el modelo sirve como caso de estudio de generación de XML/SVG válido con modelos multimodales.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad respecto a la salida de referencia en MLX BF16 sobre los SVG de ocho imágenes reservadas (9.066 tokens, con la imagen en contexto; el SVG de la foto se corta en sus primeros 4.000 tokens). La columna "Valid SVG" cuenta las salidas greedy que cierran y parsean como XML.

| Cuantizacion | Tamano | KL | top-1 | SVG validos |
|---|---:|---:|---:|---:|
| MLX BF16 (este repo) | 6,68 GB | referencia | referencia | 7/8 |
| MLX 8-bit | 3,93 GB | 0,005305 | 96,29% | 8/8 |
| MLX 5-bit | 3,02 GB | 0,010589 | 95,21% | 8/8 |
| MLX 4-bit | 2,72 GB | 0,030217 | 92,76% | 8/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos en bf16 ocupan 6,68 GB; hay que sumar el encoder de visión y el proyector en float32, por lo que se recomienda al menos 12-16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (MLX); no está pensado para GPU NVIDIA.
- Cabe en Mac con memoria unificada de 16 GB o superior; las variantes 8-bit, 5-bit y 4-bit (3,93 GB, 3,02 GB y 2,72 GB) reducen los requisitos y permiten equipos con 8-12 GB.
- Despliegue: mlx-vlm 0.8.1 sobre MLX, con el script `unlimited_svg_mlx.py` incluido en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs Unlimited-SVG MLX BF16 | 3.336 M | no disponible | MIT | safetensors MLX | Conversion bf16, 7/8 SVG validos |
| Xylolabs Unlimited-SVG MLX 8-bit | 3.336 M | no disponible | MIT | safetensors MLX | 3,93 GB, 8/8 SVG validos, KL 0,0053 |
| Xylolabs Unlimited-SVG MLX 4-bit | 3.336 M | no disponible | MIT | safetensors MLX | 2,72 GB, 8/8 SVG validos, KL 0,0302 |
| baidu/Unlimited-SVG | 3.336 M | no disponible | MIT | safetensors | Modelo base original de Baidu |

No se dispone de información sobre otros modelos comparables de conversión imagen-SVG en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en conversión imagen-SVG; no es un modelo de propósito general.
- En la configuración bf16, solo 7 de 8 imágenes de prueba produjeron SVG válidos; las variantes cuantizadas obtuvieron 8/8, lo que sugiere cierta variabilidad en la validez de la salida.
- La evaluación se limita a ocho imágenes reservadas, una muestra pequeña que no garantiza el rendimiento en producción.
- El pipeline impone un preprocesado concreto (fondo gris 127, vista única de 2048 × 2048, sin teselado); desviarse de él puede degradar los resultados.
- Requiere mlx-vlm 0.8.1 y hardware Apple Silicon; no es portable a otros stacks sin conversión adicional.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos.
- La licencia MIT permite uso comercial, pero el archivo LICENSE es el del modelo base y los cambios se documentan en NOTICE; conviene revisarlo antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Variante 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
