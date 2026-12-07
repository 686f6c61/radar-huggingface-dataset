# Xylolabs/Unlimited-SVG-MLX-4bit

## Resumen

Unlimited-SVG MLX 4-bit es una cuantización de 4 bits del modelo baidu/Unlimited-SVG, publicada por Xylolabs y pensada para ejecutarse en Apple Silicon mediante la librería MLX. El modelo base, desarrollado por Baidu, es un modelo multimodal de tipo image-text-to-text especializado en una tarea muy concreta: recibir una imagen y generar como salida un fichero SVG vectorial que la represente. La arquitectura es un transformer con mezcla de expertos (MoE), con aproximadamente 3.336 millones de parámetros totales.

La relevancia de esta ficha radica en que el modelo original se distribuye en bfloat16 (6,68 GB), mientras que esta versión 4-bit reduce el peso a 2,72 GB manteniendo una fidelidad alta respecto al original: divergencia KL media de 0,0302 y un 92,8 % de coincidencia top-1 sobre una muestra de validación de ocho imágenes. La cuantización es selectiva: los expertos enrutados van a 4 bits, mientras que atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida se mantienen a 8 bits, y el codificador visual, el proyector, el router de expertos y las normas quedan en bfloat16.

El modelo está orientado a la vectorización automática de diagramas, gráficos, planos CAD y fotografías, y su licencia MIT facilita tanto el uso comercial como la experimentación. Es una opción especialmente atractiva para flujos de trabajo locales en Mac con memoria unificada, donde el consumo de VRAM es un factor limitante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text |
| Parámetros totales | 3.336.106.240 (aproximadamente 3,34 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit affine (grupo 64) en expertos enrutados; 8-bit affine (grupo 64) en atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida; bfloat16 en codificador visual, proyector, router de expertos y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Tamaño del repositorio | 2,7 GB |
| Librería de inferencia | mlx-vlm 0.8.1 |
| Modelo base | baidu/Unlimited-SVG |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que combina un codificador visual con un decodificador de lenguaje. La salida no es texto libre, sino código SVG: el modelo genera la representación vectorial completa de la imagen de entrada. La cuantización de Xylolabs aplica precisión mixta según la función de cada componente: los expertos enrutados, que concentran la mayor parte de los parámetros, se comprimen a 4 bits con cuantización afín por grupos de 64; los módulos críticos para la estabilidad numérica (atención, expertos compartidos, embeddings, cabeza de salida y primera capa densa) se mantienen a 8 bits; y el codificador visual, el proyector, el router y las normas permanecen en bfloat16 para no degradar la calidad de la representación visual.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card tampoco detalla innovaciones como decodificación especulativa o atención lineal. El pipeline de inferencia recomendado preprocesa la imagen aplanando la transparencia sobre blanco, aplicando la orientación EXIF, redimensionando a una vista única de 2048 × 2048 sobre fondo gris (127, 127, 127) con remuestreo bicúbico y sin teselado, y decodifica de forma voraz hasta 30.000 tokens con el prompt `<image> SVG:`.

## Capacidades

- Generación de SVG a partir de imágenes: la tarea principal del modelo es convertir una imagen de entrada en código SVG válido y parseable.
- Procesamiento de imágenes con transparencia, orientación EXIF y distintos formatos de entrada.
- Vectorización de diagramas, gráficos, planos CAD y fotografías, con temperaturas de muestreo recomendadas distintas según el tipo de imagen.
- Generación de secuencias largas: la decodificación admite hasta 30.000 tokens, suficiente para SVGs complejos.
- Salida estructurada: el resultado es XML/SVG, lo que permite validación automática y postprocesado.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: visión sí (codificador visual); thinking y audio no disponibles.

## Casos de uso

- Vectorización automática de logotipos y marcas: el modelo recibe un PNG o JPG con transparencia y devuelve un SVG editable, útil para equipos de diseño que necesitan escalar activos sin pérdida de calidad.
- Conversión de diagramas técnicos a SVG: con temperatura entre 0 y 0,3, como recomienda Baidu, se pueden procesar diagramas de flujo, esquemas de red o diagramas de arquitectura para integrarlos en documentación técnica versionada.
- Digitalización de planos CAD y mapas: la salida vectorial permite escalar planos sin pixelado y editarlos en herramientas CAD o de ilustración vectorial.
- Generación de gráficos vectoriales para publicaciones: a partir de capturas de gráficos estadísticos, el modelo produce SVG que se pueden incrustar en webs, informes o artículos con nitidez en cualquier resolución.
- Pipelines de conversión por lotes en Mac: al ejecutarse con MLX sobre Apple Silicon y ocupar 2,72 GB, se puede desplegar localmente para procesar carpetas de imágenes sin depender de servicios en la nube.
- Prototipado rápido de ilustraciones vectoriales: con temperatura entre 0,5 y 0,8 para fotografías, se generan interpretaciones vectoriales estilizadas que sirven como base para ilustración posterior.
- Automatización de activos web: integración en un script que convierta iconos rasterizados a SVG para reducir peso de página y mejorar la accesibilidad del escalado.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan las distintas cuantizaciones de Xylolabs contra la referencia MLX BF16, sobre ocho imágenes de validación (9.066 tokens, con la imagen en contexto y el SVG de la fotografía truncado en sus primeros 4.000 tokens). La métrica «Valid SVG» cuenta salidas voraces que cierran y parsean como XML.

| Cuantización | Tamaño | KL media | Top-1 | SVG válidos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,72 GB | 0,0302 | 92,8 % | 8/8 |
| Xylolabs MLX 5-bit | 3,024 GB | 0,010589 | 95,21 % | 8/8 |
| Xylolabs MLX 8-bit | 3,932 GB | 0,005305 | 96,29 % | 8/8 |
| Xylolabs MLX BF16 | 6,68 GB | referencia | referencia | 7/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo está especializado en generación de SVG y no en tareas de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB de pesos más overhead de activaciones y contexto; en la práctica, se recomienda reservar al menos 4-6 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPUs NVIDIA o AMD, ya que el formato es específico de MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; idealmente 16 GB o más para contextos largos.
- Opciones de despliegue: mlx-vlm 0.8.1 con el script `unlimited_svg_mlx.py` incluido en el repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta versión.
- Latencia y throughput: no disponibles en la información proporcionada. La generación de hasta 30.000 tokens por imagen implica tiempos de inferencia considerables en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Unlimited-SVG MLX 4-bit | 3,34 mil millones | no disponible | Imagen a SVG | MIT | Hugging Face (MLX) |
| Xylolabs Unlimited-SVG MLX 8-bit | 3,34 mil millones | no disponible | Imagen a SVG | MIT | Hugging Face (MLX) |
| Xylolabs Unlimited-SVG MLX BF16 | 3,34 mil millones | no disponible | Imagen a SVG | MIT | Hugging Face (MLX) |
| baidu/Unlimited-SVG (base) | 3,34 mil millones | no disponible | Imagen a SVG | MIT | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (vectorización imagen a SVG) en la documentación proporcionada.

## Limitaciones y advertencias

- Es una cuantización de 4 bits: la divergencia KL de 0,0302 y el 92,8 % de top-1 implican que un 7,2 % de las decisiones de token difieren del modelo BF16, lo que puede afectar a SVGs complejos o con detalles finos.
- El modelo está especializado exclusivamente en imagen a SVG; no es un modelo de propósito general y no debe usarse para texto, código, matemáticas o razonamiento.
- Riesgo de alucinación: puede generar SVG que no representen fielmente la imagen de entrada, especialmente en fotografías con mucho detalle.
- La validación se realizó sobre solo ocho imágenes, por lo que las métricas de fidelidad tienen un alcance limitado.
- El prompt y el preprocesado son específicos (`<image> SVG:`, padding a 2048 × 2048 sobre gris, sin teselado); desviarse de este pipeline puede degradar los resultados.
- Idiomas soportados no disponibles; la salida es SVG, no texto en lenguaje natural.
- La licencia MIT permite uso comercial, pero se recomienda revisar el fichero NOTICE para conocer los cambios respecto al modelo base.
- Requiere mlx-vlm 0.8.1 y el script específico del repositorio; no hay soporte documentado para otros runtimes.
- La decodificación voraz hasta 30.000 tokens puede implicar tiempos de inferencia altos en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Cuantización 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Cuantización 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Cuantización BF16: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Repositorio de código mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- MLX (Apple): https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de cuantizaciones: BENCHMARKS.md en el repositorio del modelo
