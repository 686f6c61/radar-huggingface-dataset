# Xylolabs/Unlimited-SVG-MLX-8bit

## Resumen

Unlimited-SVG MLX 8-bit es una cuantización en 8 bits del modelo baidu/Unlimited-SVG, publicada por Xylolabs para su ejecución sobre MLX, el framework de Apple para silicio propio (Apple Silicon). El modelo resuelve una tarea muy concreta: recibe una imagen como entrada y genera un SVG (gráfico vectorial escalable) como salida, lo que lo sitúa en la categoría image-text-to-text con especialización en vectorización de diagramas, gráficos y fotografías.

La arquitectura es de tipo mezcla de expertos (MoE) con un codificador de visión y un proyector multimodal, según los tags del repositorio y las indicaciones de la model card sobre qué capas se cuantizan y cuáles permanecen en bfloat16. El repositorio ocupa 3,9 GB y la cuantización 8-bit se aplica a las capas lineales del decodificador, embeddings y cabeza de salida, mientras que el codificador de visión, el proyector, el router de expertos y las normas se mantienen en bfloat16.

Su relevancia actual radica en que permite ejecutar localmente en hardware Apple una tarea de conversión imagen-a-SVG con una fidelidad muy alta respecto al modelo original en BF16: la model card reporta una divergencia KL media de 0,0053 y un 96,3 % de acuerdo top-1 frente a BF16, con 8 de 8 SVGs válidos en el conjunto de evaluación. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con codificador de visión y proyector multimodal (según tags y model card) |
| Parametros totales | no disponible (el recuento del repositorio no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la decodificación se limita a 30.000 tokens de salida) |
| Tipos de cuantizacion | 8-bit affine (grupo 64) en capas lineales del decodificador, embeddings y cabeza de salida; bfloat16 en codificador de visión, proyector, router de expertos y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG emplea una arquitectura de mezcla de expertos con un codificador de visión que procesa la imagen de entrada y un proyector que la alinea con el espacio del decodificador de lenguaje, que genera el SVG como secuencia de texto. La cuantización de Xylolabs mantiene en bfloat16 los componentes sensibles a la precisión (codificador de visión, proyector, router de expertos y normas) y aplica cuantización affine de 8 bits con grupo 64 a las capas lineales del decodificador, los embeddings y la cabeza de salida.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta cuantización tampoco detalla innovaciones de decodificación más allá de que el script de referencia usa decodificación greedy con un máximo de 30.000 tokens y ejecuta el codificador de visión y el proyector en float32. El preprocesado de imagen aplana la transparencia sobre blanco, aplica la orientación EXIF, rellena a una vista única de 2048 × 2048 sobre gris (127, 127, 127) con remuestreo bicúbico y sin tiles, y usa el prompt `<image> SVG:`.

## Capacidades

- Conversión de imagen a SVG: dada una imagen, genera un gráfico vectorial escalable como texto.
- Especialización en diagramas, gráficos y CAD, con temperatura recomendada de 0 a 0,3 según Baidu.
- Manejo de fotografías, con temperatura recomendada de 0,5 a 0,8.
- Procesamiento multimodal imagen-texto: el pipeline declarado es image-text-to-text.
- Generación de secuencias largas: hasta 30.000 tokens de salida en la configuración de referencia.
- Ejecución local en Apple Silicon mediante MLX y mlx-vlm 0.8.1.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Vectorización de diagramas técnicos: a partir de capturas de esquemas, planos o diagramas de flujo, el modelo genera SVG editables que se pueden retocar en Illustrator o Inkscape, gracias a su especialización en diagramas con temperatura baja.
- Conversión de gráficos y charts a SVG: para informes o dashboards, se pueden transformar imágenes de gráficos en vectores escalables que mantienen la legibilidad a cualquier resolución.
- Digitalización de bocetos CAD: con temperatura de 0 a 0,3, el modelo convierte bocetos o planos rasterizados en SVG aptos para flujos de diseño asistido.
- Reconstrucción vectorial de logotipos e iconos: útil en equipos de diseño que reciben activos en mapa de bits y necesitan versiones vectoriales editables.
- Procesamiento por lotes en local: al ejecutarse sobre MLX en Apple Silicon, permite automatizar la conversión de carpetas de imágenes sin enviar datos a servicios en la nube, relevante por privacidad.
- Integración en pipelines de documentación: generar SVGs a partir de capturas para documentación técnica o manuales, con salida XML parseable y verificable.
- Prototipado rápido de assets vectoriales: para equipos que trabajan en macOS y quieren una alternativa local a servicios de vectorización, con licencia MIT para uso comercial.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de la cuantización frente al modelo en BF16 sobre los SVGs de ocho imágenes reservadas (9.066 tokens, con la imagen en contexto; el SVG de la fotografía se corta en sus primeros 4.000 tokens). La columna "Valid SVG" cuenta las salidas greedy que cierran y parsean como XML.

| Cuantización | Tamano | KL media | Top-1 | SVG válidos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,93 GB | 0,0053 | 96,3 % | 8/8 |
| Xylolabs MLX 5-bit | 3,02 GB | 0,010589 | 95,21 % | 8/8 |
| Xylolabs MLX 4-bit | 2,72 GB | 0,030217 | 92,76 % | 8/8 |
| Xylolabs MLX BF16 | 6,68 GB | - | - | 7/8 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 3,9 GB, por lo que se necesita al menos ese espacio en memoria unificada para cargar los pesos; hay que añadir el overhead del runtime, el codificador de visión en float32 y el búfer de la imagen de 2048 × 2048.
- Hardware recomendado: equipos Apple Silicon con memoria unificada suficiente; no se documentan requisitos para GPU NVIDIA.
- Cabe en consumer hardware Apple: sí, en Mac con Apple Silicon; el tamaño de 3,9 GB es asequible para configuraciones de memoria unificada moderadas.
- Opciones de despliegue: MLX con mlx-vlm 0.8.1 y el script `unlimited_svg_mlx.py` incluido en el repositorio; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La comparación más directa disponible es entre las distintas cuantizaciones del mismo modelo publicadas por Xylolabs, ya que no se dispone de información sobre otros modelos de conversión imagen-a-SVG comparables.

| Modelo | Tamano | KL media | Top-1 | SVG válidos | Licencia |
|---|---:|---:|---:|---:|---|
| Unlimited-SVG MLX 8-bit | 3,93 GB | 0,0053 | 96,3 % | 8/8 | MIT |
| Unlimited-SVG MLX 5-bit | 3,02 GB | 0,010589 | 95,21 % | 8/8 | MIT |
| Unlimited-SVG MLX 4-bit | 2,72 GB | 0,030217 | 92,76 % | 8/8 | MIT |
| Unlimited-SVG MLX BF16 | 6,68 GB | - | - | 7/8 | MIT |

Frente a modelos de propósito general con capacidades de visión, no se dispone de datos de benchmarks comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un modelo entrenado por Baidu, puede heredar sesgos de sus datos de entrenamiento, no disponibles.
- Riesgo de alucinación: como modelo generativo de texto, puede producir SVG mal formados o con elementos inexistentes; la propia model card verifica que las salidas parseen como XML.
- La evaluación de fidelidad se realizó sobre solo ocho imágenes y 9.066 tokens, una muestra pequeña que limita la generalización de las métricas reportadas.
- El SVG de la fotografía en el conjunto de evaluación se corta en sus primeros 4.000 tokens, lo que puede no reflejar el comportamiento en fotografías complejas.
- Idiomas soportados no disponibles; el prompt de referencia está en inglés (`<image> SVG:`).
- Longitud de contexto no disponible; la salida se limita a 30.000 tokens en la configuración de referencia.
- Dependencia de MLX y mlx-vlm 0.8.1: no es portable a otros runtimes sin conversión adicional.
- Licencia MIT, que permite uso comercial, pero el archivo LICENSE corresponde al modelo base de Baidu y los cambios se listan en NOTICE; conviene revisar ambos.
- El recuento de parámetros del repositorio no está verificado, por lo que no debe inferirse el tamaño del modelo a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Cuantización 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Cuantización 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Versión BF16: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Benchmarks completos: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit/blob/main/BENCHMARKS.md
- MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
