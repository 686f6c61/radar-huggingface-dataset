# Xylolabs/Unlimited-SVG-MLX-4bit

## Resumen

Unlimited-SVG MLX 4-bit es una cuantización de 4 bits del modelo baidu/Unlimited-SVG, desarrollada por Xylolabs y publicada en formato compatible con MLX, el framework de Apple para ejecución de modelos en silicio de la compañía. El modelo resuelve una tarea concreta: recibe una imagen como entrada y genera un SVG (gráfico vectorial escalable) como salida, lo que lo sitúa en la categoría image-text-to-text con salida estructurada en código vectorial.

El modelo base procede de Baidu y emplea una arquitectura de mezcla de expertos (MoE), según las etiquetas del repositorio. La cuantización de Xylolabs aplica 4 bits afines con grupo de 64 a los expertos enrutados, 8 bits a la atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida, y mantiene en bfloat16 el codificador de visión, el proyector, el router de expertos y las normalizaciones. El resultado ocupa 2,72 GB en disco, frente a los 6,68 GB de la versión BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de conversión imagen a SVG en hardware Apple con un coste de memoria reducido y una fidelidad de cuantización medida (divergencia KL de 0,0302 y 92,8 % de acuerdo top-1 respecto a BF16). Es una opción práctica para pipelines de vectorización de diagramas, gráficos y fotografías en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con codificador de visión, proyector y decodificador; etiquetada como deepseekocr en los tags |
| Parametros totales | no disponible (el recuento no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; la decodificación se limita a 30.000 tokens de salida |
| Tipos de cuantizacion | 4-bit affine (grupo 64) en expertos enrutados; 8-bit affine (grupo 64) en atención, expertos compartidos, primera capa densa, embeddings y cabeza de salida; bfloat16 en codificador de visión, proyector, router y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, librería mlx (MLX) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG es un modelo multimodal de tipo imagen-texto a texto con arquitectura de mezcla de expertos, según los tags del repositorio (moe, deepseekocr). La canalización incluye un codificador de visión, un proyector que alinea las representaciones visuales con el espacio del decodificador, y un decodificador de lenguaje que emite el SVG como secuencia de tokens. La cuantización de Xylolabs preserva en bfloat16 los componentes sensibles a la precisión (codificador de visión, proyector, router de expertos y normas) y aplica 4 bits solo a los expertos enrutados, lo que reduce el tamaño sin degradar gravemente la calidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La única innovación técnica documentada es el esquema de cuantización mixta descrito, junto con el procedimiento de inferencia del script `unlimited_svg_mlx.py`: aplanado de transparencia sobre blanco, aplicación de orientación EXIF, padding a una vista única de 2048 × 2048 sobre gris (127, 127, 127) con remuestreo bicúbico y sin tiles, prompt `<image> SVG:` y decodificación greedy hasta 30.000 tokens, con codificador de visión y proyector en float32.

## Capacidades

- Conversión de imagen a SVG: recibe una imagen y genera código vectorial escalable como salida.
- Procesamiento multimodal imagen-texto: el pipeline es image-text-to-text.
- Generación de código estructurado: la salida es SVG, que debe cerrar y parsear como XML.
- Adecuado para diagramas, gráficos y CAD (temperatura recomendada 0 a 0,3) y para fotografías (temperatura 0,5 a 0,8).
- Decodificación greedy determinista disponible para resultados reproducibles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.

## Casos de uso

- Vectorización de diagramas técnicos: el modelo convierte esquemas y diagramas de flujo en SVG editable, adecuado porque Baidu recomienda temperatura baja (0 a 0,3) para este tipo de contenido y la salida es XML parseable.
- Digitalización de gráficos y charts: a partir de una captura de un gráfico, el modelo genera el SVG correspondiente, útil para reconstruir visualizaciones en documentación o presentaciones.
- Conversión de planos CAD a vectores: con temperatura baja, el modelo puede transformar bocetos o planos rasterizados en SVG para su posterior edición en herramientas vectoriales.
- Vectorización de logotipos e iconos: la salida SVG permite escalado sin pérdida, lo que resulta práctico para assets de diseño que deben reutilizarse a distintos tamaños.
- Procesamiento local en Mac: al ejecutarse con MLX y ocupar 2,72 GB, el modelo cabe en equipos Apple con memoria unificada moderada, lo que permite vectorizar imágenes sin enviar datos a la nube.
- Pipeline de conversión por lotes: el script de inferencia acepta una imagen y produce un SVG, de modo que puede encadenarse en un bucle para procesar carpetas de imágenes con decodificación greedy y resultados reproducibles.
- Reconstrucción de fotografías como SVG: con temperatura 0,5 a 0,8, el modelo puede generar representaciones vectoriales estilizadas de fotografías para ilustración o arte vectorial.

## Benchmarks y rendimiento

Los datos publicados comparan la cuantización con las versiones de mayor precisión del mismo autor sobre ocho imágenes reservadas (9.066 tokens, con la imagen en contexto; el SVG de la fotografía se corta en sus primeros 4.000 tokens). La divergencia KL se mide respecto a MLX BF16 y el acuerdo top-1 sobre los SVG generados.

| Cuantizacion | Tamano | KL | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,72 GB | 0,0302 | 92,8 % | 8/8 |
| Xylolabs MLX 8-bit | 3,93 GB | 0,005305 | 96,29 % | 8/8 |
| Xylolabs MLX 5-bit | 3,02 GB | 0,010589 | 95,21 % | 8/8 |
| Xylolabs MLX BF16 | 6,68 GB | - | - | 7/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 2,72 GB; el script ejecuta el codificador de visión y el proyector en float32, por lo que el consumo real de memoria unificada será superior al tamaño de los pesos.
- Hardware objetivo: Apple Silicon con MLX (memoria unificada); no se documenta soporte para GPU NVIDIA.
- Cabe en equipos Apple con memoria unificada moderada; no se especifican modelos concretos de Mac.
- Despliegue: `mlx-vlm` 0.8.1 junto con el script `unlimited_svg_mlx.py` incluido en el repositorio; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | KL vs BF16 | Top-1 | SVG validos | Licencia |
|---|---:|---|---:|---:|---:|---|
| Xylolabs Unlimited-SVG MLX 4-bit | 2,72 GB | 4-bit mixta | 0,0302 | 92,8 % | 8/8 | MIT |
| Xylolabs Unlimited-SVG MLX 5-bit | 3,02 GB | 5-bit mixta | 0,010589 | 95,21 % | 8/8 | MIT |
| Xylolabs Unlimited-SVG MLX 8-bit | 3,93 GB | 8-bit mixta | 0,005305 | 96,29 % | 8/8 | MIT |
| Xylolabs Unlimited-SVG MLX BF16 | 6,68 GB | bfloat16 | - | - | 7/8 | MIT |

No se dispone de información sobre modelos alternativos de otros autores para la tarea imagen a SVG en la documentación proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo a partir del tamaño de los pesos.
- La evaluación se realizó sobre solo ocho imágenes reservadas, por lo que las métricas de fidelidad tienen una base muestral muy reducida.
- La salida puede no ser siempre SVG válido: en BF16 se obtuvieron 7/8 SVG válidos, lo que indica riesgo de salidas mal formadas que no parsean como XML.
- Riesgo de alucinación visual: al tratarse de un modelo generativo de imagen a código, puede omitir o inventar elementos respecto a la imagen de entrada.
- La longitud de contexto no está documentada; la decodificación se corta a 30.000 tokens, lo que limita la complejidad de los SVG generados.
- Idiomas soportados no disponibles; no se documenta comportamiento multilingüe.
- Licencia MIT, que permite uso comercial, pero el archivo LICENSE es el del modelo base y los cambios se listan en NOTICE; conviene revisar ambos.
- Requiere `mlx-vlm` 0.8.1 y el script específico del repositorio; no es un formato portable a otros runtimes sin conversión.
- La inferencia está ligada al ecosistema MLX y Apple Silicon; no hay soporte documentado para CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Cuantización 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Cuantización 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Versión BF16: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Benchmarks completos: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit/blob/main/BENCHMARKS.md
- MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
