# Xylolabs/Unlimited-SVG-MLX-8bit

## Resumen

Unlimited-SVG MLX 8-bit es una cuantización en 8 bits del modelo baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text especializado en convertir imágenes en gráficos vectoriales SVG. Lo desarrolla Xylolabs, que aplica su técnica de cuantización Tensix BFP-GPTQ sobre los pesos originales de Baidu, y lo publica en formato MLX para su ejecución en hardware Apple Silicon a través de la librería mlx-vlm. El modelo resuelve el problema de la vectorización automática de imágenes: recibe una imagen rasterizada y genera el código SVG correspondiente, una tarea relevante para flujos de diseño, CAD, diagramas y documentación técnica.

El modelo base emplea una arquitectura Mixture-of-Experts (MoE) con un codificador de visión, un proyector y un decodificador de lenguaje, con 3.336.106.240 parámetros totales según los safetensors del repositorio. La cuantización reduce el peso del repositorio a 3,9 GB, frente a los 6,68 GB de la versión BF16, manteniendo una fidelidad alta respecto al original (KL media de 0,0053 y 96,3% de coincidencia top-1). La licencia MIT facilita su uso comercial y su integración en productos.

Su relevancia actual radica en que permite ejecutar localmente, en equipos con chip de Apple, un modelo especializado de conversión imagen a SVG con pérdida de calidad mínima, algo que hasta ahora requería infraestructura de GPU dedicada. La ventana de contexto y los idiomas soportados no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal image-text-to-text, con codificador de visión, proyector y decodificador de lenguaje |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group 64) en capas lineales del decodificador, embeddings y cabeza de salida; bfloat16 en codificador de visión, proyector, router de expertos y normalizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG es un modelo multimodal con arquitectura Mixture-of-Experts que combina un codificador de visión con un decodificador de lenguaje autorregresivo. La entrada es una imagen procesada a una vista única de 2048 × 2048 píxeles, con relleno en gris (127, 127, 127), remuestreo bicúbico y sin teselado, y la salida es una secuencia de tokens que conforma el código SVG. El prompt utilizado es `<image> SVG:` y la decodificación se realiza de forma voraz hasta un máximo de 30.000 tokens.

La cuantización aplicada por Xylolabs es una cuantización afín de 8 bits con tamaño de grupo 64 sobre las capas lineales del decodificador, los embeddings y la cabeza de salida, mientras que el codificador de visión, el proyector, el router de expertos y las normalizaciones se mantienen en bfloat16. Durante la inferencia, el codificador de visión y el proyector se ejecutan en float32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Conversión de imagen a SVG: genera código vectorial a partir de una imagen rasterizada, incluyendo diagramas, gráficos, planos CAD y fotografías.
- Generación de texto multimodal: el pipeline image-text-to-text permite producir descripciones y código a partir de entradas visuales.
- Ajuste de temperatura recomendado por el autor: 0 a 0,3 para diagramas, gráficos y CAD; 0,5 a 0,8 para fotografías.
- Procesamiento de imágenes con transparencia: el script de referencia aplana la transparencia sobre blanco y aplica la orientación EXIF.
- Decodificación autorregresiva de secuencias largas: hasta 30.000 tokens por salida.
- Ejecución local en Apple Silicon mediante MLX y mlx-vlm 0.8.1.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio adicionales: no disponible.

## Casos de uso

- Vectorización de logotipos y marcas: el modelo recibe el logotipo rasterizado y devuelve un SVG editable, adecuado para equipos de diseño que necesitan escalabilidad sin pérdida de calidad.
- Conversión de planos y esquemas CAD a SVG: con temperatura baja (0 a 0,3) el modelo reproduce diagramas técnicos con trazos y formas, útil para documentación de ingeniería y manuales.
- Generación de gráficos vectoriales para publicaciones: a partir de capturas de gráficos de barras, líneas o tartas se obtiene el SVG correspondiente, integrable en informes y webs.
- Digitalización de iconografía para interfaces: convierte iconos en imagen a SVG para su uso en sistemas de diseño y bibliotecas de componentes.
- Reconstrucción vectorial de ilustraciones y fotografías: con temperatura de 0,5 a 0,8 el modelo aborda imágenes fotográficas y genera aproximaciones vectoriales para arte digital o impresión.
- Automatización de pipelines de diseño: el script de referencia permite procesar imágenes por lotes desde línea de comandos, integrándose en flujos de conversión masiva en equipos Apple.
- Prototipado rápido en local: al ejecutarse en MLX sobre Apple Silicon, permite iterar sin depender de servicios en la nube ni de GPU dedicadas.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la fidelidad de las distintas cuantizaciones frente a la versión MLX BF16, medida como divergencia KL media y coincidencia top-1 sobre los SVG de ocho imágenes de validación (9.066 tokens, con la imagen en contexto; el SVG de la fotografía se recorta en sus primeros 4.000 tokens). La columna "SVG válido" cuenta las salidas voraces que cierran y se parsean como XML.

| Cuantización | Tamano | KL | top-1 | SVG valido |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,93 GB | 0,0053 | 96,3% | 8/8 |
| Xylolabs MLX 5-bit | 3,02 GB | 0,010589 | 95,21% | 8/8 |
| Xylolabs MLX 4-bit | 2,72 GB | 0,030217 | 92,76% | 8/8 |
| Xylolabs MLX BF16 | 6,68 GB | - | - | 7/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,9 GB en disco; en memoria unificada de Apple Silicon se requiere espacio para los pesos en 8 bits más las activaciones en float32 del codificador de visión y el proyector, por lo que se recomienda un mínimo de 8 GB de memoria unificada y 16 GB para mayor holgura.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y superiores) con soporte MLX; no está pensado para GPU NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido tradicional; cabe en equipos Apple con memoria unificada de 8 GB o más.
- Opciones de despliegue: mlx-vlm 0.8.1 sobre MLX, con el script `unlimited_svg_mlx.py` incluido en el repositorio. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Unlimited-SVG MLX 8-bit | 3.336.106.240 | no disponible | MIT | safetensors (MLX) | Hugging Face |
| Xylolabs Unlimited-SVG MLX 5-bit | no disponible | no disponible | MIT | safetensors (MLX) | Hugging Face |
| Xylolabs Unlimited-SVG MLX 4-bit | no disponible | no disponible | MIT | safetensors (MLX) | Hugging Face |
| baidu/Unlimited-SVG (BF16) | no disponible | no disponible | MIT | safetensors | Hugging Face |

Las alternativas comparables son las propias cuantizaciones del mismo modelo base publicadas por Xylolabs, que ofrecen un equilibrio distinto entre tamaño y fidelidad. No se dispone de información sobre otros modelos de conversión imagen-SVG de características equivalentes.

## Limitaciones y advertencias

- La ventana de contexto no está documentada, lo que impide planificar entradas o salidas de longitud conocida.
- Los idiomas soportados no están especificados; el prompt de referencia está en inglés (`<image> SVG:`).
- El modelo está especializado en la conversión imagen-SVG; su uso para otras tareas multimodales no está validado.
- Riesgo de alucinación: la generación autorregresiva puede producir SVG mal formados o con elementos inventados, especialmente en imágenes complejas o fotografías.
- La cuantización introduce una pérdida de fidelidad medible (KL 0,0053 y top-1 96,3% frente a BF16), aceptable para la mayoría de usos pero no nula.
- La salida se limita a 30.000 tokens en la configuración de referencia; SVGs muy complejos pueden truncarse.
- El procesamiento de imagen está fijado a una vista única de 2048 × 2048 sin teselado, lo que puede degradar detalles en imágenes de alta resolución.
- Requiere mlx-vlm 0.8.1 y el script específico del repositorio; no es compatible con otros runtimes sin conversión.
- La licencia MIT permite uso comercial, pero el archivo LICENSE corresponde al modelo base y los cambios se documentan en NOTICE; conviene revisar ambos.
- El modelo solo se ejecuta en hardware Apple Silicon mediante MLX, lo que limita su despliegue en infraestructura tradicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Cuantización MLX 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Versión MLX BF16: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio Tensix BFP-GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit/blob/main/LICENSE
