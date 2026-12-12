# PureTensorAI/Jais-3-32B-NVFP4A16

## Resumen

Jais-3-32B-NVFP4A16 es una cuantizacion de 4 bits del modelo Jais-3-32B, desarrollado originalmente por Inception (Inception42) y cuantizado por PureTensorAI. Se trata de un modelo de lenguaje orientado a generacion de texto bilingue arabe-ingles, con especial enfasis en el mundo arabe, construido sobre una arquitectura transformer de 64 bloques. Esta version reduce el peso de los pesos de 69,56 GB (BF16) a 23,25 GB mediante cuantizacion NVFP4A16, manteniendo las activaciones en 16 bits.

El checkpoint emplea el esquema `NVFP4A16` de compressed-tensors: valores de 4 bits en formato E2M1, una escala FP8 E4M3 por cada grupo de 16 y una escala FP32 por tensor. Solo se cuantizan los pesos de las capas `Linear` de los 64 bloques transformer; embeddings, cabeza de salida, normalizaciones y activaciones se mantienen en BF16. El objetivo es servir el modelo con un tercio del espacio y un rendimiento 2,4-2,9 veces superior en vLLM, con una degradacion de calidad muy contenida.

Es relevante ahora porque demuestra que la cuantizacion NVFP4 con GPTQ puede aplicarse a modelos de razonamiento bilingues de gran tamano con perdidas minimas en tareas de matematicas (GSM8K practicamente identico al BF16) y perdidas de medio punto en MMLU y ArabicMMLU. La licencia Apache-2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (64 bloques), decodificador autoregresivo |
| Parametros totales | 20.686.443.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4A16 (4 bits en pesos, 16 bits en activaciones), GPTQ, compressed-tensors |
| Idiomas soportados | Arabe (ar), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 64 bloques con aproximadamente 20,7 mil millones de parametros. La cuantizacion se realizo con GPTQ (`block_size` 128, `dampening_frac` 0.01, `actorder` estatico) sobre los pesos BF16 oficiales de `inception42/Jais-3-32B`, usando llm-compressor 0.15.0 y compressed-tensors 0.20.1. Solo se cuantizaron las capas `Linear` de los 64 bloques; token embeddings, cabeza de salida, todas las normalizaciones y todas las activaciones permanecen en BF16.

El conjunto de calibracion consta de 2.048 muestras en formato chat de hasta 2.048 tokens cada una: 1.024 pares instruccion-respuesta en arabe (primeras filas de `arbml/CIDAR`) y 1.024 de `mlabonne/open-perfectblend`. La plantilla de chat del modelo base exige un campo de razonamiento en los turnos del asistente; para calibracion y evaluacion se paso un `reasoning_content` vacio. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO en su construccion original.

## Capacidades

- Generacion de texto conversacional en arabe e ingles.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU 80,59; ArabicMMLU 76,71).
- Razonamiento matematico y resolucion de problemas verbales (GSM8K 92,95 de exact match).
- Soporte de plantilla de chat con campo de razonamiento (`reasoning_content`), compatible con modo thinking si el modelo base lo expone.
- Capacidad bilingue con calibracion especifica para arabe, lo que preserva el rendimiento en ese idioma.
- Inferencia eficiente en vLLM mediante el kernel weight-only FP4 (`MarlinNvFp4LinearKernel`).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno en arabe con calidad cercana al BF16 (perdida de 0,65 puntos en ArabicMMLU), adecuado para empresas que atienden al mercado arabohablante.
- Generacion de contenido editorial bilingue: redaccion y traduccion de textos entre arabe e ingles con un unico modelo, reduciendo costes de despliegue al ocupar 23,25 GB en lugar de 69,56 GB.
- Tutoria educativa en matematicas: con GSM8K de 92,95, es viable para asistentes que resuelven problemas aritmeticos paso a paso en entornos educativos.
- Servicio de inferencia de alto rendimiento: desplegado en vLLM sobre GPUs Blackwell, ofrece 2,4-2,9 veces mas throughput que BF16, lo que permite atender mas usuarios concurrentes con el mismo hardware.
- Investigacion sobre cuantizacion: sirve como referencia reproducible de la receta NVFP4A16 con GPTQ aplicada a modelos de 32B, con metricas de divergencia KL documentadas.
- Despliegue en entornos con VRAM limitada: al reducir el peso a un tercio, permite ejecutar un modelo de 20,7B parametros en GPUs de gama alta para consumidores con 24-32 GB de VRAM.
- Chatbot de dominio publico en ingles: con MMLU de 80,59, es adecuado para asistentes de conocimiento general en ingles con requisitos moderados de precision.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | BF16 (referencia) | Este checkpoint | Cambio |
|---|---:|---:|---:|
| ArabicMMLU (accuracy, 14.455 preguntas) | 77,36 | 76,71 | -0,65 |
| GSM8K (exact match, 1.319 problemas) | 93,03 | 92,95 | -0,08 |
| MMLU (accuracy, 14.042 preguntas) | 81,08 | 80,59 | -0,49 |
| WikiText-2 perplexity (131.072 tokens) | 7,63 | 7,78 | +0,15 |

Divergencia KL frente a BF16:

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top |
|---|---:|---:|---:|---:|
| WikiText-2 test (ingles) | 131.072 | 0,026 | 0,25 | 92,8% |
| Chat (ultrachat_200k, ingles) | 238.748 | 0,048 | 0,81 | 94,0% |
| Arabe (CIDAR, 256 pares) | 64.040 | 0,037 | 0,55 | 93,4% |
| WikiText-2 sin token de inicio | 130.944 | 0,048 | 0,45 | 90,9% |

Rendimiento en vLLM 0.34.0 sobre GPU Blackwell (compute capability 12.0):

| Metrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K via completions API | 93,10 | 93,18 |
| Throughput, un solo stream | 1,00x | 2,85x |
| Throughput, 8 concurrentes | 1,00x | 2,70x |
| Throughput, 32 concurrentes | 1,00x | 2,40x |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23,25 GB solo para pesos; con overhead de activaciones y cache KV se recomienda 28-32 GB como minimo.
- GPU recomendadas: NVIDIA Blackwell (compute capability 12.0) para aprovechar el kernel `MarlinNvFp4LinearKernel` de vLLM; tambien funciona en GPUs Ampere y Ada con soporte de FP4 emulado o kernels alternativos.
- Cabe en GPU de consumidor de gama alta con 24 GB (RTX 4090) de forma ajustada, y con holgura en 32 GB (RTX 5090 o similar) o en A100 40 GB, H100 y L40S.
- Opciones de despliegue: vLLM 0.34.0 o superior (recomendado, con `--trust-remote-code`); Transformers con `compressed-tensors` instalado. No se documenta soporte de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 2,85x en un solo stream, 2,70x con 8 concurrentes y 2,40x con 32 concurrentes frente a BF16, medido con generaciones greedy de 256 tokens fijos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | ArabicMMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Jais-3-32B-NVFP4A16 (este) | 20,7B | no disponible | 80,59 | 76,71 | 92,95 | Apache-2.0 | Hugging Face |
| Jais-3-32B (BF16) | 20,7B | no disponible | 81,08 | 77,36 | 93,03 | Apache-2.0 | Hugging Face |
| Jais-3-7B-NVFP4A16 | no disponible | no disponible | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Jais-3-3.7B-NVFP4A16 | no disponible | no disponible | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es una version de prueba publicada por un tercero (PureTensorAI) no afiliada ni respaldada por los autores del modelo original.
- Perdida de calidad medible: -0,49 puntos en MMLU y -0,65 en ArabicMMLU, diferencias estadisticamente significativas (p = 2e-3 y p = 1e-4 respectivamente) segun test de McNemar.
- Los resultados de benchmarks proceden de una unica calibracion; el propio autor advierte que las puntuaciones pueden variar uno o dos puntos entre distintas calibraciones de la misma receta.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede incrementarlo ligeramente en dominios no representados en la calibracion.
- Idiomas limitados a arabe e ingles; no se garantiza calidad en otras lenguas.
- Longitud de contexto no documentada en la informacion disponible.
- El kernel de vLLM utilizado (`MarlinNvFp4LinearKernel`) esta optimizado para Blackwell; el rendimiento puede degradarse en otras arquitecturas.
- Requiere `--trust-remote-code` en vLLM y el paquete `compressed-tensors` en Transformers, lo que implica ejecutar codigo personalizado.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `inception42/Jais-3-32B`.

## Enlaces

- Hugging Face: https://huggingface.co/PureTensorAI/Jais-3-32B-NVFP4A16
- Modelo base: https://huggingface.co/inception42/Jais-3-32B
- Version 7B cuantizada: https://huggingface.co/PureTensorAI/Jais-3-7B-NVFP4A16
- Version 3.7B cuantizada: https://huggingface.co/PureTensorAI/Jais-3-3.7B-NVFP4A16
- Dataset de calibracion arabe: https://huggingface.co/datasets/arbml/CIDAR
- Dataset de calibracion ingles: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de chat para KL: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
