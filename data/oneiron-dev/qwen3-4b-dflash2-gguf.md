# oneiron-dev/Qwen3-4B-DFlash2-GGUF

## Resumen

Qwen3-4B-DFlash2-GGUF es una conversión a formato GGUF del modelo borrador (draft model) AQ-MedAI/Qwen3-4B-DFlash2, publicada por oneiron-dev. No es un modelo de chat autónomo, sino un componente de decodificación especulativa diseñado para acelerar la inferencia de Qwen/Qwen3-4B en llama.cpp: se carga junto al modelo objetivo y propone bloques de tokens en paralelo que el modelo grande verifica en una sola pasada. El paquete incluye dos cuantizaciones, Q4_K_M y Q8_0, con 632.360.192 parámetros totales según los pesos de safetensors del modelo base.

La relevancia del release es práctica: los borradores GGUF públicos para Qwen3-4B eran hasta ahora checkpoints de DFlash v1, y este aporta DFlash2 con block_size=9, lo que eleva la longitud de aceptación media y el throughput en cargas de un solo usuario. Según las mediciones del autor en una RTX 4090 con llama.cpp upstream, la variante Q4_K_M alcanza 323,14 tok/s frente a los 205,37 tok/s del modelo objetivo sin borrador (1,574x), con un pico de 4062 MiB de VRAM.

El modelo está pensado para inferencia local en una única GPU de 8 GB a 24 GB de VRAM, en escenarios de programación, matemáticas, razonamiento y chat de un solo usuario. La licencia es Apache 2.0 y el idioma declarado es inglés. Requiere llama.cpp b12377 o superior para disponer del tipo de especulación draft-dflash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención completa, configurado como modelo borrador de decodificación especulativa (DFlash2, block_size=9) |
| Parametros totales | 632.360.192 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible como valor propio; en las pruebas se usó -c 4096 y el KV del borrador crece con la longitud del prompt |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |
| Modelo base | Qwen/Qwen3-4B (objetivo) y AQ-MedAI/Qwen3-4B-DFlash2 (borrador, relación quantized) |
| Tamaño de bloque de borrador | 9 |
| Tamaño de los ficheros | Q4_K_M: 376.295.616 bytes; Q8_0: 678.215.872 bytes |
| Tamaño del repo | 1,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 632 millones de parámetros que actúa como borrador especulativo sobre Qwen3-4B. Su función es generar ráfagas de tokens candidatos en paralelo (block drafting) que el modelo objetivo verifica en una única pasada; el autor reporta cero divergencias con margen de logit superior a 0,50 en las 80 peticiones del conjunto de evaluación. Comparte embeddings y lm_head con el modelo objetivo, lo que explica que su huella en disco y en VRAM sea reducida en relación con un modelo independiente de su tamaño.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. El modelo base AQ-MedAI/Qwen3-4B-DFlash2 se distribuye bajo Apache 2.0 y esta conversión solo aplica cuantización GGUF, verificación y medición sobre él. La innovación técnica destacable es el uso de block_size=9 combinado con el tipo de especulación draft-dflash2 de llama.cpp, que permite verificación multi-fila sin parches ni cambios en el cliente.

## Capacidades

- Aceleración de decodificación especulativa de Qwen3-4B en llama.cpp: propone bloques de tokens que el modelo objetivo valida en una sola pasada.
- Generación de texto auxiliar orientada a cargas de programación, matemáticas, razonamiento, extracción, STEM, escritura, roleplay y humanidades, según las categorías medidas por el autor.
- Integración directa con llama-server mediante los parámetros -md y --spec-type draft-dflash2, sin modificar el código del cliente.
- Soporte de muestreo no greedy añadiendo --spec-draft-sampling probabilistic.
- No es un modelo de chat autónomo: no se le debe consultar de forma directa como modelo objetivo.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento propios; esas capacidades residen en el modelo objetivo Qwen3-4B.
- Capacidad multilingüe limitada al inglés declarado; el comportamiento en otros idiomas no está documentado.

## Casos de uso

- Asistente de código local en estación de trabajo: cargando Qwen3-4B-Q4_K_M como objetivo y este borrador Q4_K_M con -md, la generación de código en un solo usuario sube a 1,592x frente a la decodificación plana según la categoría coding del benchmark, lo que reduce la latencia percibida en autocompletado y refactorización.
- Resolución de problemas matemáticos interactiva: la categoría math es la que más se beneficia (2,028x, longitud de aceptación 5,53), por lo que es adecuada para tutores o cuadernos de cálculo que necesitan respuestas token a token con baja latencia.
- Extracción de datos estructurados: con 1,994x en la categoría extraction y aceptación de 4,72, encaja en pipelines que convierten documentos en JSON o tablas sobre una única GPU.
- Chat y razonamiento de un solo usuario en GPU de consumo: el pico de 4062 MiB con objetivo Q4_K_M, borrador ganador y KV cache q8_0 a -c 4096 permite desplegarlo en tarjetas de 8 GB o más.
- Servicio local de baja concurrencia para prototipos: con -np 1 y --spec-draft-n-max 8 se obtiene el máximo rendimiento; para dos a cuatro slots el autor recomienda -kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como brazo DFlash2 frente a ngram-mod y DFlash v1 en experimentos reproducibles con llama.cpp upstream.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede incorporarse a productos comerciales sin obligaciones de copyleft, siempre que se respete la licencia del modelo objetivo.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 4090 con llama.cpp upstream, ejecución NE-079-qwen3-4b-mtbench80-v3 sobre question.jsonl (80 prompts no vistos, 8 categorías equilibradas, decodificación greedy, un solo usuario, -c 4096, KV cache q8_0). Los brazos se ejecutaron en orden A/B/B/A equilibrado por categoría; la dispersión entre las dos ejecuciones planas en frío fue del 1,75%.

| Brazo | tok/s ponderados | vs plano (IC bootstrap) | vs ngram-mod | vs DFlash v1 | Longitud de aceptación | Divergencias con margen amplio |
|---|---:|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones en frío) | 205,37 | referencia | — | — | — | — |
| ngram-mod | 205,08 | 0,999x | referencia | — | — | — |
| Anbeeld DFlash v1 | 244,03 | 1,188x | — | referencia | 2,58 | — |
| AQ-MedAI DFlash2 Q4_K_M | 323,14 | 1,574x [1,491; 1,664] | 1,576x | 1,324x | 3,67 | 0 |
| AQ-MedAI DFlash2 Q8_0 | 299,16 | 1,457x [1,347; 1,575] | 1,459x | 1,226x | 3,77 | 0 |

Desglose por categoría para DFlash2 Q4_K_M (diez prompts por categoría):

| Categoría | vs plano | Longitud de aceptación |
|---|---:|---:|
| coding | 1,592x | 3,84 |
| extraction | 1,994x | 4,72 |
| humanities | 1,281x | 2,94 |
| math | 2,028x | 5,53 |
| reasoning | 1,596x | 3,75 |
| roleplay | 1,386x | 3,06 |
| stem | 1,534x | 3,41 |
| writing | 1,478x | 3,35 |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un borrador y no de un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM estimada: 4062 MiB de pico con objetivo Qwen3-4B-Q4_K_M, borrador ganador y KV cache q8_0 a -c 4096, medido en RTX 4090.
- GPU recomendadas: RTX 4090 para las cifras publicadas; el autor indica que el objetivo es inferencia en una sola GPU de 8 GB a 24 GB de VRAM, por lo que cabría en RTX 3060/4060 de 8 GB, RTX 4070/4080, A100 y H100.
- Cabe en GPU de consumo: sí, siempre que el modelo objetivo Qwen3-4B en Q4_K_M quepa junto al borrador; el borrador añade aproximadamente 376 MB (Q4_K_M) o 678 MB (Q8_0) en disco.
- Opciones de despliegue: llama.cpp b12377 o superior, en concreto llama-server con -md, --spec-type draft-dflash2, --spec-draft-n-max 8 y, opcionalmente, --spec-draft-sampling probabilistic para muestreo no greedy. No se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: 323,14 tok/s con Q4_K_M y 299,16 tok/s con Q8_0 en RTX 4090, frente a 205,37 tok/s sin borrador.
- Para dos a cuatro slots concurrentes, el autor recomienda -kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4; con batching intenso, la decodificación plana por lotes es más rápida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Throughput en RTX 4090 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| oneiron-dev/Qwen3-4B-DFlash2-GGUF (Q4_K_M) | 632.360.192 | no disponible (pruebas a 4096) | 323,14 tok/s (1,574x) | apache-2.0 | GGUF en Hugging Face |
| Anbeeld/Qwen3-4B-DFlash-b16-GGUF (DFlash v1, Q4_K_M) | no disponible | no disponible | 244,03 tok/s (1,188x) | no disponible | GGUF en Hugging Face |
| ngram-mod (borrador n-grama de llama.cpp) | no aplica | no aplica | 205,08 tok/s (0,999x) | no aplica | integrado en llama.cpp |
| Qwen3-4B sin borrador (objetivo plano) | no disponible | no disponible | 205,37 tok/s (referencia) | apache-2.0 | safetensors y GGUF |

## Limitaciones y advertencias

- Prompts largos: el KV de atención completa del borrador crece con la longitud del prompt y la aceptación cae en entradas largas; el autor recomienda desactivar -md en prompts de varios miles de tokens cuando se usan borradores de atención completa.
- Alta concurrencia: con batching intenso, la decodificación plana por lotes es más rápida; para dos a cuatro slots hay que ajustar -kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4.
- Empates cercanos en modo greedy: la verificación multi-fila puede alterar argmax casi empatados en matmuls cuantizados; en la ejecución publicada, todas las divergencias se comprobaron secuencialmente contra el objetivo plano con 0 divergencias por encima de 0,50 de margen de logit, pero el riesgo persiste en otros conjuntos.
- No es un modelo de chat: consultarlo directamente no produce respuestas de calidad; su utilidad depende de un modelo objetivo Qwen3-4B compatible.
- Idiomas: solo declara inglés; el comportamiento en castellano u otros idiomas no está documentado.
- Sesgos y alucinación: no hay información publicada sobre sesgos del borrador; al heredar embeddings y lm_head del objetivo, podría trasladar sesgos de Qwen3-4B, pero no se han medido.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo objetivo Qwen3-4B tiene su propia licencia que debe verificarse por separado.
- Requiere llama.cpp b12377 o superior; versiones anteriores no disponen de --spec-type draft-dflash2.
- Los datos de sesiones de investigación de agentes detrás del release se ofrecen bajo licencia comercial aparte (contacto: contact@oneiron.dev), lo que no afecta a los pesos pero sí a material adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-4B-DFlash2-GGUF
- Modelo base del borrador: https://huggingface.co/AQ-MedAI/Qwen3-4B-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-4B
- GGUF del objetivo: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Borrador DFlash v1 comparado: https://huggingface.co/Anbeeld/Qwen3-4B-DFlash-b16-GGUF
- Sitio del autor: https://oneiron.dev
- Contacto del autor: contact@oneiron.dev
