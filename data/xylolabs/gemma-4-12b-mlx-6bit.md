# Xylolabs/gemma-4-12B-MLX-6bit

## Resumen

gemma-4-12B-MLX-6bit es una versión cuantizada a 6 bits del modelo google/gemma-4-12B, publicada por Xylolabs. Se trata de una conversión de los pesos originales de Google DeepMind al formato MLX, la librería de Apple para ejecutar modelos de aprendizaje automático de forma nativa en chips Apple Silicon (M1 en adelante). El modelo base pertenece a la familia Gemma 4, una colección de modelos multimodales open weights que procesan texto, imagen, vídeo y audio, y que en esta variante de 12B incorpora audio y visión de forma nativa sin codificadores separados.

El modelo resuelve el problema de desplegar un modelo multimodal de 12B parámetros en hardware de consumo Apple con una pérdida de precisión mínima. Según los datos del autor, la cuantización a 6 bits mantiene un acuerdo top-1 del 96,69% en WikiText-2 y del 97,55% en chat respecto al modelo en BF16, con un tamaño de repositorio de 10,1 GB. Esto lo sitúa como una opción práctica para ejecución local en Macs con memoria unificada suficiente.

La relevancia actual radica en que combina tres factores poco habituales: capacidades multimodales (texto, imagen, audio y vídeo), una ventana de contexto de hasta 256K tokens según la documentación de la familia, y un formato optimizado para inferencia local en Apple Silicon. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida (ventana deslizante local e intercalada); variante densa de la familia Gemma 4 |
| Parametros totales | 12B (según denominación del modelo base; recuento no verificado) |
| Parametros activos | no disponible (variante densa, no MoE) |
| Longitud de contexto | hasta 256K tokens (según documentación de la familia Gemma 4; los modelos pequeños de la familia usan 128K) |
| Tipos de cuantizacion | 6 bits (esta release); el autor publica también variantes de 3, 4 y 8 bits |
| Idiomas soportados | más de 140 idiomas (según la model card del modelo base); no se detalla lista específica |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |
| Tamaño del repositorio | 10,1 GB |
| Pipeline | image-text-to-text |
| Modalidades de entrada | texto, imagen, vídeo y audio (audio nativo en E2B, E4B y 12B) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B es un transformer multimodal de la familia Gemma 4 de Google DeepMind. La familia emplea un mecanismo de atención híbrido que intercala atención local de ventana deslizante con atención global, lo que permite manejar contextos largos de hasta 256K tokens con un coste computacional controlado. La variante 12B es densa (no MoE) y está diseñada para ejecución en GPUs de consumo y estaciones de trabajo. Una innovación destacable es su enfoque "encoder-free" para multimodalidad: el modelo procesa audio y visión de forma nativa sin codificadores separados, lo que reduce el tamaño de despliegue y simplifica la ejecución local.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del modelo base menciona variantes preentrenadas e instruidas, y describe los modelos como "diseñados como razonadores altamente capaces con modos de pensamiento configurables". Esta release concreta no entrena el modelo: Xylolabs realiza una conversión y cuantización de los pesos originales a 6 bits en formato MLX. El proceso de cuantización se evalúa midiendo la divergencia KL y el acuerdo top-1 frente al modelo en BF16 sobre WikiText-2, un conjunto de chat y texto reservado, medidos en una NVIDIA H200 con mlx-lm.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (thinking modes) según la familia Gemma 4.
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Comprensión de vídeo y audio de forma nativa en la variante 12B, sin codificadores externos.
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores de la familia.
- Soporte nativo de function calling / tool calling para flujos de agentes.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidades multilingües en más de 140 idiomas.
- Razonamiento multi-paso orientado a agentes autónomos.

## Casos de uso

- Asistente local multimodal en Mac: ejecutar el modelo con mlx-lm en un Mac con memoria unificada suficiente para procesar texto, imágenes y audio en local sin enviar datos a la nube, aprovechando el formato MLX optimizado para Apple Silicon.
- Análisis de documentos con imágenes: extraer y razonar sobre contenido de capturas, gráficos o páginas escaneadas combinando entrada de imagen y texto en una misma conversación.
- Transcripción y comprensión de audio: procesar entradas de audio de forma nativa para tareas de resumen o respuesta a preguntas sobre grabaciones, gracias al soporte de audio integrado en la variante 12B.
- Agentes autónomos con tool calling: construir flujos multi-paso donde el modelo invoca funciones externas (APIs, calculadoras, bases de datos) aprovechando el soporte nativo de function calling y el rol `system`.
- Generación de código en local: usar el modelo como asistente de programación en el portátil del desarrollador, con contexto amplio para incluir varios ficheros y con la ventaja de privacidad de la ejecución local.
- Atención al cliente multilingüe: gestionar conversaciones multi-turno en más de 140 idiomas con contexto largo, desplegando el modelo en infraestructura Apple o exportándolo a otros runtimes.
- Prototipado e investigación: evaluar capacidades multimodales de Gemma 4 en hardware de consumo antes de escalar a despliegues mayores, comparando las variantes de 3, 4, 6 y 8 bits publicadas por el mismo autor.

## Benchmarks y rendimiento

Los datos publicados por el autor miden la fidelidad de la cuantización frente al modelo en BF16 (no son benchmarks de tarea como MMLU o HumanEval). Medidos en NVIDIA H200 con mlx-lm:

| Cuantizacion | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta release) | 10,11 GB | 0,005160 | 96,69% | 0,003740 | 97,55% | 0,008998 | 96,33% | 7/7 |
| MLX 8-bit | 12,65 GB | 0,004251 | 97,52% | 0,002580 | 98,00% | 0,006829 | 97,16% | no disponible |
| MLX 4-bit | 6,90 GB | 0,054240 | 91,54% | 0,036347 | 92,49% | 0,075444 | 88,82% | no disponible |
| MLX 3-bit | 5,978 GB | 0,179380 | 85,35% | 0,119189 | 87,04% | 0,208921 | 83,25% | 7/7 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 10,1 GB, por lo que se necesita al menos esa cantidad de memoria libre para cargar los pesos; conviene reservar margen adicional para el contexto KV y las activaciones (el contexto de 256K puede incrementar sustancialmente el consumo).
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante la librería MLX. Los benchmarks de fidelidad del autor se midieron en NVIDIA H200, pero el formato MLX está pensado para Apple Silicon.
- Cabe en GPU de consumo Apple: sí, en Macs con memoria unificada de 16 GB o más, aunque para contextos largos se recomienda 32 GB o más.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), ecosistema MLX en general. Para otros runtimes habría que reconvertir los pesos, ya que esta release está en formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-4-12B-MLX-6bit (esta release) | 12B | hasta 256K | texto, imagen, vídeo, audio | apache-2.0 | MLX safetensors 6-bit |
| gemma-4-12B-MLX-8bit (mismo autor) | 12B | hasta 256K | texto, imagen, vídeo, audio | apache-2.0 | MLX safetensors 8-bit |
| gemma-4-12B-MLX-4bit (mismo autor) | 12B | hasta 256K | texto, imagen, vídeo, audio | apache-2.0 | MLX safetensors 4-bit |
| google/gemma-4-12B (modelo base) | 12B | hasta 256K | texto, imagen, vídeo, audio | apache-2.0 | safetensors (BF16) |

La comparativa más directa es con las otras cuantizaciones del mismo autor: la de 8 bits ofrece mayor fidelidad (97,52% top-1 en WikiText-2) a costa de 2,5 GB más; la de 4 bits reduce el tamaño a 6,9 GB pero cae al 91,54% de acuerdo top-1. La de 6 bits equilibra ambos factores. No se dispone de datos de benchmarks de tarea para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce una degradación medible respecto a BF16: divergencia KL de 0,005160 en WikiText-2 y acuerdo top-1 del 96,69%. Para tareas sensibles a la precisión numérica conviene considerar la variante de 8 bits.
- El recuento de parámetros (12B) no está verificado en la información disponible; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se detalla la composición del dataset de entrenamiento ni si hubo RLHF/DPO, por lo que no se pueden evaluar sesgos conocidos de forma específica.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado tasas de alucinación en la información disponible.
- El formato MLX limita el despliegue a entornos Apple Silicon o a runtimes que lo soporten; para vLLM, llama.cpp u otros sería necesario reconvertir los pesos.
- El contexto de 256K es una cifra de la familia Gemma 4; debe verificarse el comportamiento real a esa longitud en la variante cuantizada, ya que el consumo de memoria del KV cache puede ser elevado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base google/gemma-4-12B y sus avisos asociados.
- El modelo tiene solo 72 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria de esta release concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit
- Informe técnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
