# PureTensorAI/Aion-1.0-Instruct-2.3B-NVFP4

## Resumen

Aion-1.0-Instruct-2.3B-NVFP4 es una cuantizacion NVFP4 (4 bits en pesos y activaciones, W4A4) del modelo instructivo microsoft/Aion-1.0-Instruct-2.3B, publicada por PureTensorAI. Se trata de una version experimental, sin afiliacion con Microsoft, generada a partir de los pesos BF16 oficiales mediante GPTQ y empaquetada en el formato compressed-tensors `nvfp4-pack-quantized` (valores E2M1 de 4 bits, una escala FP8 E4M3 por grupo de 16 y una escala FP32 por tensor). El repositorio ocupa 1,88 GB frente a los 4,58 GB del modelo BF16, lo que reduce a menos de la mitad el espacio en disco y la huella de memoria de pesos.

El modelo base tiene 2,3B de parametros y 28 bloques transformer, orientado a generacion de texto conversacional. La relevancia de esta ficha es doble: por un lado, muestra el coste real de cuantizar activaciones a 4 bits en un modelo pequeno; por otro, el autor publica en el mismo repositorio una evaluacion comparativa con cinco variantes NVFP4, lo que permite ver con datos que la version solo-pesos (NVFP4A16) es preferible a la version W4A4 si la calidad importa.

La licencia es MIT, heredada del modelo base, y los pesos se cargan con `transformers` usando codigo remoto (`trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (28 bloques transformer, segun la model card) |
| Parametros totales | 2,3B (modelo base); recuento sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (4 bits en pesos y activaciones), GPTQ con `block_size` 128, `dampening_frac` 0,01, `actorder` static; formato compressed-tensors `nvfp4-pack-quantized` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors); tamano del repo 1,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 2,3B de parametros con 28 bloques. La cuantizacion se aplico a todas las capas `Linear` de esos 28 bloques, cuantizando tanto pesos como activaciones de entrada a 4 bits; se mantuvieron en BF16 los embeddings de tokens, la cabeza de salida (tied) y todas las capas de normalizacion. El metodo de cuantizacion es GPTQ, con 512 muestras de calibracion procedentes de `mlabonne/open-perfectblend` de hasta 2.048 tokens cada una, usando llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

El autor advierte de un sesgo en el conjunto de calibracion: de las 512 muestras, 180 son problemas matematicos (MetaMathQA y Orca-Math, y MetaMathQA se construye a partir de los conjuntos de entrenamiento de GSM8K y MATH) y 75 provienen de UltraChat, la misma familia que el conjunto de evaluacion conversacional. Por tanto, las cifras de GSM8K y de chat pueden favorecer a las variantes GPTQ frente a lo que cabria esperar en datos independientes; las columnas de MMLU y WikiText no tienen relacion con los datos de calibracion. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato instruct (etiquetas de chat gestionadas por la plantilla del modelo base).
- Razonamiento y matematicas basicas: GSM8K con 55,12 de exact match en esta cuantizacion, 61,26 en BF16.
- Conocimiento general: MMLU con 52,74 de accuracy en esta cuantizacion, 54,88 en BF16.
- Carga mediante `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado en GPU de consumo: el checkpoint ocupa 1,88 GB, por lo que cabe en tarjetas con 4-8 GB de VRAM junto con la cache KV; es adecuado para pruebas rapidas de generacion de texto en local antes de pasar a BF16.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye el recetario GPTQ y las metricas de cinco variantes, lo que lo convierte en un caso de estudio reproducible para investigar el impacto de W4A4 frente a W4A16 en modelos de ~2B.
- Generacion de respuestas cortas en asistentes de bajo coste: con 52,74 en MMLU y 55,12 en GSM8K, puede cubrir tareas de resumen y preguntas factuales sencillas donde el ahorro de memoria prime sobre la precision.
- Clasificacion y extraccion de informacion en pipelines por lotes: al reducir el peso a 1,88 GB, permite servir varias instancias en una sola GPU o ejecutar inferencia en CPU con `llama.cpp` (si se convierte el formato) para tareas de baja latencia exigida.
- Investigacion de divergencia numerica: las tablas de KL y de acuerdo token a token (84,7% en WikiText-2, 86,7% en chat) sirven para calibrar umbrales de aceptacion en procesos de cuantizacion.
- Educacion y demostraciones: el modelo es pequeno y de licencia MIT, adecuado para talleres donde se explique el empaquetado NVFP4 de compressed-tensors.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index y en la model card (no verificados):

| Benchmark | BF16 (referencia) | Este checkpoint (NVFP4 W4A4) | Cambio |
|---|---:|---:|---:|
| MMLU, accuracy (14.042 preguntas) | 54,88 | 52,74 | -2,14 |
| GSM8K, exact match (1.319 problemas) | 61,26 | 55,12 | -6,14 |
| WikiText-2, perplexity (131.072 tokens) | 11,39 | 12,28 | +0,89 |

Acuerdo token a token con BF16:

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top-1 |
|---|---:|---:|---:|---:|
| WikiText-2 test | 131.072 | 0,095 | 0,71 | 84,7% |
| Chat (ultrachat_200k, test_sft, 256 conversaciones) | 224.534 | 0,077 | 0,58 | 86,7% |

Comparativa de variantes NVFP4 del mismo autor:

| Variante | Activaciones | MMLU | GSM8K | KL wiki | KL chat |
|---|---|---:|---:|---:|---:|
| BF16 referencia | 16-bit | 54,88 | 61,26 | 0 | 0 |
| GPTQ (este checkpoint) | 4-bit | 52,74 | 55,12 | 0,095 | 0,077 |
| GPTQ solo pesos (NVFP4A16) | 16-bit | 54,60 | 61,33 | 0,039 | 0,022 |
| Round-to-nearest | 4-bit | 50,55 | 45,56 | 0,175 | 0,327 |
| Expanded MSE scales | 4-bit | 50,67 | 47,31 | 0,148 | 0,311 |
| Round-to-nearest solo pesos | 16-bit | 52,65 | 50,34 | 0,098 | 0,281 |
| Expanded MSE scales solo pesos | 16-bit | 52,32 | 53,37 | 0,098 | 0,263 |

Pruebas McNemar pareadas frente a BF16: en MMLU se pierden 1.058 preguntas y se ganan 758 (p = 2e-12); en GSM8K se pierden 166 y se ganan 85 (p = 4e-7). Las diferencias son estadisticamente significativas. La evaluacion se hizo con lm-evaluation-harness 0.4.13, configuraciones por defecto de `mmlu` y `gsm8k`, sin plantilla de chat; GSM8K es la puntuacion flexible-extract.

## Requisitos de hardware

- Peso en disco: 1,88 GB (safetensors comprimido), frente a 4,58 GB del BF16.
- VRAM estimada para inferencia: alrededor de 2-3 GB para pesos en BF16 de computo con pesos NVFP4, mas la cache KV; el modelo base tiene 2,3B de parametros, por lo que cabe en GPU de consumo de 8 GB o incluso 6 GB con secuencias cortas.
- GPU recomendadas: cualquier GPU con soporte de kernels NVFP4 (Blackwell, por ejemplo B200) para aprovechar la aceleracion nativa; en GPU sin soporte NVFP4 el checkpoint se descomprime a BF16 en tiempo de carga, con el coste de memoria del modelo BF16.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090) siempre que el runtime soporte el esquema compressed-tensors NVFP4 o lo descomprima.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; vLLM, TGI, llama.cpp y Ollama no estan confirmados para este formato NVFP4 en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-NVFP4 (W4A4) | 2,3B | no disponible | 52,74 | 55,12 | MIT | Hugging Face |
| Aion-1.0-Instruct-2.3B-NVFP4A16 (W4A16) | 2,3B | no disponible | 54,60 | 61,33 | MIT | Hugging Face |
| Aion-1.0-Instruct-2.3B BF16 | 2,3B | no disponible | 54,88 | 61,26 | MIT | Hugging Face |
| Round-to-nearest NVFP4 (mismo autor) | 2,3B | no disponible | 50,55 | 45,56 | MIT | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible y estadisticamente significativa frente a BF16: -2,14 puntos en MMLU y -6,14 en GSM8K, con pruebas McNemar que descartan que sea ruido.
- La cuantizacion de activaciones a 4 bits es la causa principal de la degradacion; el autor recomienda usar la variante NVFP4A16 (solo pesos) salvo que se necesite explicitamente activaciones de 4 bits.
- Sesgo de calibracion: 180 de las 512 muestras son problemas matematicos y 75 son de UltraChat, por lo que las cifras de GSM8K y chat pueden estar infladas para las variantes GPTQ.
- Es una publicacion de prueba, sin afiliacion ni respaldo de Microsoft; no debe tratarse como una version oficial del modelo base.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual mas alla de MMLU y GSM8K; en un modelo de 2,3B el riesgo es alto en tareas abiertas.
- Idiomas soportados no disponibles; no se garantiza un rendimiento correcto en castellano.
- Longitud de contexto no disponible; no se recomienda asumir ventanas largas sin verificar la configuracion del modelo base.
- Licencia MIT: permite uso comercial con atribucion, pero el modelo base y la cuantizacion no tienen garantia de idoneidad para produccion.
- Rendimiento en hardware sin soporte NVFP4: la descompresion a BF16 elimina la ventaja de memoria y puede anadir latencia de carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PureTensorAI/Aion-1.0-Instruct-2.3B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Variante solo pesos NVFP4A16: https://huggingface.co/PureTensorAI/Aion-1.0-Instruct-2.3B-NVFP4A16
- Licencia del modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B/blob/main/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluacion conversacional: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
