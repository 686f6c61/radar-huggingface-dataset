# PureTensorAI/Aion-1.0-Instruct-2.3B-NVFP4A16

## Resumen

Aion-1.0-Instruct-2.3B-NVFP4A16 es una version cuantizada a 4 bits del modelo instructivo microsoft/Aion-1.0-Instruct-2.3B, publicada por PureTensorAI. Se trata de un checkpoint de solo pesos (W4A16): los pesos de las capas `Linear` de los 28 bloques del transformer se almacenan en NVFP4 (valores E2M1 de 4 bits con una escala FP8 E4M3 por grupo de 16 y una escala FP32 por tensor), mientras que las activaciones, las embeddings, la cabeza de salida y las normalizaciones permanecen en BF16. El resultado ocupa 1,88 GB frente a los 4,58 GB del modelo en BF16.

El modelo base es un transformer de 2,3B de parametros orientado a generacion de texto conversacional. La relevancia de esta version radica en que, segun las mediciones del autor, la cuantizacion apenas degrada la calidad: MMLU pasa de 54,88 a 54,60 y GSM8K de 61,26 a 61,33, diferencias no significativas en un test de McNemar emparejado, con una coincidencia del 90,3 % en el siguiente token respecto al BF16 en WikiText-2. Es una release de prueba, sin afiliacion ni respaldo de Microsoft, distribuida bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (28 bloques), segun la model card; detalles internos no disponibles |
| Parametros totales | 2,3B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4A16 (W4A16): pesos 4 bits E2M1, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor; GPTQ con `block_size` 128, `dampening_frac` 0.01, `actorder` static |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, formato compressed-tensors `nvfp4-pack-quantized`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 28 bloques con 2,3B de parametros y embeddings atados a la cabeza de salida. La cuantizacion se aplico con llm-compressor 0.15.0 y compressed-tensors 0.20.1 (transformers 5.21.0, torch 2.14.1) sobre los pesos BF16 oficiales de Microsoft, con sha256 `6c779881...6984e`. Se cuantizaron exclusivamente los pesos de las capas `Linear` de los 28 bloques; quedaron en BF16 las embeddings, la cabeza de salida, las normalizaciones y todas las activaciones. La calibracion uso 512 muestras de `mlabonne/open-perfectblend` de hasta 2.048 tokens cada una.

Un hallazgo tecnico destacable del informe del autor es que GPTQ aporta mucho mas que la busqueda de escalas: dos variantes de solo pesos con round-to-nearest y con escalas MSE expandidas pierden entre 2 y 11 puntos en MMLU y GSM8K frente a GPTQ. Ademas, a este tamano de modelo, cuantizar activaciones a 4 bits degrada mas que cuantizar pesos: la variante W4A4 completa baja a 52,74 en MMLU y 55,12 en GSM8K. Existe una advertencia de calibracion: 180 de las 512 muestras son problemas matematicos (MetaMathQA y Orca-Math) y 75 provienen de UltraChat, por lo que las cifras de GSM8K y chat podrian favorecer al modelo cuantizado.

## Capacidades

- Generacion de texto conversacional en formato instruct (pipeline `text-generation`).
- Razonamiento y matematicas basicas: GSM8K con 61,33 de exact match.
- Conocimiento general: MMLU con 54,6 de accuracy.
- Soporte de plantilla de chat (el autor la usa en la evaluacion de conversaciones de UltraChat).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Asistente conversacional ligero en produccion: con 2,3B de parametros y 1,88 GB de pesos, el modelo puede servir respuestas de chat en CPU o GPU de gama media, y su coincidencia del 92,8 % en el siguiente token con BF16 en conversaciones indica que la cuantizacion no altera el comportamiento conversacional.
- Despliegue en dispositivos con VRAM limitada: al ocupar menos de 2 GB en disco, cabe en GPUs consumer de 4-8 GB junto con el contexto, lo que permite ejecutar un modelo instructivo en portatiles o estaciones de trabajo modestas.
- Evaluacion de pipelines de cuantizacion: el repositorio documenta el recipe completo de llm-compressor y comparativas entre variantes W4A16, W4A8 y W4A4, por lo que sirve como referencia reproducible para equipos que cuantizan modelos propios.
- Clasificacion y extraccion de texto estructurado: tareas de generacion corta y determinista donde la ligera divergencia respecto a BF16 (KL media de 0,022 en chat) es aceptable.
- Prototipado rapido de aplicaciones de IA: la licencia MIT y el formato transformers estandar facilitan integrar el modelo en demos y pruebas de concepto sin coste de licencia.
- Razonamiento aritmetico de un solo paso: con 61,33 en GSM8K, es adecuado para resolver problemas de palabras sencillos en entornos educativos o de automatizacion de calculos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) y mediciones comparativas del propio autor frente al BF16 de referencia:

| Benchmark | BF16 | Este checkpoint | Cambio | Test emparejado |
|---|---:|---:|---:|---|
| MMLU, accuracy (14.042 preguntas) | 54,88 | 54,60 | -0,28 | 541 perdidas, 502 ganadas, p = 0,24 |
| GSM8K, exact match (1.319 problemas) | 61,26 | 61,33 | +0,07 | 91 perdidas, 92 ganadas, p = 1,0 |
| WikiText-2, perplejidad (131.072 tokens) | 11,39 | 11,73 | +0,34 | - |

Acuerdo con BF16 token a token:

| Texto | Tokens | KL media | Percentil 99 KL | Mismo top token |
|---|---:|---:|---:|---:|
| WikiText-2 test | 131.072 | 0,039 | 0,31 | 90,3 % |
| Chat (ultrachat_200k, test_sft, 256 conversaciones) | 224.534 | 0,022 | 0,16 | 92,8 % |

Comparativa entre variantes 4-bit construidas por el mismo autor:

| Variante | Activaciones 4 bits | MMLU | GSM8K | KL wiki | KL chat |
|---|---|---:|---:|---:|---:|
| BF16 referencia | ninguna | 54,88 | 61,26 | 0 | 0 |
| GPTQ solo pesos (este checkpoint) | ninguna | 54,60 | 61,33 | 0,039 | 0,022 |
| GPTQ mixto | q_proj, k_proj | 54,31 | 60,65 | 0,045 | 0,027 |
| GPTQ mixto | q_proj, k_proj, o_proj | 54,37 | 59,29 | 0,055 | 0,034 |
| GPTQ mixto | q_proj, k_proj, o_proj, down_proj | 54,02 | 57,62 | 0,064 | 0,042 |
| GPTQ W4A4 (repo hermano NVFP4) | todas las capas | 52,74 | 55,12 | 0,095 | 0,077 |
| Round-to-nearest solo pesos | ninguna | 52,65 | 50,34 | 0,098 | 0,281 |
| Escalas MSE expandidas solo pesos | ninguna | 52,32 | 53,37 | 0,098 | 0,263 |

Nota: los resultados se midieron con lm-evaluation-harness 0.4.13 sin plantilla de chat y no deben compararse con los de la model card del modelo base, cuyo setup de GSM8K difiere.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB para pesos mas overhead de activaciones y KV cache; el repositorio ocupa 1,9 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; las NVFP4 requieren soporte de hardware Blackwell (B100/B200/RTX 50) para aceleracion nativa, aunque el formato compressed-tensors puede ejecutarse con kernels de dequantizacion en GPUs anteriores.
- Cabe en GPU consumer: si, en tarjetas de 4-8 GB (RTX 3050, RTX 4060, RTX 4070, etc.).
- Opciones de despliegue: transformers con `trust_remote_code=True`; vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-NVFP4A16 (este) | 2,3B | no disponible | 54,60 | 61,33 | MIT | Hugging Face |
| Aion-1.0-Instruct-2.3B-NVFP4 (W4A4) | 2,3B | no disponible | 52,74 | 55,12 | MIT | Hugging Face |
| microsoft/Aion-1.0-Instruct-2.3B (BF16) | 2,3B | no disponible | 54,88 | 61,26 | MIT | Hugging Face |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Release de prueba: el autor indica explicitamente que es un test release y que no esta afiliado ni respaldado por Microsoft.
- Alucinacion: al ser un modelo de 2,3B, la fiabilidad factica es limitada; MMLU de 54,6 indica conocimiento general moderado.
- Divergencia respecto a BF16: aunque las metricas agregadas son indistinguibles, el modelo elige un token distinto al BF16 en aproximadamente el 10 % de los casos, por lo que las salidas no son identicas.
- Calibracion sesgada: 180 de 512 muestras de calibracion son problemas matematicos y 75 provienen de UltraChat, por lo que las cifras de GSM8K y chat podrian estar favorecidas.
- Idiomas y contexto: no se especifican los idiomas soportados ni la longitud de contexto; no asumir cobertura multilingue.
- Requiere `trust_remote_code=True` y la libreria compressed-tensors para cargar los pesos; el soporte en motores de inferencia alternativos no esta confirmado.
- Licencia MIT: permite uso comercial, pero el aviso de no afiliacion con Microsoft debe respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/PureTensorAI/Aion-1.0-Instruct-2.3B-NVFP4A16
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Variante W4A4 (repo hermano): https://huggingface.co/PureTensorAI/Aion-1.0-Instruct-2.3B-NVFP4
- Licencia del modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B/blob/main/LICENSE
