# SergiioB/Muse-Glimmer-1.5-30B-KroQ-v1-3.0bpw

## Resumen

Muse-Glimmer-1.5-30B-KroQ-v1-3.0bpw es un checkpoint cuantizado del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicado por SergiioB bajo el formato KroQ v1.0 (Kronecker-Fisher Quantization). Se trata de un Transformer causal denso de aproximadamente 29.600 millones de parametros con un codificador de vision completo (Perception Vision Encoder) que se conserva byte a byte en BF16, lo que permite mantener capacidades de entrada imagen-texto sin perdida en la rama visual. El problema que resuelve es el de llevar un modelo de cerca de 30.000 millones de parametros a un formato ejecutable en GPU de 24-32 GB: reduce el peso de 55,46 GiB en BF16 a 17,39 GiB, un factor de 3,19 veces.

La relevancia de esta ficha es doble. Por un lado, el metodo de cuantizacion combina asignacion fraccional de bits por capa (MCKP con 13 escalones entre 2,5 y 4,0 bpw), cuantizacion de Fisher bidireccional y un proceso de "healing" mediante Forward-KL en modo inverso con huella de sistema de archivos nula. Por otro lado, el runtime asociado, xe-serve v0.20.0, esta orientado a GPUs Intel Arc Pro B60/B70 con kernels OpenCL AOT de trellis 0-ULP, lo que lo convierte en una alternativa poco comun frente al ecosistema habitual de llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de vision (Perception Vision Encoder) |
| Parametros totales | ~29.600.000.000 (modelo base); 9.337.520.416 parametros en los pesos embebidos reportados por metadatos del Hub |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | KroQ v1.0 con asignacion fraccional de 2,5 a 4,0 bpw en pasos de 0,125 bpw; este checkpoint tiene 2,9999 bpw efectivos. Otros tensores (vision, embeddings, normas, LM head) en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato de cable KRQ1, 5 shards, 18.675.451.760 B) |

## Arquitectura y entrenamiento

El modelo base es un Transformer causal denso de unos 29,6B parametros con un codificador de vision integrado. Este checkpoint no entrena el modelo de cero: parte de los pesos BF16 de meta-models/Muse-Glimmer-1.5-30B y aplica cuantizacion de dos lados con estadisticas de Fisher de Kronecker (H_128 + D_y) sembradas con el conjunto sealed6, que cubre seis dominios: chat_instruct, code, math_stem, multilingual, structured_json y wiki. Sobre las 416 proyecciones lineales del modelo de lenguaje se aplica una asignacion de bits fraccional mediante un problema de mochila multiple (MCKP) con 13 escalones entre 2,5 y 4,0 bpw, lo que da lugar a una tasa efectiva de 2,9999 bpw.

La segunda parte del proceso es el "healing". Se aplica un post-heal por capa en 52 de 52 capas (8 pasos por capa, con mejora registrada en todas ellas) y despues un healing streaming de Forward-KL en modo inverso en 2 pasos, que reduce la KL del split de 45,24 a 23,69 mnat (-47,6%). Ese proceso se pliega sin perdida en las escalas Svh del formato KRQ1, con 0 bytes de coste adicional en tiempo de ejecucion. La cuantizacion se realizo nativamente en 2x Intel Arc Pro B70 con un kernel OpenCL de trellis 0-ULP (bmg_g31). Segun los recibos de verificacion del autor, el roundtrip de dequantizacion tiene 0 ULP de error y los 1.020 tensores de passthrough (vision, embeddings, normas y LM head) coinciden byte a byte con el BF16 original.

## Capacidades

- Generacion de texto conversacional con entrada multimodal imagen-texto (pipeline image-text-to-text).
- Procesamiento de imagenes y video mediante el codificador de vision conservado en BF16 sin perdida de precision respecto al original.
- Razonamiento y generacion de codigo y matematicas, segun los dominios usados en las estadisticas de Fisher (code, math_stem).
- Salida estructurada en JSON, dominio cubierto explicitamente en el conjunto sealed6.
- Capacidades multilingues: el conjunto sealed6 incluye un dominio multilingual, aunque el listado concreto de idiomas no esta publicado.
- Compatible con la API OpenAI de chat completions (/v1/chat/completions) a traves de xe-serve, e incluye una interfaz web integrada (/ui).
- Soporte de paralelismo de tensores (--tp 2) en xe-serve.
- No disponible: soporte explicito de tool calling, modo de razonamiento con etiquetas think, audio o agentes multi-paso; la model card no lo documenta.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede atender conversaciones en las que el usuario adjunta capturas, facturas o fotos de producto, ya que el codificador de vision se conserva intacto en BF16 y el checkpoint cabe en una GPU de 24-32 GB, lo que abarata el despliegue.
- Extraccion de datos de documentos a JSON: el proceso de cuantizacion se sembro con estadisticas del dominio structured_json, de modo que el modelo mantiene capacidad para devolver salidas estrictamente estructuradas a partir de imagenes de formularios o tablas.
- Asistente de programacion en estaciones de trabajo con GPU Intel Arc: mediante xe-serve y su kernel OpenCL AOT, permite ejecutar un modelo de cerca de 30B en una Arc Pro B60 de 24 GB o B70 de 32 GB, escenario hasta ahora dificil con pesos BF16.
- Analisis de imagenes en entornos con VRAM limitada: reduccion de 55,46 GiB a 17,39 GiB que deja margen para cache KV, util para clasificacion o descripcion de imagenes en lotes con ventanas de contexto largas.
- Despliegue en servidor con dos GPU Arc Pro B70: el soporte de tensor parallelism (--tp 2) permite repartir el checkpoint y mejorar el throughput en tareas de inferencia concurrente con la API compatible con OpenAI.
- Evaluacion comparativa de tecnicas de cuantizacion: es un caso de uso de investigacion, porque el autor publica recibos de PPL, KL y acuerdo top-1, y dispone de un hermano de 4,0 bpw para comparar calidad frente a tamano.

## Benchmarks y rendimiento

Evaluado sobre wikitext-2-raw-v1 (4.088 tokens de evaluacion) por el autor:

| Variante | Tamano en disco | PPL (↓) | Δ PPL vs BF16 | Forward KL (↓) | Acuerdo top-1 (↑) | SQNR medio |
|---|---:|---:|---:|---:|---:|---:|
| BF16 teacher (Muse-Glimmer-1.5-30B) | 55,46 GiB | 9,8683 | 0,0000 | 0,00 mnat | 100,00 % | infinito |
| KroQ v1.0 4.0bpw (Healed) | 20,32 GiB | 9,9267 | +0,0584 | 13,10 mnat | 95,01 % | 22,93 dB |
| KroQ v1.0 3.0bpw (Pre-FKL) | 17,39 GiB | 10,2384 | +0,3701 | 47,19 mnat | 91,05 % | 17,29 dB |
| KroQ v1.0 3.0bpw (Post-FKL, publicado) | 17,39 GiB | 10,2355 | +0,3672 | 46,51 mnat | 91,10 % | 17,29 dB |

No se han publicado resultados de benchmarks en la informacion disponible para tareas tipo MMLU, HumanEval o GSM8K. El autor reporta que la asignacion fraccional MCKP tiene una relacion de KL predicha de 0,6817 veces frente a una cuantizacion uniforme a 3,0 bpw.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,39 GiB solo de pesos (18.675.451.760 B en 5 shards); a ello hay que sumar la cache KV, cuyo tamano no esta publicado, por lo que el total debe quedar por debajo de los 24-32 GB de las GPU objetivo.
- GPU recomendadas por el autor: Intel Arc Pro B60 (24 GB) y Arc Pro B70 (32 GB); la cuantizacion se genero en 2x Arc Pro B70 con el kernel OpenCL bmg_g31.
- Cabe en GPU de consumo: si, en terminos de huella de pesos, cualquier tarjeta con 24 GB o mas, aunque el runtime publicado (xe-serve) esta orientado a Intel Arc y la model card no documenta soporte de NVIDIA/AMD.
- Opciones de despliegue: xe-serve v0.20.0 (binario Linux x86_64, paquete de kernels AOT sin spill, imagen GHCR), con auto-perfilado sin flags y soporte de tensor parallelism (--tp 2). No se documenta compatibilidad con llama.cpp, vLLM, Ollama o TGI, dado que el formato de cable KRQ1 no es GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Runtime |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B | No disponible | BF16, 55,46 GiB | Apache-2.0 | Ecosistema general |
| Muse-Glimmer-1.5-30B-KroQ-v1-4.0bpw | ~29,6B | No disponible | KroQ 4,0 bpw, 20,32 GiB | Apache-2.0 | xe-serve |
| Muse-Glimmer-1.5-30B-KroQ-v1-3.0bpw (este) | ~29,6B | No disponible | KroQ 3,0 bpw, 17,39 GiB | Apache-2.0 | xe-serve |
| Alternativas de otros autores del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a la propia familia porque la informacion disponible no incluye modelos de otros autores comparables en parametros, contexto o tarea.

## Limitaciones y advertencias

- La cuantizacion a 3,0 bpw degrada la perplejidad en +0,3672 puntos frente al BF16 (10,2355 frente a 9,8683) y reduce el acuerdo top-1 al 91,10 %; en tareas sensibles a precision conviene evaluar el hermano de 4,0 bpw.
- El formato KRQ1 es propietario de este proyecto: no es convertible directamente a GGUF ni ejecutable con los runtimes habituales, lo que crea dependencia de xe-serve v0.20.0.
- El runtime documentado se orienta exclusivamente a GPU Intel Arc (B60/B70) y a Linux x86_64; el soporte en otras plataformas no esta acreditado en la model card.
- La longitud de contexto no esta publicada, por lo que no pueden planificarse cargas con ventanas largas sin validacion previa.
- La lista de idiomas soportados no esta publicada; aunque el conjunto de Fisher incluye un dominio multilingual, no se garantiza calidad en castellano u otros idiomas concretos.
- No hay evidencia publicada de tool calling, modo de razonamiento explicito ni rendimiento en benchmarks estandar (MMLU, HumanEval, GSM8K), lo que dificulta comparar con otros modelos.
- Riesgo de alucinacion inherente al modelo base: no se aportan evaluaciones de fidelidad factual ni de tasas de alucinacion en la informacion disponible.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, es decir, carece de validacion independiente de la comunidad; los datos de calidad son recibos del propio autor.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de un modelo base de meta-models conviene revisar la licencia original del base model, que la model card indica como coincidente.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/SergiioB/Muse-Glimmer-1.5-30B-KroQ-v1-3.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante KroQ 4.0 bpw: https://huggingface.co/SergiioB/Muse-Glimmer-1.5-30B-KroQ-v1-4.0bpw
- Repositorio del formato KroQ: https://github.com/SergiioB/kroq
- Runtime xe-serve v0.20.0: https://github.com/SergiioB/xe-serve/releases/tag/v0.20.0
- Coleccion KroQ v1: https://huggingface.co/collections/SergiioB/kroq-v1-kronecker-fisher-quantized-models-6b33fa136dc0f5dcf309297b
