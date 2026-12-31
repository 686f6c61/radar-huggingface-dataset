# steampunque/Qwen3.8-27B-MP-GGUF

## Resumen

Qwen3.8-27B-MP-GGUF es una cuantización GGUF de precisión mixta (mixed precision, MP) del modelo Qwen3.8-27B, publicada por el usuario steampunque a partir del modelo base Qwen/Qwen3.8-27B. Se trata de una conversión comunitaria orientada a ejecución local: emplea diferentes niveles de cuantización por capa (cuantizaciones K, mayoritariamente Q4_K) para reducir el peso a unos 16,8 GB manteniendo una perplejidad cercana a la del quant Q4_K_M estándar, pero con un esquema de capas afinado para inferencia rápida en CPU y GPUs de gama media.

El modelo base es un Qwen3.8 de 27,32 mil millones de parámetros de arquitectura densa, con capacidad de visión (incluye capa de proyección multimedia, mmproj) y un bloque MTP (multi-token prediction) incrustado en la capa 64 que puede usarse como draft model para decodificación especulativa. La cuantización está pensada para aproximadamente Q4_K_M de bits por peso, con embeddings en Q4_K y tensor de salida en Q6_K, y optimizada probando greedy decoding sobre un conjunto curado de prompts de razonamiento.

La relevancia práctica está en que permite ejecutar un modelo de ~27B con capacidades de razonamiento, código y visión en configuraciones multi-GPU de consumo (por ejemplo, 2 o 3 RTX 4070 con RPC) a velocidades de generación de 25-61 tokens por segundo según el tamaño del draft, según las mediciones del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con módulos SSM/atención por capa y capa MTP (multi-token prediction) incrustada en capa 64 |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la ficha; en pruebas del autor se cargan contextos de 71k a 200k tokens según KV cache y número de GPUs |
| Tipos de cuantizacion | GGUF K-quants por capa: Q4_K (mayoría), Q5_K (capas 0-1, 59-62), Q6_K (capa 63), embedding Q4_K, output Q6_K; ~Q4_K_M bpw, repo de 34,3 GB |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (+ archivo mmproj para visión) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un modelo denso con capacidad visual y RL, utilizable junto con sus capas de proyección multimedia para procesar entradas de imagen y texto y generar texto. El esquema de cuantización emplea definiciones por capa (layer-types) que asignan distintos niveles Q4_K, Q5_K y Q6_K a cada capa: las primeras capas y las capas finales (0-1, 59-63) reciben cuantizaciones más altas (Q5_K/Q6_K), mientras que la mayoría de capas intermedias usan Q4_K_4444 o variantes Q4_K_5554. El embeddings usa Q4_K y el tensor de salida Q6_K (flag `--output-tensor-type Q6_K --token-embedding-type Q4_K`).

La cuantización se actualizó el 22/08/2026 para fijar un mínimo Q4_K por capa, con el objetivo declarado de reducir pérdida de entropía y mejorar el rendimiento frente a la primera versión Q4_E_H. La model card informa de una perplejidad (PPL) de 7,2 para Q4_K_M y 7,3 para Q4_E_H, ambos con ~16,8e9 parámetros efectivos y la capa MTP (~0,3B). Incluye la capa 64 MTP (nextn); si no se usa MTP, el cargador emite avisos de tensores no utilizados, pero el modelo funciona. En cuanto al entrenamiento del modelo base (tokens, dataset, RLHF/DPO) no se proporcionan datos en la información disponible.

## Capacidades

- Generación de texto y razonamiento: la model card indica que el modelo base es un modelo denso con RL, orientado a tareas de razonamiento; el autor lo evaluó con prompts de razonamiento (goldcoin, humaneval).
- Generación de código: incluido en el conjunto de pruebas del autor (humaneval) y citado como caso de uso de los cuantizados.
- Capacidad multimodal: el modelo base es "vision capable" y el repositorio incluye el archivo mmproj para procesar imágenes junto con texto.
- Decodificación especulativa mediante la capa MTP incrustada: el autor recomienda usarla en lugar de un draft convencional por eficiencia de memoria; la model card reporta precisiones de draft de 0,48 a 0,81 según ND.
- Conversacional: el tag `conversational` está presente en el repo; los benchmarks del autor son de generación de texto.
- Tool calling / function calling: no mencionado en la información disponible.
- Agentes y razonamiento multi-paso: no mencionado explícitamente; el modelo es de razonamiento según la model card.
- Idiomas: no disponibles en la ficha ni en la model card; el autor observa una posible mayor dependencia del inglés por la bajada de PPL frente a las series Qwen 3.5/3.6.

## Casos de uso

- Ejecución local de un modelo de ~27B en GPU de consumo: la cuantización Q4_E_H de ~16,8 GB permite cargar el modelo en configuraciones de 2x RTX 4070 con RPC, con 25 tokens/s sin MTP y hasta 61 tokens/s con decodificación especulativa, adecuado para asistentes personales sin API externa.
- Razonamiento y análisis en local: con prompts de razonamiento tipo "goldcoin" la cuantización se comporta de forma determinista con greedy sampling y sin bucles infinitos según el autor; útil para resolución de problemas con privacidad de datos.
- Generación y revisión de código en el editor: el repo incluye pruebas sobre humaneval y soporta MTP con ~61 tokens/s en 2x 4070, lo que lo hace viable como autocompletado y explicación de código en local.
- Análisis de documentos técnicos con contexto largo: el autor mide contextos de 71k a 200k tokens según el KV cache y número de GPUs; permite ingestión de manuales, código o expedientes extensos en una sola pasada.
- Procesamiento de imágenes con texto (visión): el modelo base admite entradas multimodales mediante mmproj; aplicaciones de descripción de capturas, extracción de texto o clasificación visual en local.
- Servidores de inferencia autoalojados: el repo está marcado como `endpoints_compatible` y en GGUF, por lo que puede servirse con motores compatibles (por ejemplo llama.cpp/LM Studio) para múltiples usuarios internos con límite de contexto configurable.
- Decodificación especulativa con MTP: el autor documenta cómo usar la capa MTP como draft (ND=1 a 4) mejorando de 25 a 47-61 tokens/s, reduciendo latencia en aplicaciones interactivas.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, GSM8K, HumanEval numéricos), pero sí datos de perplejidad y de throughput del propio autor:

| Cuantización | Tamano efectivo | PPL | Comentario |
|---|---|---|---|
| Q4_K_M | 16,8e9 | 7,2 | Q4_K_M con embedding y output por defecto + capa MTP (~0,3B) |
| Q4_E_H | 16,8e9 | 7,3 | Híbrido con embedding Q4_K y output Q6_K + capa MTP (~0,3B) |

Rendimiento medido en 2x RTX 4070 (1 RPC), sin mmproj:

| Q | QKV | NKV | ND | Precision draft | gen tps | pp tps | Prueba |
|---|---|---|---|---|---|---|---|
| Q4_E_H | F16 | 92k+ | 0 | - | 25 | 650 | goldcoin |
| Q4_E_H | F16 | 71k+ | 1 | 0,81 | 38 | - | goldcoin |
| Q4_E_H | F16 | - | 2 | 0,75 | 47 | - | goldcoin |
| Q4_E_H | F16 | - | 3 | 0,52 | 47 | - | goldcoin |
| Q4_E_H | F16 | - | 4 | 0,48 | 47 | - | goldcoin |
| Q4_E_H | F16 | - | 4 | 0,72 | 61 | - | humaneval |
| Q4_E_H | Q8_0 | 150k+ | 0 | - | 25 | - | goldcoin |
| Q4_E_H | Q8_0 | 101k | 2 | - | 49 | - | goldcoin |

Rendimiento medido en 3x RTX 4070 (2 RPC), sin mmproj:

| Q | QKV | NKV | ND | Precision draft | gen tps | pp tps | Prueba |
|---|---|---|---|---|---|---|---|
| Q4_E_H | F16 | 200k+ | 0 | - | 24 | 500 | goldcoin |
| Q4_E_H | F16 | - | 1 | - | 36 | - | goldcoin |
| Q4_E_H | F16 | - | 2 | 0,75 | 44 | - | goldcoin |
| Q4_E_H | F16 | - | 0 | - | 24 | - | humaneval |
| Q4_E_H | F16 | - | 1 | - | 38 | - | humaneval |
| Q4_E_H | F16 | - | 2 | - | 46 | - | humaneval |
| Q4_E_H | F16 | 190k+ | 3 | - | 50 | - | rollback objetivo ND=4 máx. |
| Q4_E_H | F16 | - | 4 | - | 56 | - | - |

El autor declara que la cuantización obtuvo un 100 % en su conjunto curado de prompts de razonamiento con greedy sampling. No hay resultados de benchmarks comparativos con otros modelos publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 34,3 GB (incluye archivos heredados); el cuantizado Q4_E_H ocupa ~16,8 GB en pesos, a los que se suma la KV cache. Con KV cache en F16 se han cargado contextos de 71k-92k en 2 GPUs y 190k-200k en 3 GPUs; con KV cache Q8_0 se han cargado 101k-150k en 2 GPUs. El autor advierte de que la capacidad de rollback necesaria para la decodificación especulativa aumenta la VRAM.
- GPU recomendadas: el autor probó con RTX 4070 (2 y 3 unidades con RPC); para contextos largos y mayor throughput serían necesarias GPUs con más memoria (por ejemplo A100/H100) aunque no hay medidas publicadas en la información disponible.
- GPU de consumo: sí cabe en 2x RTX 4070 (~24 GB combinados) a 71k-92k de contexto; con una sola RTX 4090 de 24 GB el modelo de 16,8 GB más KV cache deja margen limitado para contextos medios, aunque no hay datos publicados.
- Despliegue: formato GGUF compatible con llama.cpp y derivados (LM Studio, Ollama no verificado), uso multi-nodo/multi-GPU mediante RPC. El autor no recomienda draft convencional sino la capa MTP incrustada. El repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput: 25 tokens/s de generación sin MTP, 38-61 tokens/s con MTP (ND=1 a 4); prefill de 500-650 tokens/s en 2x/3x 4070; ver tablas de benchmarks.

## Comparativa con modelos similares

No hay postpublicación de benchmarks frente a otros modelos en la información disponible; la única comparativa interna es con el quant Q4_K_M del mismo modelo base:

| Modelo | Parametros | Contexto | PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MP-GGUF (Q4_E_H) | ~27,3B | probado hasta 200k+ | 7,3 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B Q4_K_M (GGUF estándar) | ~27,3B | no disponible | 7,2 | Apache 2.0 (del base) | Hugging Face |
| Alternativas (Qwen3.5/3.6 27B) | no disponible | no disponible | el autor señala PPL significativamente mayor | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos, toxicidad ni alucinación del modelo base; se debe asumir el comportamiento de un LLM denso de 27B sin garantías.
- Idiomas no declarados; el autor sugiere que el modelo base podría estar entrenado con más peso del inglés, lo que puede penalizar el rendimiento en castellano.
- El repo incluye la capa MTP (capa 64) que provoca avisos de tensores no usados si no se utiliza; no es un error de carga.
- La decodificación especulativa eficiente requiere contexto con capacidad de rollback, lo que incrementa el consumo de VRAM; sin MTP el throughput baja a ~24-25 tokens/s.
- Las mediciones de rendimiento son del autor con 2x o 3x RTX 4070 por RPC y para un conjunto privado de prompts (goldcoin, humaneval); no son comparables directamente con benchmarks públicos estandarizados.
- El repo ocupa 34,3 GB frente a los ~16,8 GB del cuantizado, por artefactos adicionales; hay que seleccionar el archivo GGUF concreto para el despliegue.
- Licencia Apache 2.0 declarada en el repo cuantizado y en el modelo base; verificar términos de Qwen para el modelo base antes de uso comercial en producción.
- El autor no recomienda draft convencional por ineficiencia de memoria y posibles desajustes de vocabulario; la compatibilidad del MTP depende del motor de inferencia.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/steampunque/Qwen3.8-27B-MP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Prompt de prueba goldcoin: https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
- Prompt de prueba humaneval: https://huggingface.co/datasets/steampunque/benchlm/blob/main/humaneval.txt
