# paulccg/Qwen4-35B-A3B-Engram-GGUF

## Resumen
Qwen4-35B-A3B-Engram-GGUF es una cuantizacion GGUF para llama.cpp del modelo Qwen4-35B-A3B, un modelo de lenguaje de arquitectura MoE (mixture of experts) con aproximadamente 56.376 millones de parametros totales segun los metadatos del Hub. El autor, paulccg, parte de las cuantizaciones UD de Unsloth y sustituye la tabla de busqueda ("Engram", un mecanismo de ngramas que actua como memoria de consulta) por variantes mas pequenas: IQ2_XXS con tabla PTQ1_0 o Q3_K_XL con tabla Q2_0 o PTQ1_0. El objetivo es reducir el peso en disco y el uso de RAM en CPU: el par mas pequeno ocupa 15.23 GiB frente a los 21.79 GiB del par original de Unsloth.

La relevancia practica es la inversion de contexto: el autor afirma que una conversacion corta alcanzo un pico de 11.45 GiB de RAM en una CPU Linux, ejecutando llama.cpp con `-ngl 0` (sin GPU). El coste medido es una subida de perplejidad del 2.31 % (IQ2) y del 2.17 % (Q3) sobre una muestra de 16 pasajes de WikiText-2.

El repositorio tiene 826 descargas y 0 likes, con licencia Apache 2.0. El modelo base Qwen4-35B-A3B, su autor Qwen, y sus especificaciones de arquitectura, contexto o entrenamiento no estan documentados en la informacion disponible. Este paquete debe considerarse una reempaquetado de cuantizacion experimental, no una release oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun los tags `qwen4_moe`; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (56,38 B, metadatos del Hub) |
| Parametros activos | 3 B (segun la denominacion "A3B" del modelo base; no confirmado en la model card) |
| Longitud de contexto | No disponible (los ejemplos de ejecucion usan `-c 2048`) |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS y UD-Q3_K_XL; tablas Engram PTQ1_0, Q2_0 e IQ4_NL; tag `ternary` |
| Idiomas soportados | No disponibles (las pruebas del autor son solo en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), pares de dos ficheros numerados |

## Arquitectura y entrenamiento
El modelo base es un MoE de Qwen con 56,38 B de parametros totales (segun los metadatos del Hub) y prefijo "A3B", que convencionalmente indica unos 3 B de parametros activos por token. Los tags del repo confirman `qwen4`, `qwen4_moe` y `engram`. No hay informacion disponible sobre el numero de capas, dimensiones, estrategia de atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO o un modo de razonamiento.

El termino "Engram" en el nombre se refiere a un componente de busqueda en forma de tabla de ngramas que acompana al transformador, almacenado como segundo fichero GGUF. En las cuantizaciones de Unsloth esa tabla pesa 10.73 GiB (IQ4_NL); paulccg la sustituye por tablas ternarias o Q2_0 de 4.17 GiB o 5.36 GiB. Ambas se cargan juntas en llama.cpp stock: abriendo el primer fichero numerado, o pasando `--ple` cuando la tabla va en un fichero aparte. El paquete usa `imatrix` para cuantizar y soporta `--lazy-mode auto` y `--fit off` en llama.cpp b13638. La cuantizacion se evalua midiendo perplejidad y primeras elecciones correctas sobre WikiText-2, no sobre chat ni codigo.

## Capacidades
- Generacion de texto conversacional (tag `conversational`) y completacion de texto.
- Razonamiento, codigo, matematicas y capacidades multilingues: no verificadas ni documentadas en la model card, solo inferidas de la familia Qwen4.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible.
- Modo thinking con etiquetas think: no disponible.
- Componente Engram de recuperacion de ngramas mediante tabla de busqueda externa; el autor reporta un WinoGrande de 910 con PTQ1_0 y UD-IQ2_XXS, pero el texto de la model card esta truncado y no se detalla la metrica completa.
- Ejecucion en CPU sin GPU (uso previsto segun las pruebas del autor).

## Casos de uso
- Inferencia local en CPU sin GPU: el par UD-IQ2_XXS + PTQ1_0 ocupa 15.23 GiB en disco y el autor reporta 11.45 GiB de RAM en una conversacion corta con llama.cpp, lo que permite ejecutar un MoE de 56 B en equipos con 16-24 GiB de RAM.
- Prototipado de cuantizaciones y tablas Engram: el repositorio publica CSV de predicciones, sumarios JSON, checksums SHA-256 y comandos de reevaluacion, utiles para investigar el efecto de tablas ternarias frente a IQ4_NL.
- Sustitucion incremental sobre el par de Unsloth: si ya se dispone del primer shard UD-IQ2_XXS o UD-Q3_K_XL de Unsloth, se puede descargar solo la tabla PTQ1_0 (4.17 GiB) y ahorrar entre 4 y 6 GiB sin cambiar el resto del peso.
- Despliegue en entornos con almacenamiento restringido: la combinacion Q3_K_XL + PTQ1_0 reduce el paquete de 28.76 GiB a 22.20 GiB manteniendo el shard de mayor precision.
- Servicios de texto de bajo coste en CPU con llama.cpp y modo offline (`--offline`), usando las opciones `-fa on -b 512 -ub 128` documentadas por el autor.
- Auditoria de calidad de cuantizaciones en CI: los scripts del repositorio `which-gguf` permiten automatizar comparaciones de perplejidad y KL medio sobre un subconjunto fijo de WikiText-2.

## Benchmarks y rendimiento
El autor no publica benchmarks tipo MMLU, HumanEval o GSM8K; solo mediciones de perplejidad y precision de siguiente token sobre 16 pasajes de WikiText-2 raw (512 tokens por pasaje, 256 puntuados, 4.096 predicciones).

| Primer fichero | Tabla | Perplejidad | Primeras correctas | Cambios vs original | KL medio (nats) |
|---|---:|---:|---:|---:|---:|
| IQ2 | IQ4_NL | 7.037 | 2.320 / 4.096 | 0 | 0 |
| IQ2 | PTQ1_0 | 7.200 | 2.293 / 4.096 | 378 | 0.0594 |
| Q3 | IQ4_NL | 7.268 | 2.303 / 4.096 | 0 | 0 |
| Q3 | Q2_0 | 7.402 | 2.314 / 4.096 | 398 | 0.0677 |
| Q3 | PTQ1_0 | 7.426 | 2.293 / 4.096 | 445 | 0.0799 |

Cambiar la tabla costo 27 aciertos en IQ2 y 10 en Q3, con subidas de perplejidad del 2,31 % y del 2,17 %. El autor advierte que la muestra es pequena y solo en ingles, y que no sirve para predecir rendimiento en chat, codigo o prompts largos. El resultado en WinoGrande se cita como 910 con PTQ1_0 y UD-IQ2_XXS, pero la model card esta truncada y no se indica la comparativa completa.

## Requisitos de hardware
- RAM/VRAM estimada: el autor reporta 11.45 GiB de pico en una conversacion corta con UD-IQ2_XXS + PTQ1_0 en CPU Linux; en disco, 15.23 GiB para ese par, 22.20 GiB para Q3_K_XL + PTQ1_0 y 23.40 GiB para Q3_K_XL + Q2_0.
- GPU recomendadas: no disponibles. Las pruebas se hicieron con `-ngl 0`, es decir, sin descargar capas en GPU.
- Compatibilidad con GPU consumer: no confirmada; solo hay evidencia de ejecucion en CPU.
- Opciones de despliegue: llama.cpp b13638 (probado), via `llama-cli` con `-hf` o descarga con la CLI de Hugging Face. vLLM, Ollama y TGI no aparecen documentados.
- Latencia y throughput: no disponibles; los comandos de referencia usan `-t 4 -tb 4 -b 512 -ub 128 -fa on`.
- Requiere cargar dos ficheros coordinados; la disposicion de la tabla aparte necesita `--ple`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| paulccg/Qwen4-35B-A3B-Engram-GGUF | 56,38 B totales (MoE) | no disponible | Perplejidad 7.200 (IQ2+PTQ1_0) | Apache 2.0 | GGUF en Hugging Face, 826 descargas |
| unsloth/Qwen4-35B-A3B-GGUF | 56,38 B totales (MoE) | no disponible | Perplejidad 7.037 (IQ2+IQ4_NL) | Apache 2.0 (base) | GGUF en Hugging Face, pares de 21.79 GiB y 28.76 GiB |
| Qwen/Qwen4-35B-A3B (base oficial) | 56,38 B totales (MoE) | no disponible | no disponible | Apache 2.0 | Safetensors en Hugging Face |

No se dispone de informacion de otras alternativas de la misma categoria (mismo tamano o misma tarea) en la documentacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion degrada la salida: la tabla PTQ1_0 reduce los aciertos de primer token en 27 de 4.096 predicciones frente a la tabla IQ4_NL, y la perplejidad sube entre un 2,17 % y un 2,31 % en la prueba del autor.
- Las mediciones son sobre 16 pasajes de WikiText-2 en ingles, con `-c 2048` de contexto; no hay evidencia sobre prompts largos, chat, codigo o multilingue.
- La model card esta truncada: faltan detalles de arquitectura, entrenamiento, idiomas y evaluacion, por lo que no se puede confirmar el rendimiento real del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el uso en produccion requiere pruebas propias.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 en el paquete; el modelo base tambien figura como Apache 2.0, pero conviene verificar los terminos completos del repositorio de Qwen.
- Dependencia operativa: requiere llama.cpp b13638 o superior, la opcion `--ple` para tablas aparte y mantener juntos los dos ficheros; usar un solo shard rompe la carga.
- El componente Engram anade 4-5 GiB de RAM adicional a la tabla, por lo que el consumo real de memoria supera al de un MoE convencional del mismo tamano de transformador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/paulccg/Qwen4-35B-A3B-Engram-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Selector de ficheros y comandos: https://paul-cch.github.io/which-gguf/qwen4-engram/
- Repositorio de evaluacion: https://github.com/paul-cch/which-gguf
- Release de llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Resultados IQ2: ./iq2-predictions.csv | ./iq2.json
- Resultados Q3: ./predictions.csv | ./results.json
- Checksums: ./SHA256SUMS
