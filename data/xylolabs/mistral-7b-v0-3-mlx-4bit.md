# Xylolabs/Mistral-7B-v0.3-MLX-4bit

## Resumen

Xylolabs/Mistral-7B-v0.3-MLX-4bit es una cuantización en 4 bits del modelo Mistral-7B-v0.3 de Mistral AI, publicada por Xylolabs y empaquetada en el formato MLX para su ejecución en Apple Silicon. El modelo base es un transformer denso de 7.000 millones de parámetros con una ventana de contexto de 32.000 tokens y licencia Apache-2.0. Esta variante reduce el peso del repositorio a 4,2 GB, lo que permite ejecutar el modelo en equipos Apple con memoria unificada.

La relevancia de esta ficha radica en que ofrece un punto de partida práctico para desarrolladores que trabajan en macOS y quieren ejecutar un modelo de 7B con contexto largo sin depender de GPUs dedicadas. La cuantización a 4 bits introduce una degradación medible frente al modelo BF16 de referencia, documentada por el autor mediante métricas de divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out.

El repositorio pertenece a una familia de cuantizaciones (3, 4, 6 y 8 bits) del mismo modelo base, lo que facilita elegir el equilibrio entre tamaño y fidelidad según la memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral-7B-v0.3) |
| Parametros totales | 7.000 millones (modelo base; el recuento del repo cuantizado no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (según la model card) |
| Tipos de cuantizacion | 4 bits (formato MLX); la familia incluye también 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base, Mistral-7B-v0.3, es un transformer denso de 7.000 millones de parámetros desarrollado por Mistral AI, con atención de ventana deslizante y una longitud de contexto de 32.000 tokens. Esta variante no modifica la arquitectura: aplica una cuantización de 4 bits (por debajo de 4,5 bits por peso, según la model card) sobre los pesos del modelo base y los empaqueta en el formato MLX, orientado a la ejecución en Apple Silicon mediante la librería `mlx-lm`.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco describe el algoritmo exacto de cuantización empleado por Xylolabs, más allá de indicar que se trata de una cuantización de 4 bits. El autor publica métricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1) para cada nivel de cuantización de la familia, lo que permite evaluar el coste de la compresión.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de 32.000 tokens.
- Razonamiento y respuesta a instrucciones heredados del modelo base Mistral-7B-v0.3.
- Generación de código y matemáticas básicas, según las capacidades del modelo base.
- Capacidades multilingües del modelo base (la model card no especifica la lista de idiomas).
- Ejecución local en Apple Silicon mediante `mlx-lm`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente de texto local en macOS: el modelo puede ejecutarse en un Mac con Apple Silicon usando `mlx-lm`, sin GPU dedicada, gracias a sus 4,2 GB de pesos en 4 bits. Es adecuado para prototipos y uso personal donde la privacidad o la ausencia de conexión son requisitos.
- Procesamiento de documentos largos: la ventana de 32.000 tokens permite resumir, extraer información o responder preguntas sobre documentos extensos en una sola pasada, siempre que la degradación de la cuantización a 4 bits sea aceptable para la tarea.
- Generación de código asistida en entornos locales: puede integrarse en editores o scripts de macOS para autocompletado y explicación de código, con la ventaja de no enviar datos a servicios externos.
- Prototipado de pipelines de generación de texto: sirve para validar prompts, flujos de conversación y formatos de salida antes de migrar a un modelo mayor o a un despliegue en servidor.
- Evaluación comparativa de cuantizaciones: al existir variantes de 3, 4, 6 y 8 bits del mismo modelo base, este repositorio permite medir en un caso real el compromiso entre memoria y calidad (KL y top-1) para elegir el nivel adecuado.
- Educación e investigación en inferencia local: útil para estudiar el efecto de la cuantización en modelos de 7B y para reproducir las métricas publicadas por el autor sobre WikiText-2 y conjuntos de chat.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a la referencia BF16 para la familia de cuantizaciones de Xylolabs. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantización | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,203 | 0,017594 | 93,20 % | 0,012895 | 94,82 % | 0,016213 | 93,12 % | - |
| Xylolabs MLX 8-bit | 7,701 | 0,000534 | 98,74 % | 0,000475 | 99,06 % | 0,000659 | 98,86 % | - |
| Xylolabs MLX 6-bit | 6,070 | 0,001082 | 98,26 % | 0,000843 | 98,76 % | 0,000899 | 98,35 % | 6/7 |
| Xylolabs MLX 3-bit | 3,528 | 0,057627 | 89,64 % | 0,044853 | 90,94 % | 0,040110 | 90,55 % | 7/7 |

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 4,203 GB en 4 bits; el autor indica que está pensado para configuraciones con memoria limitada (por debajo de 4,5 bits por peso). La memoria total necesaria para inferencia debe añadir la caché KV para el contexto elegido, que no se cuantifica en la información disponible.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon con memoria unificada. La model card lista configuraciones de 128 GB, 256 GB y 512 GB de memoria unificada para esta variante con contexto de 32K.
- GPU de consumo: no se documenta compatibilidad con GPUs NVIDIA o AMD en la información disponible; el formato MLX no está pensado para esas plataformas.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Mistral-7B-v0.3-MLX-4bit --prompt "..."`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-MLX-4bit | 7B (base) | 32K | 4,203 GB | Apache-2.0 | MLX (Apple Silicon) |
| Xylolabs/Mistral-7B-v0.3-MLX-8bit | 7B (base) | 32K | 7,701 GB | Apache-2.0 | MLX (Apple Silicon) |
| Xylolabs/Mistral-7B-v0.3-MLX-6bit | 7B (base) | 32K | 6,070 GB | Apache-2.0 | MLX (Apple Silicon) |
| Xylolabs/Mistral-7B-v0.3-MLX-3bit | 7B (base) | 32K | 3,528 GB | Apache-2.0 | MLX (Apple Silicon) |
| mistralai/Mistral-7B-v0.3 (BF16) | 7B | 32K | no disponible | Apache-2.0 | safetensors (referencia) |

La comparativa se limita a la familia del propio autor y al modelo base, ya que no se dispone de datos de otros modelos comparables en la información proporcionada. El compromiso principal es tamaño frente a fidelidad: la variante de 4 bits ocupa un 55 % menos que la de 8 bits y reduce el acuerdo top-1 en WikiText-2 de 98,74 % a 93,20 %.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una degradación medible: divergencia KL de 0,017594 y acuerdo top-1 del 93,20 % en WikiText-2 frente a la referencia BF16. Para tareas sensibles a la precisión puede ser preferible la variante de 6 u 8 bits.
- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación inherente al modelo base Mistral-7B-v0.3; no se aportan evaluaciones específicas de factualidad en la información disponible.
- La lista de idiomas soportados no está disponible en la model card.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` del repositorio, que lista los cambios respecto al modelo base.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a GPUs NVIDIA o AMD sin reconversión.
- El recuento de parámetros del repositorio cuantizado no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El número de descargas (488) y de likes (0) indica una adopción reducida, por lo que la comunidad y el soporte disponibles son limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 8 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-4bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
