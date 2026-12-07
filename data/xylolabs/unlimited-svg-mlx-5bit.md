# Xylolabs/Unlimited-SVG-MLX-5bit

## Resumen

Unlimited-SVG MLX 5-bit es una cuantización en formato MLX del modelo baidu/Unlimited-SVG, desarrollada por Xylolabs. El modelo original de Baidu resuelve una tarea muy concreta y poco habitual: recibe una imagen como entrada y genera como salida un gráfico vectorial SVG completo. Esto lo hace útil para vectorizar diagramas, gráficos, planos de CAD y fotografías, produciendo código SVG editable en lugar de un mapa de bits.

La arquitectura es de tipo MoE (mezcla de expertos) con un codificador de visión, según indican las etiquetas del repositorio. El modelo cuenta con 3.336.106.240 parámetros totales y el repositorio ocupa 3,0 GB tras la cuantización. La model card no detalla la longitud de contexto ni el número de parámetros activos.

Esta versión concreta aplica cuantización mixta: 5 bits afines (grupo 64) en los expertos enrutados, 8 bits en atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida, y bfloat16 en el codificador de visión, el proyector, el enrutador de expertos y las normas. Se ejecuta con `mlx-vlm` sobre el framework MLX de Apple, lo que la orienta a equipos con silicio de Apple. La licencia es MIT, igual que el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con codificador de visión (image-text-to-text) |
| Parámetros totales | 3.336.106.240 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 5 bits afines (grupo 64) en expertos enrutados; 8 bits afines (grupo 64) en atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida; bfloat16 en codificador de visión, proyector, enrutador y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es baidu/Unlimited-SVG, un modelo de mezcla de expertos (MoE) con componente de visión que transforma una imagen en código SVG. La model card de esta cuantización no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información correspondería a la model card del modelo original de Baidu.

La innovación principal de esta ficha es la estrategia de cuantización por capas: se preserva en mayor precisión (8 bits o bfloat16) todo lo sensible a la estabilidad numérica —atención, enrutador, normas, proyector y codificador de visión— y se comprime a 5 bits únicamente los expertos enrutados, que concentran la mayor parte de los parámetros. El pipeline de inferencia incluido en el repositorio normaliza la imagen (aplana transparencia sobre blanco, aplica orientación EXIF, rellena a una vista de 2048 × 2048 sobre gris con remuestreo bicúbico), usa el prompt `<image> SVG:` y decodifica de forma voraz hasta 30.000 tokens, ejecutando codificador y proyector en float32.

## Capacidades

- Generación de SVG a partir de imágenes: vectorización de diagramas, gráficos, planos de CAD y fotografías.
- Comprensión de imagen (image-text-to-text) mediante codificador de visión integrado.
- Generación de código estructurado (SVG como XML válido y parseable).
- Salida de hasta 30.000 tokens por generación en la configuración de referencia.
- Ajuste de temperatura recomendado por el autor: 0 a 0,3 para diagramas, gráficos y CAD; 0,5 a 0,8 para fotografías.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Vectorización de logotipos y elementos gráficos: se introduce una imagen de mapa de bits y el modelo devuelve un SVG editable, útil para equipos de diseño que necesitan escalabilidad sin pérdida.
- Conversión de gráficos e infografías a SVG: permite extraer figuras vectoriales de capturas o PDF rasterizados para reutilizarlas en publicaciones o webs.
- Digitalización de planos y esquemas de CAD: con temperatura baja (0 a 0,3) el modelo genera trazos vectoriales a partir de planos escaneados, facilitando su edición posterior.
- Generación de ilustraciones vectoriales para web: a partir de una foto o boceto se obtiene un SVG ligero que se puede incrustar directamente en HTML.
- Automatización de pipelines de diseño: integrado como paso de conversión imagen→SVG en flujos de preproducción o generación de assets.
- Prototipado en local sobre Apple Silicon: al ejecutarse con MLX y ocupar unos 3 GB, permite probar el flujo completo en un portátil Mac sin GPU dedicada.
- Preparación de material didáctico: convertir diagramas de libros o apuntes en SVG editables para presentaciones y wikis.

## Benchmarks y rendimiento

La model card incluye una comparación de fidelidad frente a la versión BF16 en MLX, medida como divergencia KL media y acuerdo top-1 sobre los SVG de ocho imágenes reservadas (9.066 tokens), además del recuento de SVG válidos en salida voraz.

| Cuantización | Tamaño | KL | Top-1 | SVG válidos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 5-bit | 3,02 GB | 0,0106 | 95,2% | 8/8 |
| Xylolabs MLX 8-bit | 3,932 GB | 0,005305 | 96,29% | 8/8 |
| Xylolabs MLX 4-bit | 2,721 GB | 0,030217 | 92,76% | 8/8 |
| Xylolabs MLX BF16 | 6,68 GB | — | — | 7/8 |

La versión de 5 bits ofrece un equilibrio razonable: reduce el tamaño a menos de la mitad respecto a BF16 con una divergencia KL de 0,0106 y un 95,2% de acuerdo top-1, manteniendo 8/8 SVG válidos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 3 GB solo para pesos; con overhead de inferencia (codificador en float32, caché KV para hasta 30.000 tokens) conviene reservar 6-8 GB o más.
- GPU recomendadas: al ser un formato MLX, está pensado para Apple Silicon (series M1, M2, M3, M4 y superiores). No es directamente ejecutable en CUDA sin reconversión.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 8 GB o más; en GPUs NVIDIA consumer requeriría convertir los pesos a otro formato (no incluido en el repositorio).
- Opciones de despliegue: `mlx-vlm` 0.8.1 con el script `unlimited_svg_mlx.py` incluido en el repositorio. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación puede alcanzar 30.000 tokens por imagen en decodificación voraz, lo que implica tiempos de inferencia considerables.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Formato | Licencia | Enfoque |
|---|---|---:|---|---|---|
| Xylolabs/Unlimited-SVG-MLX-5bit | 3,34 B | 3,02 GB | MLX 5-bit | MIT | Imagen → SVG |
| Xylolabs/Unlimited-SVG-MLX-8bit | 3,34 B | 3,93 GB | MLX 8-bit | MIT | Imagen → SVG |
| Xylolabs/Unlimited-SVG-MLX-4bit | 3,34 B | 2,72 GB | MLX 4-bit | MIT | Imagen → SVG |
| baidu/Unlimited-SVG | 3,34 B | no disponible | safetensors | MIT | Imagen → SVG (original) |

Las alternativas directas son las otras cuantizaciones del mismo modelo publicadas por Xylolabs y el modelo base de Baidu. No se dispone de información sobre otros modelos comparables de la misma categoría (vectorización imagen→SVG) en la documentación proporcionada.

## Limitaciones y advertencias

- Específico de plataforma: los pesos están en formato MLX y requieren Apple Silicon y `mlx-vlm`; no se ejecutan directamente en CUDA ni en CPU sin conversión.
- Dependencia de versión: la model card exige `mlx-vlm` 0.8.1 y el script `unlimited_svg_mlx.py` del propio repositorio; otras versiones pueden no ser compatibles.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado; al generar SVG de hasta 30.000 tokens, existe riesgo de salidas truncadas o XML no válido fuera de las condiciones de prueba.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: MIT, permite uso comercial; el archivo LICENSE es el del modelo base y los cambios se detallan en NOTICE.
- Validación limitada: la evaluación de precisión se basa en solo ocho imágenes reservadas, por lo que la fiabilidad en dominios distintos (fotos complejas, planos densos) no está caracterizada.
- Advertencia de producción: conviene validar la salida SVG (cierre y parseo XML) antes de integrarla en pipelines automáticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Cuantización MLX BF16: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de cuantizaciones: BENCHMARKS.md en el repositorio del modelo
