# puretensor/Aion-1.0-Instruct-2.3B-NVFP4

## Resumen

Aion-1.0-Instruct-2.3B-NVFP4 es una cuantizacion en NVFP4 (4 bits en pesos y activaciones, W4A4) del modelo instructivo microsoft/Aion-1.0-Instruct-2.3B, publicada por PureTensor a partir de los pesos oficiales en BF16. El checkpoint se distribuye en formato compressed-tensors `nvfp4-pack-quantized`, con valores E2M1 de 4 bits, una escala FP8 E4M3 por grupo de 16 y una escala FP32 por tensor. El repositorio ocupa 1,88 GB frente a los 4,58 GB del BF16 original, lo que reduce a menos de la mitad el espacio en disco y la memoria necesaria para cargar los pesos.

El modelo base tiene 2.300 millones de parametros y 28 bloques transformer; la cuantizacion se aplica a todas las capas `Linear` de esos bloques, mientras que los embeddings de tokens, la cabeza de salida atada y todas las normalizaciones se mantienen en BF16. La cuantizacion se realizo con GPTQ (`block_size` 128, `dampening_frac` 0,01, `actorder` estatico) usando llm-compressor 0.15.0 y 512 muestras de calibracion de `mlabonne/open-perfectblend` con hasta 2.048 tokens cada una.

Su relevancia es doble: por un lado, permite ejecutar un modelo instructivo de 2,3B en hardware con poca VRAM; por otro, el propio autor documenta de forma transparente la perdida de calidad asociada a las activaciones de 4 bits (2,14 puntos en MMLU y 6,14 puntos en GSM8K frente a BF16) y recomienda, salvo necesidad especifica de activaciones de 4 bits, usar el checkpoint hermano con activaciones de 16 bits. Es una publicacion de prueba, sin afiliacion ni respaldo de Microsoft, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 28 bloques (arquitectura del modelo base Aion-1.0-Instruct-2.3B) |
| Parametros totales | 2,3B (2.300 millones, segun el nombre del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4: pesos y activaciones de 4 bits (E2M1), escala FP8 E4M3 por grupo de 16, escala FP32 por tensor; embeddings, cabeza de salida y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato compressed-tensors `nvfp4-pack-quantized` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del transformer denso de 28 bloques microsoft/Aion-1.0-Instruct-2.3B, afinado para instrucciones. La transformacion aplicada es GPTQ sobre todas las capas lineales de los 28 bloques, con cuantizacion de pesos y activaciones a 4 bits en formato NVFP4 y con las capas de embedding, la cabeza de salida atada y las normas preservadas en BF16. El proceso se ejecuto con llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

La calibracion empleo 512 muestras de `mlabonne/open-perfectblend` de hasta 2.048 tokens. El autor advierte de un sesgo en la calibracion: 180 de las 512 muestras son problemas matematicos (MetaMathQA y Orca-Math, con MetaMathQA derivada de los conjuntos de entrenamiento de GSM8K y MATH) y 75 provienen de UltraChat, la misma familia que el conjunto de evaluacion de chat, por lo que las cifras de GSM8K y de chat pueden favorecer a esta variante. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo instructivo, con plantilla de chat propia.
- Razonamiento y matematicas basicas: el modelo base obtiene 55,12 de exact match en GSM8K en esta variante cuantizada.
- Conocimiento general evaluado en MMLU (52,74 de precision en esta variante).
- Capacidad de cuantizacion W4A4 para despliegue con huella de memoria reducida.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional en local para equipos con GPU de gama media: el checkpoint de 1,88 GB permite cargar un modelo instructivo de 2,3B en tarjetas con poca VRAM, manteniendo la plantilla de chat del modelo base.
- Clasificacion y resumen de texto en pipelines internos: con 52,74 de precision en MMLU, es adecuado para tareas de comprension y resumen de documentos cortos donde no se requiere maxima precision.
- Generacion de respuestas en entornos sin conexion: al caber en memoria de GPU consumer, se puede desplegar en estaciones de trabajo o portatiles con GPU para prototipos de asistentes.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye metricas detalladas (KL divergencia, McNemar) frente a BF16 y frente a otras variantes, lo que lo convierte en un caso de estudio util para investigar el impacto de W4A4.
- Prototipado de aplicaciones de razonamiento matematico ligero: con 55,12 en GSM8K, puede usarse en demos de resolucion de problemas aritmeticos de pocos pasos, asumiendo la perdida de 6,14 puntos frente a BF16.
- Servicio de inferencia de bajo coste en produccion: el formato compressed-tensors es compatible con transformers y con el ecosistema de llm-compressor, lo que facilita integrarlo en despliegues existentes.
- Generacion de datos sinteticos a pequena escala: su tamano reducido permite ejecutar varias instancias en paralelo en una sola GPU para tareas de aumento de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en su harness, con el modelo BF16 como referencia:

| Metrica | BF16 | Este checkpoint (NVFP4 W4A4) | Cambio |
|---|---:|---:|---:|
| MMLU, accuracy (14.042 preguntas) | 54,88 | 52,74 | -2,14 |
| GSM8K, exact match (1.319 problemas) | 61,26 | 55,12 | -6,14 |
| WikiText-2 perplexity (131.072 tokens) | 11,39 | 12,28 | +0,89 |

Concordancia con BF16 token a token:

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top |
|---|---:|---:|---:|---:|
| WikiText-2 test | 131.072 | 0,095 | 0,71 | 84,7% |
| Chat (`HuggingFaceH4/ultrachat_200k`, `test_sft`, 256 conversaciones) | 224.534 | 0,077 | 0,58 | 86,7% |

Comparativa de variantes NVFP4 construidas por el autor desde los mismos pesos:

| Variante | Activaciones | MMLU | GSM8K | KL wiki | KL chat |
|---|---|---:|---:|---:|---:|
| BF16 referencia | 16-bit | 54,88 | 61,26 | 0 | 0 |
| GPTQ (este checkpoint) | 4-bit | 52,74 | 55,12 | 0,095 | 0,077 |
| GPTQ, solo pesos (repo hermano) | 16-bit | 54,60 | 61,33 | 0,039 | 0,022 |
| Round-to-nearest | 4-bit | 50,55 | 45,56 | 0,175 | 0,327 |
| Expanded MSE scales | 4-bit | 50,67 | 47,31 | 0,148 | 0,311 |
| Round-to-nearest, solo pesos | 16-bit | 52,65 | 50,34 | 0,098 | 0,281 |
| Expanded MSE scales, solo pesos | 16-bit | 52,32 | 53,37 | 0,098 | 0,263 |

Pruebas McNemar por pregunta frente a BF16: en MMLU se pierden 1.058 preguntas y se ganan 758 (p = 2e-12); en GSM8K se pierden 166 y se ganan 85 (p = 4e-7). MMLU y GSM8K se evaluaron con lm-evaluation-harness 0.4.13 sin plantilla de chat; GSM8K usa la puntuacion flexible-extract.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,88 GB solo para los pesos en NVFP4; con activaciones, cache KV y overhead de transformers, se estima un uso practico en torno a 3-4 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo usa NVFP4, que requiere soporte de dicha precision en la GPU o emulacion en software.
- Cabe en GPU consumer: si, dado el tamano del checkpoint (1,88 GB), aunque la compatibilidad con NVFP4 depende de la generacion de GPU.
- Opciones de despliegue: transformers 5.21.0 con `trust_remote_code=True` y compressed-tensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-NVFP4 (este) | 2,3B | no disponible | 52,74 | 55,12 | MIT | Hugging Face, 175 descargas |
| Aion-1.0-Instruct-2.3B (BF16) | 2,3B | no disponible | 54,88 (harness del autor) / 55,15 (card base) | 61,26 (harness del autor) | MIT | Hugging Face, oficial de Microsoft |
| PureTensorAI/Aion-1.0-Instruct-2.3B-NVFP4A16 (solo pesos) | 2,3B | no disponible | 54,60 | 61,33 | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de 2-3B en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible frente a BF16: -2,14 puntos en MMLU y -6,14 en GSM8K, ambos estadisticamente significativos segun las pruebas McNemar del autor.
- El autor recomienda explicitamente usar el repo hermano NVFP4A16 (solo pesos, activaciones de 16 bits) salvo que se necesiten activaciones de 4 bits.
- Sesgo de calibracion: 180 de las 512 muestras son problemas matematicos y 75 provienen de UltraChat, la misma familia que el conjunto de evaluacion de chat, por lo que GSM8K y chat pueden estar favorecidos.
- Es una publicacion de prueba, no afiliada ni respaldada por Microsoft.
- La cuantizacion NVFP4 (W4A4) puede no estar soportada en todas las GPU; requiere hardware compatible o emulacion.
- No se declaran idiomas soportados, por lo que el comportamiento multilingue es desconocido.
- No hay informacion sobre tool calling, agentes, contexto maximo ni sesgos del modelo base.
- Riesgo de alucinacion: no documentado por el autor; aplican los riesgos habituales de un modelo de 2,3B.
- Licencia MIT: permite uso comercial, pero la licencia enlazada apunta al repositorio de Microsoft del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/puretensor/Aion-1.0-Instruct-2.3B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Licencia del modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B/blob/main/LICENSE
- Repo hermano (solo pesos, activaciones 16-bit): https://huggingface.co/PureTensorAI/Aion-1.0-Instruct-2.3B-NVFP4A16
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluacion de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
