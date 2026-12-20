# PureTensorAI/Qwen3-30B-A3B-Instruct-2507-NVFP4A16

## Resumen

Qwen3-30B-A3B-Instruct-2507-NVFP4A16 es una cuantización de 4 bits del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, publicada por PureTensorAI. Se trata de un modelo de mezcla de expertos (MoE) con 30.000 millones de parámetros totales y 3.000 millones activos por token, originalmente distribuido en BF16. Esta versión reduce el peso en disco de 61,08 GB a 18,09 GB mediante cuantización NVFP4A16 (pesos en 4 bits, activaciones en 16 bits).

El checkpoint está pensado para servir con vLLM, no con Transformers en modo estándar: la model card advierte de que cargarlo de la forma habitual en Transformers produce salidas incorrectas sin lanzar error. Según las mediciones del autor, la pérdida de calidad es pequeña: MMLU baja 0,46 puntos (de 80,12 a 79,66) y GSM8K se mantiene dentro del ruido (89,46 frente a 88,70), con una mejora de rendimiento de 1,42x a 2,27x según concurrencia.

Es relevante porque permite desplegar un MoE de 30B en una sola GPU con mucha menos memoria, manteniendo una calidad muy cercana al modelo original. El autor lo describe explícitamente como una versión de prueba, no afiliada a los autores del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe): 48 bloques, 128 expertos por bloque, 8 activos por token |
| Parametros totales | 30B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4A16 (pesos 4 bits E2M1, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor); GPTQ con block_size 128, dampening_frac 0,01, actorder static |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 bloques y 128 expertos por bloque, de los que se activan 8 por token. La cuantización se aplica a las proyecciones de atención y a las 18.432 capas de expertos; se mantienen en BF16 los routers de expertos, los embeddings de tokens, la cabeza de salida, todas las normalizaciones y todas las activaciones (de ahí la denominación A16).

El método empleado es GPTQ con calibración sobre 512 muestras en formato de chat del dataset `mlabonne/open-perfectblend`, de hasta 2.048 tokens cada una. Una innovación destacable es el esquema de calibración de expertos: cada token de calibración pasa por todos los expertos, y los tokens que el router no envió a un experto cuentan con peso 0,1 en las estadísticas de ese experto. El autor indica que esta variante reduce la divergencia KL respecto a BF16 en un tercio frente al método por defecto de llm-compressor, a cambio de 1,3 GB más de tamaño y entre un 4% y un 11% menos de throughput. Las herramientas usadas fueron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas: el autor reporta 89,46 de exact match en GSM8K.
- Conocimiento general: 79,66 de accuracy en MMLU.
- Soporte de mezcla de expertos con enrutamiento por token (8 de 128 expertos activos).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat en producción con vLLM: el checkpoint está diseñado para servirse con vLLM (kernel `MarlinNvFp4LinearKernel` en GPU Blackwell), con un throughput de 1,42x en un solo stream y hasta 2,27x con 8 peticiones concurrentes frente a BF16, lo que permite atender más usuarios por GPU.
- Despliegue en GPU con memoria limitada: al ocupar 18,09 GB en disco frente a 61,08 GB en BF16, cabe en GPUs de gama alta con menos VRAM, reduciendo el coste de infraestructura para un modelo de 30B.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de divergencia KL (0,028 en WikiText-2, 0,023 en chat) y acuerdo de enrutamiento (95,3% de media), útiles para decidir entre esta versión y la variante ExpertsOnly.
- Razonamiento matemático en producción: con 89,46 de exact match en GSM8K servido por vLLM, es adecuado para tareas de resolución de problemas aritméticos donde se prioriza velocidad sobre la precisión máxima de BF16.
- Generación de texto conversacional multi-turno: el modelo base es instruct y el pipeline es text-generation; aunque no se detalla la longitud de contexto en la información disponible, el formato de chat está soportado por el modelo base.
- Investigación sobre cuantización de MoE: el esquema de calibración de expertos con peso 0,1 para tokens no enrutados y los datos de KL y enrutamiento sirven como referencia reproducible para estudiar el impacto de la cuantización en modelos de mezcla de expertos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados), con BF16 como referencia:

| Benchmark | BF16 | Este checkpoint | Cambio | Prueba pareada |
|---|---:|---:|---:|---|
| MMLU, accuracy (14.042 preguntas) | 80,12 | 79,66 | -0,46 | 263 perdidas, 199 ganadas, p = 0,003 |
| GSM8K vía vLLM completions API (1.319 problemas) | 88,70 | 89,46 | +0,76 | no probada; dentro del ruido |
| WikiText-2 perplexity (130.944 tokens) | 7,67 | 7,81 | +0,14 | |

Divergencia KL respecto a BF16:

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test | 130.944 | 0,028 | 0,29 | 93,1% |
| Chat (ultrachat_200k, test_sft, 256 conversaciones) | 224.043 | 0,023 | 0,28 | 94,6% |

Rendimiento en vLLM 0.34.0 sobre una GPU NVIDIA Blackwell (compute capability 12.0):

| Métrica | BF16 | Este checkpoint |
|---|---:|---:|
| Throughput, un stream | 1,00x | 1,42x |
| Throughput, 8 concurrentes | 1,00x | 2,27x |
| Throughput, 32 concurrentes | 1,00x | 1,86x |

Acuerdo de enrutamiento: de media el 95,3% de los 8 expertos elegidos coinciden con BF16 (99,1% en el primer bloque, 96,1% en el último, mínimo 93,4%). El autor advierte de que las puntuaciones de benchmark pueden variar uno o dos puntos entre calibraciones distintas de la misma receta.

## Requisitos de hardware

- Tamaño del repositorio: 18,1 GB (pesos cuantizados). El tamaño de pesos exacto es 18,09 GB según la model card.
- VRAM estimada para inferencia: no disponible de forma explícita; el peso en disco de 18,09 GB es la referencia mínima, más memoria para KV cache y activaciones.
- GPU recomendadas: el autor midió sobre una GPU NVIDIA Blackwell (compute capability 12.0) con el kernel `MarlinNvFp4LinearKernel` de vLLM. No se especifican otros modelos de GPU.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: vLLM (obligatorio según la model card; cargar en Transformers de forma estándar da salidas incorrectas sin error). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: throughput relativo frente a BF16 de 1,42x (un stream), 2,27x (8 concurrentes) y 1,86x (32 concurrentes), con generaciones greedy fijas de 256 tokens. Latencia absoluta no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (NVFP4A16) | 30B totales / 3B activos | no disponible | 79,66 | 89,46 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (BF16) | 30B totales / 3B activos | no disponible | 80,12 | 88,70 | apache-2.0 | Hugging Face |
| Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly | 30B totales / 3B activos | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

La variante ExpertsOnly mantiene la atención en 16 bits; según el autor, su divergencia KL respecto a BF16 es un tercio menor, ocupa 1,3 GB más y rinde entre un 4% y un 11% menos de throughput. En puntuaciones de benchmark ambas versiones no son distinguibles de forma fiable. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card indica que cargar el checkpoint de forma estándar en Transformers produce salidas incorrectas sin lanzar ningún error; es necesario servir con vLLM.
- El autor lo describe como una versión de prueba y no afiliada a los autores del modelo base.
- En MMLU la pérdida de 0,46 puntos es estadísticamente significativa (p = 0,003), aunque pequeña.
- Las puntuaciones de benchmark pueden variar uno o dos puntos entre calibraciones distintas de la misma receta; los datos publicados corresponden a una sola calibración.
- La fila de KL de chat proviene de la misma familia de datasets que parte de los datos de calibración (filas distintas), por lo que el autor la considera favorecedora.
- El acuerdo de enrutamiento de expertos es del 95,3% de media, con un mínimo del 93,4% en un bloque, lo que implica diferencias de comportamiento respecto a BF16.
- Las mediciones de throughput se hicieron en una GPU Blackwell concreta y con generaciones greedy fijas de 256 tokens; pueden diferir en otro hardware.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Limitaciones de contexto o idioma: no disponible en la información proporcionada.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el checkpoint cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PureTensorAI/Qwen3-30B-A3B-Instruct-2507-NVFP4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Variante ExpertsOnly: https://huggingface.co/PureTensorAI/Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly
- Dataset de calibración: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluación de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Referencias arXiv citadas en los tags: arxiv:2310.16795, arxiv:2505.03804, arxiv:2508.01625, arxiv:2606.05688
