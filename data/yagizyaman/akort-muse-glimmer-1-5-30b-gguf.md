# yagizyaman/Akort-Muse-Glimmer-1.5-30B-GGUF

## Resumen

Akort-Muse-Glimmer-1.5-30B-GGUF es una coleccion de seis archivos GGUF cuantizados de `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario yagizyaman (proyecto Akort) para su uso con llama.cpp. La particularidad de esta cuantizacion es que la matriz de importancia (imatrix) se ha calculado con texto mayoritariamente en turco, y cada archivo se ha comparado frente al original BF16 sobre texto de traduccion ingles-turco, con metricas de divergencia KL, coincidencia de token superior y perplejidad.

El repositorio cubre desde Q8_0 (29,61 GB) hasta Q3_K_M (13,68 GB), con Q4_K_M (16,94 GB) como opcion por defecto. Solo se incluye el modelo de lenguaje: el codificador de vision del original no esta presente, por lo que estos GGUF son estrictamente de texto. El modelo base tiene 27.854.794.240 parametros (unos 27,85 mil millones) y el repo ocupa 118,2 GB en total.

Es relevante ahora porque permite ejecutar un modelo de ~28B en GPU de consumo con cuantizaciones de 4 bits validadas numericamente frente a BF16, y porque ofrece una alternativa medida frente a las cuantizaciones de Meta y de unsloth en el mismo texto de evaluacion, con foco explicito en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-1.5-30B); detalles completos de capas no disponibles |
| Parametros totales | 27.854.794.240 (unos 27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Ventana nativa de 2.048 tokens en 39 de sus 52 capas; longitud maxima total no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (por defecto), IQ4_XS, Q3_K_M |
| Idiomas soportados | Ingles (en) y turco (tr) |
| Licencia | Apache 2.0 (sujeta ademas a la Muse Glimmer 1.5 Usage Policy) |
| Formato de pesos | GGUF (convertido desde safetensors BF16 con llama.cpp b13355) |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, un transformer de aproximadamente 27,85 mil millones de parametros con 52 capas. Un detalle arquitectonico relevante es que mantiene solo dos cabezas key/value por capa y aplica una ventana de 2.048 tokens en 39 de sus 52 capas, lo que reduce mucho la memoria de la cache KV: segun el autor, 8.192 tokens de contexto ocupan unos 0,2 GB con cache F16 por defecto (calculado a partir de la configuracion del modelo, no medido).

Esta publicacion no entrena ni mezcla pesos: convierte el modelo de lenguaje de safetensors BF16 a GGUF y lo cuantiza con llama.cpp b13355 usando una imatrix derivada de texto mayoritariamente turco. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO. El codificador de perception (vision) del original no se incluye en estos archivos.

## Capacidades

- Generacion de texto conversacional en ingles y turco.
- Traduccion ingles-turco, que es precisamente el dominio de evaluacion usado para medir la calidad de cada cuantizacion.
- Razonamiento y generacion de codigo: capacidad esperable del modelo base, aunque no se documentan resultados especificos en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (vision): no disponibles en estos GGUF; el encoder de vision ha sido excluido.
- Capacidades especiales (modo thinking, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Traduccion ingles-turco en produccion: es el escenario para el que se ha calibrado la imatrix y sobre el que se han medido las cuantizaciones; usar Q4_K_M o superior para flujos de traduccion con calidad cercana a BF16 (KLD 0.0118, 95,6 % de coincidencia de token superior).
- Asistente conversacional en turco en local: un modelo de ~28B en Q4_K_M (16,94 GB) cabe en GPUs de consumo de 24 GB y permite conversaciones multi-turno en turco sin depender de API externa.
- Servicio de atencion al cliente bilingue (en/tr): despliegue con llama.cpp o un servidor compatible con endpoints, aprovechando que la cache KV es muy compacta (0,2 GB por cada 8.192 tokens) para mantener contexto en memoria.
- Generacion aumentada por recuperacion (RAG) sobre documentacion en turco: el contexto de 8.192 tokens consume poca VRAM adicional, lo que deja margen para el modelo en tarjetas de 24 GB.
- Evaluacion comparativa de cuantizaciones en investigacion: el repo aporta la imatrix, el fichero `quality.json` y las sumas SHA256, lo que permite reproducir el analisis de KLD frente a BF16 y compararlo con las versiones de Meta y unsloth.
- Despliegue en CPU o entornos sin GPU: con Q3_K_M (13,68 GB) se puede ejecutar en sistemas con 16 GB de RAM, aceptando una perdida de calidad mayor (KLD 0.0441).
- Procesamiento por lotes de texto en turco (clasificacion, resumen, extraccion): la ventana limitada de 2.048 tokens en la mayoria de capas favorece documentos cortos o troceados.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16 sobre texto de traduccion ingles-turco (KLD menor es mejor; coincidencia de token superior mayor es mejor; PPL menor es mejor):

| Archivo | Tamano | KLD medio | Mismo token superior | PPL |
|---|---:|---:|---:|---:|
| Q8_0 | 29,61 GB | 0,0005 | 99,1 % | 6,129 |
| Q6_K | 22,87 GB | 0,0028 | 97,4 % | 6,138 |
| Q5_K_M | 19,81 GB | 0,0047 | 97,1 % | 6,137 |
| Q4_K_M (por defecto) | 16,94 GB | 0,0118 | 95,6 % | 6,159 |
| IQ4_XS | 15,22 GB | 0,0158 | 94,5 % | 6,177 |
| Q3_K_M | 13,68 GB | 0,0441 | 91,0 % | 6,357 |

Comparacion con otras cuantizaciones 4 bits medidas sobre el mismo texto y con los mismos ajustes:

| Archivo | Tamano | KLD medio | Mismo token superior | PPL |
|---|---:|---:|---:|---:|
| Este repo: Q4_K_M | 16,94 GB | 0,0118 | 95,6 % | 6,159 |
| unsloth: UD-Q4_K_XL | 15,69 GB | 0,0379 | 92,9 % | 6,279 |
| Meta: INT4-Q4_K | 15,69 GB | 0,0385 | 92,7 % | 6,282 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que KLD mide la cercania a los pesos BF16, no el rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada: de 13,68 GB (Q3_K_M) a 29,61 GB (Q8_0), mas alrededor de 1 GB de margen para el contexto y los buffers de llama.cpp. Q4_K_M requiere unos 16,94 GB mas margen.
- Cache KV: unos 0,2 GB para 8.192 tokens con cache F16 por defecto (calculado, no medido), gracias a las 2 cabezas KV por capa y la ventana de 2.048 tokens en 39 de las 52 capas.
- GPU recomendadas: A100/H100 para Q8_0 y contextos largos; RTX 4090 o cualquier GPU de 24 GB para Q4_K_M e IQ4_XS; tarjetas de 16 GB para Q3_K_M.
- Cabe en GPU de consumo: si, Q4_K_M e IQ4_XS en GPUs de 24 GB (RTX 3090, RTX 4090); Q3_K_M en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (probado con b13355), Ollama y servidores compatibles con endpoints; vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD frente a BF16 (4 bits) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akort-Muse-Glimmer-1.5-30B-GGUF (Q4_K_M) | 27,85B | 2.048 en 39/52 capas | 0,0118 (16,94 GB) | Apache 2.0 + Usage Policy | Hugging Face (este repo) |
| unsloth Muse-Glimmer-1.5-30B-GGUF (UD-Q4_K_XL) | 27,85B | igual (mismo base) | 0,0379 (15,69 GB) | Apache 2.0 | Hugging Face |
| meta-models Muse-Glimmer-1.5-30B-GGUF (INT4-Q4_K) | 27,85B | igual (mismo base) | 0,0385 (15,69 GB) | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (BF16 original) | 27,85B | igual (mismo base) | referencia | Apache 2.0 + Usage Policy | Hugging Face (incluye vision) |

Las tres alternativas derivan del mismo modelo base; la diferencia esta en el metodo y los datos de cuantizacion (imatrix turca y mayor tamano en el caso de Akort) y en que el original conserva el codificador de vision.

## Limitaciones y advertencias

- Solo texto: el encoder de vision del modelo original no esta incluido, por lo que no hay capacidades multimodales.
- La ventana de 2.048 tokens en 39 de las 52 capas limita el contexto efectivo para tareas que requieran atencion global sobre secuencias largas.
- La imatrix se calculo con texto mayoritariamente turco; el comportamiento de estas cuantizaciones en otros idiomas o dominios no se ha medido.
- KLD mide fidelidad a los pesos BF16, no calidad en tareas; no hay benchmarks de MMLU, HumanEval o similares.
- El modelo base solo declara ingles y turco; el uso en otros idiomas no esta garantizado.
- La licencia Apache 2.0 va acompanada de la Muse Glimmer 1.5 Usage Policy del modelo original, que puede restringir usos concretos; conviene revisarla antes de uso comercial.
- No es una publicacion oficial de Meta: el repositorio no esta respaldado ni soportado por Meta.
- Riesgo de alucinacion y sesgos propios del modelo base: no se documentan evaluaciones especificas en la informacion disponible.
- Los archivos son versiones modificadas de los pesos originales (conversion y cuantizacion), no entrenamiento ni mezcla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yagizyaman/Akort-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion de unsloth (UD-Q4_K_XL): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Cuantizacion de Meta (INT4-Q4_K): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Proyecto Akort: https://github.com/Yaman-yagiz/akort
- Release de llama.cpp utilizado (b13355): https://github.com/ggml-org/llama.cpp/releases/tag/b13355
