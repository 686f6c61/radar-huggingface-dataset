# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo instruct mistralai/Mistral-7B-Instruct-v0.3, publicada por Xylolabs con el objetivo de reducir el consumo de memoria en equipos con Apple Silicon. El repositorio pesa 3,4 GB y los pesos ocupan 3,390 GB con 3,74 bits por peso (bpw), lo que permite ejecutar un modelo de 7.000 millones de parámetros en Macs con memoria unificada limitada.

La cuantización no es uniforme: las proyecciones `v_proj` de las 32 capas de atención se mantienen en 6 bits, los embeddings y la LM head en 8 bits, los RMSNorms en BF16 y el resto de proyecciones de atención y MLP en 3 bits con OBS/GPTQ y grupo de 64. El modelo hereda del upstream la ventana de contexto de 32.000 tokens, el vocabulario ampliado a 32.768 tokens del tokenizador v3 y el soporte de function calling.

Es relevante porque ofrece una alternativa ejecutable en local para Apple Silicon con un coste de degradación medido y publicado: frente al BF16 original, la KL en WikiText-2 es de 0,102687 y la coincidencia top-1 del 86,45 %, datos que permiten decidir si la pérdida de calidad compensa el ahorro de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base: Mistral-7B-v0.3) |
| Parámetros totales | No disponible de forma verificada (recuento sin verificar; el modelo base de Mistral es de 7B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No indicada en la ficha; el upstream Mistral-7B-Instruct-v0.3 declara 32.000 tokens |
| Tipos de cuantización | 3-bit MLX affine (grupo 64, OBS/GPTQ) con mapa de precisión mixto: 6-bit en `v_proj`, 8-bit en embeddings y LM head, BF16 en RMSNorms |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), archivo `model.safetensors` |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.3, un transformer decoder-only denso de 7B parámetros afinado para instrucciones a partir de Mistral-7B-v0.3. Respecto a la v0.2, el upstream amplía el vocabulario a 32.768 tokens, adopta el tokenizador v3 y añade soporte de function calling. Esta versión de Xylolabs no reentrena el modelo: aplica cuantización post-entrenamiento en el formato affine de MLX con grupo de tamaño 64.

La cuantización es selectiva por grupos de capas. Las proyecciones `v_proj` de las 32 capas se protegen a 6 bits, los embeddings de tokens y la LM head se mantienen a 8 bits, los RMSNorms quedan en BF16 y el resto (proyecciones q/k/o y MLP) se cuantiza a 3 bits con OBS/GPTQ. El resultado son 3,74 bpw y 3,390 GB de pesos. La ficha del autor no detalla los datos de entrenamiento del upstream (número de tokens, composición del dataset ni si hubo RLHF o DPO), por lo que esos datos quedan como no disponibles en esta información.

## Capacidades

- Generación de texto y conversación multi-turno en formato instruct (pipeline `text-generation`).
- Razonamiento y respuesta a instrucciones en inglés, según la ficha del upstream; el multilingüismo no está cuantificado en la información disponible.
- Function calling y tool calling, heredado de Mistral-7B-Instruct-v0.3 (tokenizador v3 con protocolo de herramientas de `mistral-common`).
- Tokenizador v3 con vocabulario de 32.768 tokens.
- Ejecución nativa en Apple Silicon mediante la librería `mlx` y el CLI `mlx_lm.generate`.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente local en un Mac con memoria unificada limitada: el modelo ocupa 3,390 GB en disco y deja margen de memoria para el resto del sistema y para el KV cache, lo que permite ejecutar un instruct de 7B en máquinas que no soportarían la versión BF16 (14 GB) ni la de 8 bits (7,7 GB).
- Prototipado de chatbots con tool calling en desarrollo: el soporte de function calling del upstream permite integrar herramientas en un flujo de chat ejecutado con `mlx_lm.generate` sin depender de servicios en la nube.
- Evaluación comparativa de cuantizaciones: el autor publica KL y coincidencia top-1 frente al BF16, de modo que el equipo puede medir en su propio corpus si la pérdida del 86,45 % de top-1 es aceptable frente al ahorro de memoria respecto a la versión de 4 bits (4,203 GB).
- Generación de texto por lotes en estaciones de trabajo Apple: la cuantización reduce el ancho de banda de memoria necesario por token, lo que resulta útil para tareas de resumen o clasificación offline sobre ficheros locales.
- Entorno educativo y de investigación con restricciones de presupuesto: la licencia Apache 2.0 y el formato MLX permiten experimentar con inferencia cuantizada sin hardware dedicado.
- Pruebas de regresión de calidad en pipelines de ML: sirve como referencia de la degradación introducida por una cuantización de 3 bits antes de decidir su despliegue en producción.

## Benchmarks y rendimiento

Resultados publicados por el autor frente a `mistralai/Mistral-7B-Instruct-v0.3` BF16 (divergencia KL, menor es mejor, y coincidencia top-1; WikiText-2 con 80 fragmentos de 512 tokens y texto held-out con 40 fragmentos de 512):

| Cuantización | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,701 | 0,000540 | 98,60 | 0,000732 | 98,65 | 6/7 |
| Xylolabs MLX 6-bit | 5,957 | 0,001894 | 97,90 | 0,002579 | 97,77 | 6/7 |
| Xylolabs MLX 4-bit | 4,203 | 0,021049 | 93,50 | 0,025143 | 93,57 | 6/7 |
| Xylolabs MLX 3-bit | 3,390 | 0,102687 | 86,45 | 0,133357 | 84,07 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 3,390 GB (3,74 bpw) según el autor; el repositorio ocupa 3,4 GB.
- VRAM/memoria unificada estimada: los pesos exigen al menos esos 3,390 GB más el KV cache y el overhead del runtime; no se ha publicado una cifra oficial de memoria total ni de contexto máximo recomendado. Nota: el recuento de parámetros del repositorio no está verificado, por lo que no debe inferirse el tamaño a partir de él.
- Plataforma objetivo: Apple Silicon (tags `mlx`, `apple-silicon`); la librería MLX no se ejecuta de forma nativa en NVIDIA/ROCm, por lo que no aplican GPUs como A100, H100 o RTX 4090 sin reempaquetar los pesos.
- GPU de consumo: cabe en Macs con memoria unificada de 8 GB o superior, siempre que se reserve espacio para el sistema, el KV cache y el runtime; el autor lo orienta expresamente a configuraciones con memoria limitada.
- Despliegue: `mlx-lm` (`pip install -U mlx-lm` y `mlx_lm.generate`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Disponibilidad / notas |
|---|---|---:|---:|---|---|
| Xylolabs MLX 3-bit (este) | 7B (upstream) | No indicado (32.000 en upstream) | 3,390 GB | Apache 2.0 | HF, formato MLX; top-1 86,45 % |
| Xylolabs MLX 4-bit | 7B (upstream) | No indicado | 4,203 GB | Apache 2.0 | HF, formato MLX; top-1 93,50 % |
| Xylolabs MLX 8-bit | 7B (upstream) | No indicado | 7,701 GB | Apache 2.0 | HF, formato MLX; top-1 98,60 % |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7B | 32.000 | ~14 GB (no indicado en la ficha) | Apache 2.0 | HF, referencia de calidad |

## Limitaciones y advertencias

- La cuantización de 3 bits degrada de forma apreciable la fidelidad respecto al BF16: KL de 0,102687 y top-1 del 86,45 % en WikiText-2, frente a 0,021049 y 93,50 % de la variante de 4 bits. El propio autor la describe como opción "for memory-limited use".
- La KL en texto held-out es peor aún (0,133357) con top-1 del 84,07 %, lo que sugiere que la degradación puede ser mayor fuera de la distribución de WikiText-2.
- El repo presenta un aviso explícito de que el recuento de parámetros no está verificado y de que no debe inferirse el tamaño de pesos ni la VRAM a partir de él; cualquier planificación de memoria debe basarse en datos propios.
- El modelo base está orientado principalmente al inglés; no hay datos publicados de rendimiento en castellano ni de cobertura idiomática.
- Riesgo de alucinación inherente a modelos instruct de 7B, previsiblemente amplificado por la cuantización de 3 bits en tareas de razonamiento o código.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que la calidad en tareas reales no está acreditada.
- Solo hay pesos en formato MLX para Apple Silicon; no hay GGUF ni safetensors estándar en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y los avisos de atribución correspondientes.
- No se declara disponibilidad de contexto completo a 32.000 tokens en la versión cuantizada: el autor no ha publicado la longitud de contexto verificada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-3bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio mistral-inference: https://github.com/mistralai/mistral-inference
