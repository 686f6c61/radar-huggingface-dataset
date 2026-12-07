# puretensor/MiniCPM5-2B-NVFP4A16

## Resumen

MiniCPM5-2B-NVFP4A16 es una versión cuantizada del modelo openbmb/MiniCPM5-2B, publicada por PureTensor. Se trata de un checkpoint de prueba que aplica cuantización NVFP4 (4 bits en pesos) manteniendo las activaciones en 16 bits, es decir, un esquema W4A16. El resultado es un archivo de 2,18 GB frente a los 5,03 GB del modelo BF16 original, lo que reduce aproximadamente el 57 % del peso en disco y memoria.

El modelo base MiniCPM5-2B es un transformer de 2.516.756.480 parámetros (unos 2,5 mil millones) con licencia Apache 2.0, orientado a generación de texto conversacional. Esta versión cuantizada emplea GPTQ con `block_size` 128, `dampening_frac` 0.01 y `actorder` estático, calibrado sobre las primeras 512 muestras de `mlabonne/open-perfectblend` con hasta 2.048 tokens por muestra. Se distribuye en formato compressed-tensors y es compatible con vLLM y transformers.

La relevancia de esta ficha es doble: por un lado, demuestra el estado actual de las técnicas de cuantización de 4 bits sobre GPUs Blackwell (compute capability 12.0), y por otro, documenta con transparencia el coste en calidad que implica ese ahorro de memoria. El propio autor reporta una pérdida de 2,69 puntos en MMLU y 4,02 puntos en GSM8K respecto a BF16, a cambio de un incremento de throughput de entre 1,28x y 1,53x según concurrencia. No es un checkpoint para producción crítica, sino una referencia útil para evaluar el compromiso calidad/memoria/velocidad en hardware FP4 nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LLaMA, `llama` en transformers); 42 bloques transformer |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la calibracion uso ventanas de 2.048 tokens) |
| Tipos de cuantizacion | NVFP4A16: pesos 4 bits E2M1, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor; activaciones 16 bits; GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de tipo LLaMA, con 42 bloques transformer y 2,5 mil millones de parámetros. Sobre el modelo base no se dispone en esta información de detalles sobre el dataset de preentrenamiento original, número de tokens, ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card de openbmb/MiniCPM5-2B, que no se ha proporcionado. Lo que sí está documentado es el proceso de cuantización.

La cuantización se realizó con GPTQ sobre las capas `Linear` de los 42 bloques, manteniendo en BF16 las embeddings de tokens, la cabeza de salida, todas las normas y todas las activaciones. La calibración usó 512 muestras de `mlabonne/open-perfectblend` (hasta 2.048 tokens cada una), con `block_size` 128, `dampening_frac` 0.01 y `actorder` estático. Las herramientas empleadas fueron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1. Una innovación destacable es el uso del esquema NVFP4 de NVIDIA, que combina valores de 4 bits E2M1 con escalas FP8 E4M3 por grupo de 16 elementos y una escala FP32 por tensor, lo que permite que vLLM ejecute un kernel weight-only FP4 (`MarlinNvFp4LinearKernel`) en GPUs Blackwell.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU).
- Razonamiento matemático de tipo word problem (evaluado en GSM8K con exact match).
- Generación de código: no hay una evaluación específica en la información disponible, pero el modelo base es un LLM de propósito general; el soporte no está confirmado por benchmarks.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas soportados no se detallan).
- Sin modo thinking explícito documentado, sin visión ni audio: la información disponible no menciona capacidades multimodales.

## Casos de uso

- Despliegue de bajo coste en GPUs Blackwell con FP4 nativo: el checkpoint está pensado para servirse con vLLM 0.34.0 o superior sobre GPUs con compute capability 12.0, donde el kernel `MarlinNvFp4LinearKernel` aprovecha la cuantización weight-only y ofrece hasta 1,53x de throughput con 8 peticiones concurrentes frente a BF16.
- Prototipado y experimentación con cuantización NVFP4: sirve como referencia reproducible para equipos que quieran evaluar el compromiso calidad/memoria antes de cuantizar sus propios modelos, con métricas de KL y McNemar ya publicadas.
- Asistentes conversacionales de ámbito acotado: con 2,5 B de parámetros y un archivo de 2,18 GB, cabe en una sola GPU consumer con suficiente VRAM y puede gestionar diálogos multi-turno mediante la plantilla de chat, siempre que la precisión en MMLU (54,60) sea aceptable para el dominio.
- Generación de resúmenes y respuestas cortas: el modelo es adecuado para tareas de generación de hasta 128-256 tokens (el ejemplo de la model card usa `max_new_tokens=128`), como resúmenes de documentos breves o respuestas de FAQ.
- Evaluación comparativa de builds cuantizados: dado que el autor publica tablas con GPTQ, AWQ y variantes de 4 bits en activaciones, este checkpoint es útil como baseline en estudios internos de cuantización sobre el mismo harness.
- Investigación sobre robustez matemática tras cuantización: al documentarse la caída de GSM8K (72,48 a 68,46) y la divergencia KL por token, el modelo permite estudiar cómo afecta NVFP4 a tareas de razonamiento aritmético en modelos pequeños.
- Pruebas de integración con transformers y compressed-tensors: el checkpoint se carga con `AutoModelForCausalLM` en BF16 y requiere `pip install compressed-tensors`, por lo que es útil para validar pipelines de inferencia en entornos sin vLLM.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos en un único harness con el modelo BF16 como referencia.

| Metrica | BF16 | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| MMLU, accuracy (14.042 preguntas) | 57,29 | 54,60 | -2,69 | 1.176 perdidas, 799 ganadas, p = 2e-17 |
| GSM8K, exact match (1.319 problemas) | 72,48 | 68,46 | -4,02 | 130 perdidas, 77 ganadas, p = 3e-4 |
| WikiText-2 perplexity (131.072 tokens) | 15,64 | 16,27 | +0,63 | |

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test | 131.072 | 0,064 | 0,52 | 87,5 % |
| Chat (`HuggingFaceH4/ultrachat_200k`, `test_sft`, 256 conversaciones) | 224.534 | 0,068 | 0,97 | 90,2 % |

Rendimiento en vLLM 0.34.0 sobre una GPU Blackwell (compute capability 12.0):

| Metrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K via completions API (flexible-extract) | 72,10 | 68,23 |
| Throughput, un stream | 1,00x | 1,40x |
| Throughput, 8 concurrentes | 1,00x | 1,53x |
| Throughput, 32 concurrentes | 1,00x | 1,28x |

Comparativa con otros builds de 4 bits del mismo modelo, medida por el autor en el mismo harness:

| Build | Activaciones | MMLU | GSM8K | KL wiki | KL chat |
|---|---|---:|---:|---:|---:|
| BF16 referencia | 16 bits | 57,29 | 72,48 | 0 | 0 |
| Este checkpoint (GPTQ, dampening 0,01) | 16 bits | 54,60 | 68,46 | 0,064 | 0,068 |
| GPTQ público, dampening 0,1 | 16 bits | 55,92 | 62,93 | 0,069 | 0,099 |
| AWQ público con escalas buscadas | 16 bits | 50,45 | 61,71 | 0,103 | 0,149 |
| GPTQ propio con activaciones 4 bits (no publicado) | 4 bits | 49,88 | 59,59 | 0,167 | 0,205 |
| AWQ público con activaciones 4 bits | 4 bits | 47,14 | 52,92 | 0,208 | 0,286 |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 2,18 GB en disco; en memoria, con pesos NVFP4 y activaciones BF16, se estima un consumo de entre 3 y 4 GB para contexto corto (sin contar caché KV), aunque la cifra exacta no está publicada.
- GPU recomendadas: NVIDIA Blackwell (compute capability 12.0) para aprovechar el kernel `MarlinNvFp4LinearKernel` de vLLM; el autor usó una workstation Blackwell. En GPUs anteriores el soporte NVFP4 puede no estar disponible o degradar el rendimiento.
- Cabe en GPU consumer: sí, con 2,18 GB de pesos y activaciones BF16, es viable en GPUs con 8 GB o más de VRAM, siempre que el runtime soporte el esquema compressed-tensors NVFP4.
- Opciones de despliegue: vLLM (`vllm serve`) es la vía recomendada por el autor; transformers con `compressed-tensors` instalado (`AutoModelForCausalLM` en `dtype=torch.bfloat16`) como alternativa. No se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 1,40x con un stream, 1,53x con 8 concurrentes y 1,28x con 32 concurrentes frente a BF16, con generaciones fijas de 256 tokens en modo greedy. El autor advierte que las cifras variarán en otro hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-2B-NVFP4A16 (este) | 2,5 B | no disponible | 54,60 | 68,46 | Apache 2.0 | Hugging Face (puretensor) |
| MiniCPM5-2B BF16 (base) | 2,5 B | no disponible | 57,29 | 72,48 | Apache 2.0 | Hugging Face (openbmb) |
| GPTQ público de MiniCPM5-2B, dampening 0,1 | 2,5 B | no disponible | 55,92 | 62,93 | Apache 2.0 (presumible) | Hugging Face |
| AWQ público de MiniCPM5-2B, activaciones 16 bits | 2,5 B | no disponible | 50,45 | 61,71 | Apache 2.0 (presumible) | Hugging Face |

No se dispone de datos de benchmarks de modelos de otros autores (por ejemplo, alternativas de 2-3 B de otras familias) en la información proporcionada, por lo que la comparativa se limita a builds del mismo modelo base.

## Limitaciones y advertencias

- Pérdida de calidad documentada: -2,69 puntos en MMLU y -4,02 en GSM8K respecto a BF16, ambos estadísticamente significativos (p = 2e-17 y p = 3e-4). No es un checkpoint equivalente al original.
- Sesgo de calibración: 180 de las 512 muestras de calibración son problemas matemáticos (MetaMathQA y Orca-Math) y 75 provienen de UltraChat; MetaMathQA se construye a partir de los conjuntos de entrenamiento de GSM8K y MATH. Las filas de GSM8K y chat pueden favorecer artificialmente a este checkpoint.
- Riesgo de alucinación: no se documenta una evaluación específica de factualidad ni de tasas de alucinación; al ser un modelo de 2,5 B, la fiabilidad en conocimiento factual es limitada.
- Idiomas: no se detallan los idiomas soportados, por lo que no hay garantía de calidad fuera del inglés.
- Contexto: la longitud de contexto del modelo base no se indica en la información disponible; la calibración usó ventanas de 2.048 tokens, lo que no garantiza buen comportamiento más allá de esa longitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara que es una "test release" no afiliada ni respaldada por OpenBMB; conviene verificar la licencia del modelo base.
- Compatibilidad de runtime: requiere compressed-tensors y, para máximo rendimiento, vLLM con soporte NVFP4 sobre Blackwell. En hardware sin FP4 nativo el rendimiento puede degradarse o no funcionar.
- Diferencias entre builds: el propio autor advierte que las diferencias de 1-2 puntos en MMLU entre builds entran dentro del ruido (variación de 51,9 a 56,2 sobre ocho builds propios), por lo que no deben interpretarse como mejoras reales.
- Estado del checkpoint: 66 descargas y 0 likes en el momento de la consulta; es un artefacto de prueba, no un modelo con soporte de la comunidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/puretensor/MiniCPM5-2B-NVFP4A16
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset de calibración: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluación de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
