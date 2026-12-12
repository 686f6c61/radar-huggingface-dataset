# PureTensorAI/Jais-3-7B-NVFP4A16

## Resumen

Jais-3-7B-NVFP4A16 es una cuantización NVFP4 del modelo Jais-3-7B, un LLM bilingüe árabe-inglés desarrollado originalmente por Inception42 (Inception AI) y cuantizado por PureTensorAI. El resultado es un checkpoint de 4 bits en pesos con activaciones en 16 bits (W4A16) que reduce el tamaño en disco de 18 GB (BF16) a 8,01 GB, manteniendo una calidad prácticamente idéntica al modelo original en árabe y matemáticas, con una ligera pérdida en inglés.

El modelo base es un transformer decoder-only de aproximadamente 9.000 millones de parámetros (8.999.178.240 según los pesos safetensors), con 36 bloques transformer, orientado a generación de texto conversacional y razonamiento en árabe e inglés. La versión cuantizada emplea el esquema `nvfp4-pack-quantized` de compressed-tensors, con valores de 4 bits E2M1, una escala FP8 E4M3 por grupo de 16 y una escala FP32 por tensor.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización de precisión ultra-baja (FP4) aplicada a un modelo multilingüe de tamaño medio; por otro, ofrece datos medidos de degradación de calidad (divergencia KL, tests pareados de McNemar) y de aceleración en vLLM (hasta 2,08x de throughput), lo que resulta útil para quien evalúe desplegar modelos árabes en hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (36 bloques), `k2_horizon` como arquitectura declarada en los tags |
| Parametros totales | 8.999.178.240 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4A16 (W4A16): pesos 4 bits E2M1, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor; GPTQ con block_size 128, dampening_frac 0.01, actorder static |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de aproximadamente 9B parámetros con 36 bloques transformer. La model card de la cuantización no detalla la composición del dataset de preentrenamiento ni si hubo fases de RLHF o DPO; únicamente se indica que el modelo base es `inception42/Jais-3-7B` en BF16 y que su plantilla de chat requiere un campo de razonamiento (`reasoning_content`) en los turnos del asistente, lo que sugiere soporte de un modo de razonamiento o "thinking".

La cuantización se realizó con GPTQ sobre los pesos de todas las capas `Linear` de los 36 bloques, manteniendo en BF16 los embeddings de tokens, la cabeza de salida, todas las normalizaciones y todas las activaciones. El conjunto de calibración consistió en 2.048 muestras en formato chat de hasta 2.048 tokens: 1.024 pares instrucción-respuesta en árabe (primeras filas de `arbml/CIDAR`) y 1.024 de `mlabonne/open-perfectblend`. Las herramientas empleadas fueron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

La innovación técnica principal es el uso de FP4 (E2M1) con escalas FP8 por grupo de 16 elementos, un esquema nativo de Blackwell que permite kernels de pesos FP4 en motores de serving como vLLM. En Transformers, los pesos se expanden de vuelta a 16 bits al cargar, por lo que ahí el ahorro es solo de disco y descarga; la ganancia de velocidad requiere un motor con kernel FP4 de pesos.

## Capacidades

- Generación de texto conversacional en árabe e inglés, con plantilla de chat que incluye campo de razonamiento (`reasoning_content`).
- Razonamiento y conocimiento general: 72,75 en MMLU y 68,38 en ArabicMMLU según el autor.
- Razonamiento matemático: 84,08 de exact match en GSM8K.
- Soporte de modo de razonamiento o "thinking" mediante el campo `reasoning_content` de la plantilla de chat (etiquetas think).
- Capacidades multilingües limitadas a árabe e inglés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente en árabe: el modelo puede gestionar conversaciones multi-turno en árabe estándar con una calidad casi idéntica al BF16 (68,38 frente a 68,51 en ArabicMMLU), lo que lo hace adecuado para asistentes virtuales en mercados del Golfo y Norte de África.
- Despliegue en hardware Blackwell con vLLM: al usar el kernel `MarlinNvFp4LinearKernel`, ofrece hasta 2,08x de throughput frente a BF16 en stream único y 8 concurrentes, lo que reduce el coste por token en serving de producción.
- Razonamiento matemático asistido: con 84,08 en GSM8K, puede emplearse en herramientas de resolución de problemas aritméticos y explicación paso a paso para usuarios arabófonos.
- Generación de contenido bilingüe árabe-inglés: útil para traducción asistida, redacción de documentación y localización de material técnico entre ambos idiomas.
- Investigación en cuantización FP4: el checkpoint sirve como referencia reproducible para estudiar la degradación de calidad (KL de 0,038 en WikiText-2 y 0,057 en árabe) en modelos multilingües de ~9B.
- Evaluación comparativa de motores de inferencia: permite medir el impacto de kernels FP4 frente a BF16 en vLLM con generaciones greedy de 256 tokens.
- Filtrado y clasificación de texto en árabe: con buen rendimiento en ArabicMMLU, puede usarse para tareas de comprensión y etiquetado en pipelines de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un tercero):

| Benchmark | BF16 (referencia) | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| ArabicMMLU, accuracy (14.455 preguntas) | 68,51 | 68,38 | -0,13 | 565 perdidas, 546 ganadas, p = 0,59 |
| GSM8K, exact match (1.319 problemas) | 85,60 | 84,08 | -1,52 | 70 perdidas, 50 ganadas, p = 0,08 |
| MMLU, accuracy (14.042 preguntas) | 73,54 | 72,75 | -0,79 | 465 perdidas, 353 ganadas, p = 1e-4 |
| WikiText-2 perplexity (131.072 tokens) | 10,13 | 10,42 | +0,29 | No aplica |

Divergencia KL frente a BF16 (teacher-forced, ventanas de 1.024 tokens):

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test (ingles) | 131.072 | 0,038 | 0,33 | 90,4% |
| Chat (`HuggingFaceH4/ultrachat_200k`, test_sft, 256 conversaciones) | 238.748 | 0,076 | 1,11 | 91,3% |
| Arabe (`arbml/CIDAR`, 256 pares desde la fila 9.000) | 64.040 | 0,057 | 0,71 | 90,8% |

Rendimiento en vLLM 0.34.0 sobre una GPU Blackwell (compute capability 12.0), generaciones greedy de 256 tokens:

| Metrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K via completions API (flexible-extract) | 85,44 | 84,23 |
| Throughput, stream unico | 1,00x | 2,08x |
| Throughput, 8 concurrentes | 1,00x | 2,08x |
| Throughput, 32 concurrentes | 1,00x | 1,86x |

## Requisitos de hardware

- VRAM estimada para inferencia: al ser W4A16, los pesos ocupan unos 8 GB en disco; en vLLM con kernel FP4 la VRAM de pesos ronda los 8-9 GB, más overhead de KV cache y activaciones. En Transformers los pesos se expanden a 16 bits al cargar, por lo que la VRAM efectiva se aproxima a la del BF16 (~18 GB).
- GPU recomendadas: GPUs Blackwell (compute capability 12.0) para aprovechar el kernel `MarlinNvFp4LinearKernel` de vLLM; el autor probó en una estación de trabajo Blackwell. En GPUs sin soporte FP4, el modelo puede cargarse pero sin la ganancia de velocidad.
- Cabe en GPU consumer: sí, en el rango de 12-16 GB si el motor soporta FP4; en Transformers requiere aproximadamente 18-20 GB, por lo que cabría en RTX 4090 (24 GB) pero no en GPUs de 16 GB sin cuantización adicional.
- Opciones de despliegue: vLLM 0.34.0 con `--trust-remote-code` (recomendado), Transformers con `compressed-tensors` instalado. No se documenta soporte en llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 2,08x frente a BF16 en stream único y 8 concurrentes, 1,86x en 32 concurrentes, medido en hardware Blackwell con generaciones greedy de 256 tokens. La latencia absoluta no se proporciona.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jais-3-7B-NVFP4A16 (este) | ~9B | No disponible | Apache 2.0 | safetensors NVFP4A16 | Cuantizado FP4, bilingüe ar/en, requiere kernel FP4 para velocidad |
| inception42/Jais-3-7B (base) | ~9B | No disponible | Apache 2.0 | safetensors BF16 | Referencia de calidad; 18 GB en disco |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos en la información proporcionada |

## Limitaciones y advertencias

- En Transformers los pesos se expanden a 16 bits al cargar, por lo que el ahorro es solo de disco y descarga; la ganancia de velocidad requiere un motor con kernel FP4 de pesos como vLLM.
- Una sola tirada de calibración y sin semillas repetidas; no se realizaron evaluaciones de seguridad, dialectos ni contexto largo sobre el modelo cuantizado.
- La pérdida en MMLU (-0,79, p = 1e-4) es real para este fichero, aunque el autor advierte que otra tirada de calibración podría caer a cualquiera de los dos lados.
- El modelo base no está afiliado ni respaldado por PureTensorAI; es una release de prueba.
- Riesgo de alucinación inherente a un LLM de ~9B; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas limitados a árabe e inglés; no se garantiza calidad en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el checkpoint cuantizado.
- Mantener el comportamiento por defecto del tokenizer: todo el texto de calibración y los benchmarks comienzan con el token de inicio de texto que el tokenizer añade por defecto.
- La model card se interrumpe en "The 0.9B", por lo que puede faltar información sobre un modelo menor relacionado.

## Enlaces

- Hugging Face: https://huggingface.co/PureTensorAI/Jais-3-7B-NVFP4A16
- Modelo base: https://huggingface.co/inception42/Jais-3-7B
- Dataset de calibración árabe: https://huggingface.co/datasets/arbml/CIDAR
- Dataset de calibración inglés: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluación de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
- Librería compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Motor de serving vLLM: https://github.com/vllm-project/vllm
