# Xylolabs/Unlimited-SVG-MLX-8bit

## Resumen

Unlimited-SVG MLX 8-bit es una cuantización en 8 bits del modelo baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Baidu que convierte una imagen de entrada en un gráfico vectorial SVG como salida. La versión aquí descrita la publica Xylolabs y está empaquetada para el framework MLX de Apple, lo que permite ejecutar el modelo en hardware Apple Silicon mediante la librería mlx-vlm.

El modelo emplea una arquitectura Mixture of Experts (MoE) con un codificador de visión, un proyector y un decodificador de lenguaje; las capas lineales del decodificador, los embeddings y la cabeza de salida se cuantizan en 8 bits afín con grupo 64, mientras que el codificador de visión, el proyector, el router de expertos y las normas se mantienen en bfloat16. El repositorio ocupa 3,9 GB y genera SVG válidos en las 8 imágenes de evaluación de la model card, con una divergencia KL media de 0,0053 respecto a la versión BF16.

Su relevancia radica en que ofrece una alternativa ligera (frente a los 6,67 GB de la versión BF16) para vectorizar imágenes en local sobre Mac, con licencia MIT y sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con codificador de visión, proyector y decodificador de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la decodificación se limita a 30.000 tokens en el script de ejemplo) |
| Tipos de cuantizacion | 8-bit afín (grupo 64) en capas lineales del decodificador, embeddings y cabeza de salida; bfloat16 en codificador de visión, proyector, router de expertos y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG es un modelo multimodal image-text-to-text con arquitectura MoE. La versión de Xylolabs conserva la arquitectura del original y aplica cuantización de 8 bits afín con grupo 64 a las capas lineales del decodificador, los embeddings y la cabeza de salida, dejando en bfloat16 el codificador de visión, el proyector, el router de expertos y las normas. El pipeline de inferencia procesa la imagen de entrada aplanando la transparencia sobre blanco, aplicando la orientación EXIF y rellenándola hasta una vista única de 2048 × 2048 sobre gris (127, 127, 127) con remuestreo bicúbico y sin mosaicos; el codificador de visión y el proyector se ejecutan en float32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card no documenta innovaciones técnicas adicionales más allá de la propia cuantización y del proceso de preprocesado de imagen descrito.

## Capacidades

- Generación de SVG a partir de imágenes (image-to-SVG): el modelo recibe una imagen y produce código SVG como texto.
- Procesamiento multimodal image-text-to-text con codificador de visión y proyector.
- Decodificación autoregresiva con modo greedy hasta 30.000 tokens (según el script de ejemplo).
- Ajuste de temperatura recomendado por Baidu: 0 a 0,3 para diagramas, gráficos y CAD; 0,5 a 0,8 para fotografías.
- Soporte de conversación (etiqueta conversational en los tags del repositorio).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas.

## Casos de uso

- Vectorización de logotipos e iconos: el modelo convierte una imagen raster de un logotipo en SVG editable, lo que permite escalar sin pérdida y reutilizar el resultado en diseño web o impresión; la licencia MIT facilita su integración en herramientas internas.
- Digitalización de diagramas técnicos y esquemas: con temperatura baja (0 a 0,3) el modelo genera SVG para diagramas, gráficos y planos CAD, adecuado para pipelines de documentación técnica que necesiten vectores en lugar de capturas.
- Conversión de gráficos y charts a SVG: a partir de una captura de un gráfico se obtiene un SVG que puede editarse o animarse posteriormente en informes y presentaciones.
- Procesamiento local en Mac: al estar empaquetado para MLX y ocupar 3,9 GB, puede ejecutarse en Apple Silicon sin conexión a servicios externos, útil para flujos con requisitos de privacidad o entornos sin red.
- Generación de ilustraciones vectoriales a partir de fotografías: con temperatura de 0,5 a 0,8 el modelo produce SVG a partir de fotos, aplicable a la creación de assets para web o apps.
- Automatización de pipelines de diseño: el script de ejemplo permite integrar la conversión imagen-a-SVG en procesos batch (por ejemplo, vectorizar un lote de iconos) mediante llamadas a `unlimited_svg_mlx.py`.
- Prototipado de interfaces: convertir bocetos o capturas en SVG para maquetas o componentes reutilizables en desarrollo frontend.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización respecto a la versión MLX BF16, medidas sobre los SVG de ocho imágenes de evaluación (9.066 tokens, con la imagen en contexto; el SVG de la fotografía se corta en sus primeros 4.000 tokens). "Valid SVG" cuenta las salidas greedy en esas imágenes que cierran y se parsean como XML.

| Cuantización | Tamaño | KL | Top-1 | SVG válidos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,0053 | 96,3% | 8/8 |
| Xylolabs MLX 5-bit | 3,013554857 GB | 0,010589 | 95,21% | 8/8 |
| Xylolabs MLX 4-bit | 2,710778485 GB | 0,030217 | 92,76% | 8/8 |
| Xylolabs MLX BF16 | 6,67 GB | - | - | 7/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio de pesos ocupa 3,9 GB; se necesita memoria adicional para el codificador de visión (en float32), el proyector y el contexto de hasta 30.000 tokens, por lo que el requisito real supera los 3,9 GB.
- Hardware objetivo: Apple Silicon (MLX); no se indica compatibilidad con GPU NVIDIA ni CUDA.
- No se especifica si cabe en GPU de consumo; el modelo está orientado a Mac con memoria unificada.
- Despliegue: mlx-vlm 0.8.1 y el script `unlimited_svg_mlx.py` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | KL vs BF16 | Top-1 | SVG válidos | Licencia |
|---|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 3,92 GB | 0,0053 | 96,3% | 8/8 | MIT |
| Xylolabs MLX 5-bit | 3,013554857 GB | 0,010589 | 95,21% | 8/8 | MIT |
| Xylolabs MLX 4-bit | 2,710778485 GB | 0,030217 | 92,76% | 8/8 | MIT |
| Xylolabs MLX BF16 | 6,67 GB | - | - | 7/8 | MIT |

No se dispone de comparativas con otros modelos de image-to-SVG en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluación de sesgos.
- Riesgo de alucinación: no se documenta; al ser un modelo generativo de SVG, las salidas pueden contener elementos no presentes en la imagen.
- Contexto e idioma: la longitud de contexto no está disponible y los idiomas soportados no se especifican.
- Licencia MIT, por lo que se permite uso comercial según los términos de la licencia; el archivo LICENSE es el del modelo base de Baidu y los cambios se listan en NOTICE.
- La cuantización 8-bit introduce una divergencia KL media de 0,0053 y una concordancia top-1 del 96,3% respecto a BF16, lo que implica pequeñas diferencias en las salidas.
- La ejecución requiere mlx-vlm 0.8.1 y el script del repositorio; no se garantiza compatibilidad con otras versiones.
- El preprocesado de imagen es específico (fondo gris 127, vista 2048 × 2048, sin mosaicos) y debe respetarse para reproducir los resultados.
- La decodificación en el script de ejemplo se limita a 30.000 tokens y es greedy; salidas más largas pueden truncarse.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Versión MLX 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Versión MLX 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Versión MLX BF16: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Benchmarks completos: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit/blob/main/BENCHMARKS.md
- Gráfico de KL por tamaño de cuantización: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de concordancia top-1: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit/resolve/main/accuracy-top1-dark.png
- MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
