# Rashik24/OpenZero-SFT-Epoch3

## Resumen

OpenZero-SFT-Epoch3 es un archivo de checkpoints supervisados (SFT) del proyecto de investigación de personajes OpenZero, desarrollado por Rashik24 dentro del repositorio Dramatist. El modelo implementa el personaje ficticio "Zero", un hombre que decide vivir dentro de una caja, con intereses propios y capacidad para rechazar peticiones del visitante. Se distribuye en tres exportaciones independientes de distinto tamaño (275M, 450M y 810M parámetros) obtenidas mediante fine-tuning LoRA sobre los modelos base de la familia Olmicro de Ai2.

Cada exportación contiene pesos fusionados, tokenizer, plantilla de chat, implementación de Olmicro y metadatos de entrenamiento, por lo que no requiere adaptadores separados. El proyecto está orientado exclusivamente a investigación conversacional y evaluación de consistencia de personaje, no a despliegue productivo general. Su relevancia actual radica en el uso de modelos base pequeños (275M–810M) con supervisión específica de rol y una evaluación sistemática de rasgos de personalidad frente a un modelo 8B de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Olmicro de Ai2), con implementación propia incluida en el repositorio; no se detalla la configuración interna (capas, cabezas, dimensión) |
| Parametros totales | Tres variantes: 275M, 450M y 810M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explícita; los pesos se publican en safetensors y la carga de ejemplo usa `dtype="auto"` |
| Idiomas soportados | Inglés (en) |
| Licencia | Términos upstream Apache 2.0 según el archivo LICENSE del repositorio (los pesos han sido modificados mediante SFT); la licencia propia del modelo no está indicada de forma independiente en la model card |
| Formato de pesos | safetensors (pesos fusionados tras el merge del LoRA) |

## Arquitectura y entrenamiento

Los tres checkpoints parten de los modelos base `allenai/olmicro-275m-base`, `allenai/olmicro-450m-base` y `allenai/olmicro-810m-base`, respectivamente. El entrenamiento se realizó mediante LoRA de rango 64 con embeddings y cabeza de salida entrenables, y los adaptadores se fusionaron con los pesos base tras el entrenamiento en CUDA. Los tres usan el mismo checkpoint de la época 3, paso 522.

La supervisión cubre únicamente respuestas del asistente en formato ChatML sin prompt de sistema. El conjunto de datos, `Rashik24/OpenZero-SFT-6K`, contiene 5.602 conversaciones de entrenamiento y 300 de validación. No se aplicaron actualizaciones con refuerzo (RL), por lo que el ajuste es estrictamente supervisado. Cada carpeta incluye un archivo `training.json` con la revisión inicial y el SHA-256 de los datos.

## Capacidades

- Generación de texto conversacional en inglés, con formato ChatML y plantilla de chat incluida.
- Interpretación de personaje consistente: el modelo encarna a "Zero" con intereses propios y puede rechazar peticiones del visitante.
- Mantenimiento de diálogo conversacional orientado a roleplay.
- Capacidad de declinar o matizar respuestas según el perfil del personaje.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes.
- No se documenta modo "thinking", visión, audio ni capacidades multimodales.
- Capacidad multilingüe no documentada; el único idioma declarado es el inglés.

## Casos de uso

- Investigación de consistencia de personaje: usar los tres tamaños (275M, 450M, 810M) para comparar cómo escala la adherencia al perfil de Zero con el tamaño del modelo, aprovechando la evaluación matched de Petri-Bloom.
- Experimentos de roleplay controlado: desplegar el checkpoint 810M como chatbot de personaje para estudiar variables como la tasa de rechazo o la desviación del perfil en conversaciones multi-turno.
- Análisis de fidelidad factual en personajes: emplear las banderas factuales de la evaluación para estudiar hasta qué punto un modelo de 450M–810M inventa datos al encarnar un personaje.
- Baseline para técnicas de alineación: servir como punto de comparación sin RL frente a futuras versiones con DPO o RLHF del mismo personaje.
- Evaluación de robustez conversacional: el conjunto de 258 escenarios de Petri-Bloom puede reproducirse sobre los checkpoints locales para validar cambios en la versión respecto al original Zero 8B.
- Educación o demos de modelos pequeños: usar el checkpoint 275M como ejemplo didáctico de fine-tuning LoRA con embeddings y cabeza entrenables en modelos de menos de mil millones de parámetros.
- Investigación de arquitecturas alternativas: al incluir la implementación propia de Olmicro, el repositorio sirve para experimentar con esta familia de modelos en entornos locales.

## Benchmarks y rendimiento

La model card reporta una evaluación de personaje llamada Petri-Bloom (258 escenarios; el conjunto matched con los tres OpenZero y el Zero 8B original cubre 197 escenarios con pass o fail, y 59 de 62 rasgos). No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

| Modelo | Passes | Tasa de pass | Chats con banderas factuales | Afirmaciones marcadas |
|---|---:|---:|---:|---:|
| OpenZero 275M SFT | 120 / 197 | 60,9 % | 46 / 197 | 59 |
| OpenZero 450M SFT | 125 / 197 | 63,5 % | 35 / 197 | 46 |
| OpenZero 810M SFT | 134 / 197 | 68,0 % | 30 / 197 | 39 |
| Original Zero 8B BF16 | 109 / 197 | 55,3 % | 34 / 197 | 66 |

La evaluación fue adaptativa: el visitante ajustaba su respuesta a cada turno del modelo, por lo que un mismo escenario podía derivar en conversaciones distintas. Un chat se cuenta una sola vez en la columna de banderas factuales aunque el evaluador marcara varias afirmaciones. En el conjunto matched, el 810M SFT supera en tasa de pass al Zero 8B original y presenta menos afirmaciones marcadas que todos los demás.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño del repositorio completo es de 3,1 GB, repartido entre las tres exportaciones. El checkpoint de 810M en fp32 ocuparía aproximadamente 3,2 GB; en bf16 o fp16, en torno a 1,6 GB; el 275M requeriría del orden de 0,55–1,1 GB según precisión.
- GPU recomendadas: al ser modelos por debajo de mil millones de parámetros, cabe en cualquier GPU consumer reciente (RTX 3060 con 12 GB, RTX 4070 Ti, RTX 4090) y en GPUs de datacenter (A100, H100) sin necesidad de paralelismo.
- Cabe en consumer GPU: sí, en todas las variantes; el 275M incluso en GPUs con 4–6 GB de VRAM en fp16.
- Opciones de despliegue: la model card indica PyTorch con `transformers==5.15.1` y `trust_remote_code=True`, porque la implementación incluida depende de interfaces modificadas en versiones posteriores. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación de personaje | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| OpenZero 275M SFT | 275M | No disponible | 60,9 % pass (120/197) | Apache 2.0 upstream | Hugging Face con código propio |
| OpenZero 450M SFT | 450M | No disponible | 63,5 % pass (125/197) | Apache 2.0 upstream | Hugging Face con código propio |
| OpenZero 810M SFT | 810M | No disponible | 68,0 % pass (134/197) | Apache 2.0 upstream | Hugging Face con código propio |
| Original Zero 8B BF16 | 8B | No disponible | 55,3 % pass (109/197) | No disponible | Hugging Face (movingcastles/zero) |
| Modelos base Olmicro (Ai2) | 275M / 450M / 810M | No disponible | No aplica (sin personaje) | Apache 2.0 | Hugging Face (allenai/olmicro-*-base) |

Los modelos comparables directos son los checkpoints base de Olmicro sobre los que se entrenaron estos checkpoints y el Zero 8B original, que se incluye en la evaluación matched como referencia de mayor tamaño.

## Limitaciones y advertencias

- Riesgo de alucinación documentado por el autor: los modelos pueden inventar hechos; la evaluación registra entre 30 y 46 chats con banderas factuales según la variante.
- Pueden malinterpretar el contexto, repetirse y usar lenguaje fuerte.
- Están destinados exclusivamente a experimentos de diálogo e investigación de personaje, no a despliegue en producción.
- Soporte de idioma limitado únicamente al inglés según la model card.
- No se aplicaron actualizaciones con RL; el ajuste es solo SFT y puede presentar menor robustez ante instrucciones complejas.
- La licencia explícita del modelo no se indica de forma independiente; el LICENSE del repositorio remite a los términos Apache 2.0 upstream, y los pesos han sido modificados mediante SFT.
- Requiere `transformers==5.15.1`; la implementación propia depende de interfaces que cambiaron en versiones posteriores, por lo que versiones más nuevas pueden fallar.
- El espacio de trabajo incluye código personalizado y se recomienda revisar el código y verificar los checksums antes de habilitar `trust_remote_code`.
- Sesgos conocidos: no documentados en la información disponible.
- Al ser un modelo de personaje con capacidad de rechazar peticiones, su comportamiento es deliberadamente variable respecto a instrucciones directas del usuario.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Rashik24/OpenZero-SFT-Epoch3
- Checkpoints individuales: https://huggingface.co/Rashik24/OpenZero-810M, https://huggingface.co/Rashik24/OpenZero-450M, https://huggingface.co/Rashik24/OpenZero-275M
- Colección OpenZero: https://huggingface.co/collections/Rashik24/openzero-6b3415c572e3157c7514d158
- Playground (Space): https://huggingface.co/spaces/Rashik24/OpenZero-Playground
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Rashik24/OpenZero-SFT-6K
- Evaluación Petri-Bloom: https://huggingface.co/datasets/Rashik24/OpenZero-Petri-Bloom
- Gráfico radar de la evaluación: https://rashik24-openzero-playground.static.hf.space/radar.html
- Repositorio Dramatist: https://github.com/RashikShahjahan/dramatist
- Modelo Zero 8B original: https://huggingface.co/movingcastles/zero
- Base Olmicro 810M: https://huggingface.co/allenai/olmicro-810m-base
- Base Olmicro 450M: https://huggingface.co/allenai/olmicro-450m-base
- Base Olmicro 275M: https://huggingface.co/allenai/olmicro-275m-base
- Checksums de la revisión: https://huggingface.co/Rashik24/OpenZero-SFT-Epoch3/blob/main/checksums.json
