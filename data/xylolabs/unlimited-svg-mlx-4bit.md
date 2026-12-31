# Xylolabs/Unlimited-SVG-MLX-4bit

## Resumen

Unlimited-SVG-MLX-4bit es una cuantización en 4 bits para MLX del modelo baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text especializado en convertir imágenes en gráficos vectoriales SVG. Lo publica Xylolabs, que también distribuye variantes de 5, 6 y 8 bits, y está pensado para ejecutarse en Apple Silicon mediante la librería mlx-vlm.

El modelo resuelve el problema de la vectorización automática: recibe una imagen y genera código SVG válido y editable, en lugar de una imagen rasterizada. Es relevante porque permite ejecutar un modelo MoE multimodal de Baidu en hardware de consumo Apple con un peso de repositorio de 2,7 GB, manteniendo una fidelidad alta respecto al modelo original en BF16 (divergencia KL media de 0,045 y 93,31 % de acuerdo top-1 en la evaluación del autor).

La ficha cubre la variante cuantizada de Xylolabs; los datos de arquitectura, entrenamiento y benchmarks del modelo original no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (vision encoder + projector + modelo de lenguaje con mezcla de expertos), según las etiquetas del repositorio |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y el autor indica que no se infiera el tamaño de los pesos a partir de él) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con grupo 64 en los expertos enrutados; 8-bit affine con grupo 64 en atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida; BF16 en el encoder de visión, el proyector, el router de expertos y las capas de normalización |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), tamaño del repositorio 2,7 GB |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es un MoE multimodal de Baidu que recibe una imagen y produce SVG como texto. La cuantización de Xylolabs aplica precisión mixta: los expertos enrutados se cuantizan a 4 bits (affine, grupo 64), mientras que las capas más sensibles (atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida) se mantienen a 8 bits, y el encoder de visión, el proyector, el router y las normalizaciones permanecen en BF16. El script de inferencia `unlimited_svg_mlx.py` ejecuta el encoder de visión y el proyector en float32.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La model card menciona una actualización de los pesos el 2026-12-30 basada en una actualización de Baidu del 14 de diciembre. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal en el material disponible.

## Capacidades

- Generación de SVG a partir de una imagen: el pipeline es image-text-to-text y la salida esperada es código SVG válido con etiqueta de cierre.
- Preprocesado específico en el script incluido: aplanado de transparencia sobre blanco, aplicación de orientación EXIF, relleno a una vista de 2048 x 2048 sobre gris (127, 127, 127) con remuestreo bicúbico y prompt `<image> SVG:`.
- Generación determinista (greedy) y generación con muestreo: el autor recomienda `--temperature 0.6` para fotografías.
- Capacidad multimodal de entrada: acepta imágenes y texto como entrada.
- No hay constancia en la información proporcionada de soporte de tool calling, function calling, agentes, modo de razonamiento ni capacidades de audio. El apartado de la model card sobre "quickstart con agentes" se refiere a instrucciones para que un agente de código ejecute el script, no a capacidades del modelo.
- Capacidades multilingües: no disponible.

## Casos de uso

- Vectorización de logotipos para diseño gráfico: se le pasa un logotipo rasterizado en PNG y se obtiene un SVG editable que un diseñador puede retocar en Illustrator o Inkscape, evitando el trazado manual.
- Conversión de iconos para interfaces web: puede integrarse en un pipeline que convierta un conjunto de iconos PNG en SVG para reducir peso y permitir escalado sin pérdida en aplicaciones web.
- Digitalización de bocetos técnicos o esquemas: el modelo puede transformar fotografías de diagramas en SVG que luego se corrigen manualmente y se publican en documentación técnica.
- Automatización de activos gráficos en CI/CD: un script en Apple Silicon puede generar variantes SVG de activos de marca como paso de build, con el script `unlimited_svg_mlx.py` como pieza invocable.
- Prototipado rápido de ilustraciones a partir de fotografías: con la temperatura recomendada de 0,6 el modelo produce SVG aproximados que sirven como base para ilustraciones vectoriales posteriores.
- Aplicaciones de accesibilidad y escalabilidad gráfica: convertir capturas rasterizadas en gráficos vectoriales que funcionan bien en pantallas de alta densidad o en impresión.
- Experimentación en investigación sobre image-to-SVG: el modelo y su benchmark asociado (Unlimited SVG Bench, con 500 imágenes de 15 categorías y 22.796 comprobaciones visuales) permiten evaluar y comparar generadores de SVG.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al modelo en BF16 en mlx-vlm 0.8.1, sobre ocho imágenes reservadas (9.174 tokens SVG con la imagen en contexto; el SVG de la fotografía se trunca a sus primeros 4.000 tokens). "Valid SVG" cuenta las salidas greedy que cierran `` y son XML válido.

| Cuantizacion | Tamano | KL media | Acuerdo top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,010599 | 96,29 % | 8/8 |
| Xylolabs MLX 6-bit | 3,32 GB | 0,011779 | 95,97 % | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,016969 | 95,24 % | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,045011 | 93,31 % | 8/8 |

El autor remite a BENCHMARKS.md para métricas completas y a SSIM/PSNR de las imágenes renderizadas. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos de terceros.

## Requisitos de hardware

- El repositorio pesa 2,7 GB, por lo que los pesos cuantizados caben holgadamente en la memoria unificada de un Mac con Apple Silicon; el autor no publica una cifra de VRAM o memoria estimada para inferencia.
- Hardware objetivo: Apple Silicon con la librería mlx-vlm 0.8.1. No hay información sobre latencia o throughput medidos.
- No se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con backends como vLLM, llama.cpp, Ollama o TGI: el formato MLX y la dependencia de mlx-vlm restringen el despliegue al ecosistema Apple.
- La ejecución del encoder de visión y el proyector en float32 y el relleno a 2048 x 2048 implican un pico de memoria superior al tamaño de los pesos, aunque el autor no lo cuantifica.
- Existen variantes de 5, 6 y 8 bits del mismo conversor (3,01 GB, 3,32 GB y 3,92 GB) para equipos con más memoria o requisitos de fidelidad superiores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Unlimited-SVG-MLX-4bit (esta ficha) | no disponible | no disponible | KL 0,045 frente a BF16, 93,31 % top-1, 8/8 SVG válidos | MIT | Hugging Face, MLX, 2,7 GB |
| Xylolabs/Unlimited-SVG-MLX-6bit | no disponible | no disponible | KL 0,0118, 95,97 % top-1, 8/8 SVG válidos | MIT | Hugging Face, MLX, 3,32 GB |
| Xylolabs/Unlimited-SVG-MLX-8bit | no disponible | no disponible | KL 0,0106, 96,29 % top-1, 8/8 SVG válidos | MIT | Hugging Face, MLX, 3,92 GB |
| baidu/Unlimited-SVG (modelo base en BF16) | no disponible | no disponible | referencia de la evaluación de cuantización | MIT | Hugging Face, ModelScope |

No hay en la información disponible datos de modelos comparables de otros autores para image-to-SVG.

## Limitaciones y advertencias

- La ventana de contexto y los parámetros del modelo base no están documentados en la información proporcionada; debe consultarse la model card de baidu/Unlimited-SVG antes de planificar integraciones.
- La cuantización a 4 bits degrada la fidelidad de forma notable respecto a 5, 6 y 8 bits (KL 0,045 frente a 0,0169, 0,0118 y 0,0106), aunque mantiene 8/8 SVG válidos en la evaluación del autor sobre solo ocho imágenes.
- La evaluación de fidelidad se realizó sobre ocho imágenes reservadas, una muestra reducida; no sustituye a una validación con el corpus de producción propio.
- El prompt de la fotografía se trunca a 4.000 tokens SVG en la evaluación, lo que indica que las salidas fotográficas pueden superar esa longitud y las ventanas de contexto disponibles.
- El script de inferencia impone un preprocesado muy específico (relleno a 2048 x 2048 sobre gris, prompt `<image> SVG:`); desviarse de él puede reducir la calidad de salida.
- No se documentan sesgos conocidos, riesgo de alucinación ni comportamiento multilingüe.
- La licencia MIT del repositorio coincide con la del modelo base según el autor, pero se recomienda verificar el archivo LICENSE y el NOTICE del repositorio para los cambios de conversión.
- El despliegue está limitado a MLX/mlx-vlm 0.8.1 en Apple Silicon; no hay soporte documentado para servidores con GPU NVIDIA.
- Los pesos se actualizaron el 2026-12-30 con la revisión de Baidu del 14 de diciembre; las descargas anteriores quedan obsoletas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Modelo base en ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Repositorio de código de Baidu: https://github.com/baidu/Unlimited-SVG
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-4bit/
- Paper técnico (arXiv): https://arxiv.org/abs/2612.24780
- Blog del modelo: https://Unlimited-SVG.github.io
- Benchmark Unlimited SVG Bench: https://github.com/ernie-research/Unlimited-SVG-Bench
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Variante 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit
- Variante 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Archivos de métricas del repositorio: BENCHMARKS.md y accuracy-by-size.csv (en https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit)
