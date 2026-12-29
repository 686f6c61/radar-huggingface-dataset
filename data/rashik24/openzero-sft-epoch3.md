# Rashik24/OpenZero-SFT-Epoch3

## Resumen

OpenZero-SFT-Epoch3 es un archivo de checkpoints de ajuste supervisado (SFT) del proyecto de investigación de personajes OpenZero, desarrollado por Rashik24 dentro del marco Dramatist. El modelo encarna a Zero, un personaje ficticio conversacional, y se distribuye en tres exportaciones independientes de distintos tamaños (275M, 450M y 810M de parámetros) obtenidas mediante fine-tuning LoRA de rango 64 sobre las bases Olmicro de Ai2 (allenai/olmicro-275m-base, 450m-base y 810m-base), con embeddings y cabeza de salida entrenables, fusionadas tras el entrenamiento en CUDA.

El modelo resuelve un problema de investigación concreto: estudiar el comportamiento de personajes conversacionales con identidad propia, capaces de mostrar intereses, hablar de forma directa y declinar peticiones del usuario. Es relevante ahora porque los checkpoints son pequeños (hasta 810M de parámetros, repo de 3,1 GB) y por tanto desplegables en hardware modesto, y porque el autor publica junto al modelo el dataset de entrenamiento (5.602 conversaciones de entrenamiento y 300 de validación) y una evaluación de desarrollo con transcripciones y notas (Petri-Bloom).

Se trata de checkpoints supervisados de época 3 (paso 522), sin actualizaciones de RL, pensados para experimentos de diálogo y no para producción general. La longitud de contexto, los tipos de cuantización y la licencia explícita de los pesos no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Olmicro de Ai2); implementación incluida en el repo |
| Parametros totales | Tres exportaciones: 275M, 450M y 810M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible para los pesos; el código de Transformers incluido conserva los términos Apache 2.0 de Ai2 (ver LICENSE) |
| Formato de pesos | Safetensors (pesos fusionados, tokenizer, chat template y código Olmicro por carpeta) |

## Arquitectura y entrenamiento

Los tres checkpoints parten de las bases Olmicro de Ai2 (275m-base, 450m-base y 810m-base) y se ajustan mediante LoRA de rango 64 con embeddings y cabeza de salida entrenables, fusionando después los adaptadores en los pesos. El entrenamiento se realizó en CUDA durante 3 épocas hasta el paso 522 sobre el dataset Rashik24/OpenZero-SFT-6K (5.602 conversaciones de entrenamiento y 300 de validación), con supervisión únicamente sobre las respuestas del asistente en formato ChatML y sin system prompt.

No se aplicaron actualizaciones de RL (ni RLHF ni DPO). Cada carpeta incluye los pesos fusionados, el tokenizer, la plantilla de chat, la implementación de Olmicro y metadatos de entrenamiento (training.json con la revisión de partida y el SHA-256 de los datos), además de un fichero checksums.json en la raíz. El código incluido depende de interfaces de Transformers 5.15.1 y requiere trust_remote_code.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo de personaje.
- Interpretación de personaje con identidad propia: intereses definidos, habla directa y posibilidad de rechazar peticiones del usuario.
- Soporte de conversaciones multi-turno mediante plantilla de chat ChatML.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio ni tool calling.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Capacidad multilingüe limitada al inglés según el campo language de la model card.
- Fine-tuning supervisado sin RL: el comportamiento sigue la distribución de las 5.602 conversaciones de entrenamiento.

## Casos de uso

- Investigación de personajes conversacionales: el modelo sirve para estudiar cómo un LM pequeño mantiene una identidad coherente y cómo gestiona rechazos; el dataset y la evaluación Petri-Bloom permiten reproducir y comparar experimentos.
- Evaluación académica de SFT y LoRA: al publicar revisiones de partida, SHA-256 de datos y metadatos de entrenamiento, permite reproducir el pipeline de ajuste de las bases Olmicro.
- Prototipado de agentes de rol en local: con 275M-810M de parámetros se puede ejecutar en una sola GPU de consumo para iterar sobre plantillas de chat y guiones de personaje.
- Generación de diálogos sintéticos para ampliar datasets: el modelo puede producir turnos de personaje en inglés que luego se filtran y etiquetan para nuevos conjuntos de SFT.
- Demos interactivas ligeras: la existencia de un Space (OpenZero-Playground) indica un caso de uso de demostración pública de conversación con un personaje fijo.
- Estudio de alucinación y repetición en modelos pequeños: el autor advierte explícitamente de invención de hechos, malentendidos de contexto y repetición, lo que lo hace útil como caso de análisis de fallos en diálogo.
- Comparación con el Zero original de Moving Castles: la evaluación Petri-Bloom incluye un gráfico radar comparando estos checkpoints con el Zero original, útil para estudios comparativos de comportamiento de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la evaluación de desarrollo Petri-Bloom (transcripciones, notas y gráfico radar frente al Zero original), pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por tamaño (275M, 450M y 810M de parámetros en safetensors) el checkpoint de 810M es el más exigente de los tres.
- GPU recomendadas: no disponible; el autor solo indica que el entrenamiento se realizó en CUDA.
- Compatibilidad con GPU de consumo: no confirmada en la información; los tamaños de 275M-810M son compatibles en principio con GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: Transformers (se indica transformers==5.15.1) con trust_remote_code; el repo está marcado como endpoints_compatible. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenZero-SFT-Epoch3 | 275M / 450M / 810M | No disponible | Sin benchmarks públicos; evaluación Petri-Bloom cualitativa | No disponible (código upstream Apache 2.0) | Hugging Face, repo de 3,1 GB |
| OpenZero-275M / 450M / 810M (checkpoints independientes del autor) | 275M / 450M / 810M | No disponible | No disponible | No disponible | Hugging Face |
| allenai/olmicro-275m-base / 450m-base / 810m-base | 275M / 450M / 810M | No disponible | No disponible | Apache 2.0 (según la model card) | Hugging Face |
| movingcastles/zero (Zero original) | No disponible | No disponible | Comparado cualitativamente en Petri-Bloom | No disponible | Hugging Face |

## Limitaciones y advertencias

- El autor advierte de que los modelos pueden inventar hechos, malinterpretar el contexto, repetirse y usar lenguaje fuerte.
- Son checkpoints de investigación de personaje, pensados para experimentos de diálogo, no para uso en producción.
- Solo inglés; no hay soporte multilingüe documentado.
- La licencia de los pesos no está disponible; solo se referencia la licencia Apache 2.0 del código upstream de Ai2. Antes de un uso comercial habría que verificar los términos aplicables.
- Requiere trust_remote_code y una versión concreta de Transformers (5.15.1); el código incluido depende de interfaces que cambiaron en versiones posteriores.
- El autor recomienda revisar el código del modelo y verificar checksums.json antes de habilitar código personalizado.
- Sin actualizaciones de RL: el comportamiento está limitado a la supervisión de las 5.602 conversaciones de entrenamiento.
- Repo con 0 descargas y 0 likes en el momento de la consulta; ecosistema de evaluación reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rashik24/OpenZero-SFT-Epoch3
- Playground: https://huggingface.co/spaces/Rashik24/OpenZero-Playground
- Colección OpenZero: https://huggingface.co/collections/Rashik24/openzero-6b3415c572e3157c7514d158
- Dataset de entrenamiento: https://huggingface.co/datasets/Rashik24/OpenZero-SFT-6K
- Evaluación de desarrollo Petri-Bloom: https://huggingface.co/datasets/Rashik24/OpenZero-Petri-Bloom
- Checkpoint 810M: https://huggingface.co/Rashik24/OpenZero-810M
- Checkpoint 450M: https://huggingface.co/Rashik24/OpenZero-450M
- Checkpoint 275M: https://huggingface.co/Rashik24/OpenZero-275M
- Zero original (Moving Castles): https://huggingface.co/movingcastles/zero
- Base 275M: https://huggingface.co/allenai/olmicro-275m-base
- Base 450M: https://huggingface.co/allenai/olmicro-450m-base
- Base 810M: https://huggingface.co/allenai/olmicro-810m-base
- Repositorio Dramatist: https://github.com/RashikShahjahan/dramatist
- Checksums: https://huggingface.co/Rashik24/OpenZero-SFT-Epoch3/blob/main/checksums.json
- Carpeta 275M: https://huggingface.co/Rashik24/OpenZero-SFT-Epoch3/tree/main/275m
- Carpeta 450M: https://huggingface.co/Rashik24/OpenZero-SFT-Epoch3/tree/main/450m
- Carpeta 810M: https://huggingface.co/Rashik24/OpenZero-SFT-Epoch3/tree/main/810m
