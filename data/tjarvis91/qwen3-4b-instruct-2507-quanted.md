# tjarvis91/Qwen3-4B-Instruct-2507-quanted

## Resumen

Qwen3-4B-Instruct-2507-quanted es una cuantizacion agresiva del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario tjarvis91 (JE Horizon) bajo el identificador tjarvis91/Qwen3-4B-Instruct-2507-quanted. El objetivo declarado es comprimir un modelo de 4.020 millones de parametros en formato BF16 (7,492 GiB) hasta un rango de 1,08-1,28 GiB, equivalente a la huella de memoria de un modelo de 1.700 millones de parametros en 4 bits, para permitir su ejecucion en contenedores cloud de 2 GB de RAM y en portatiles de 4 GB sin errores de memoria.

El repositorio incluye dos formatos de runtime: un fichero safetensors acompanado de lamq.json (1,118 GiB, 2,387 bits por peso) basado en la tecnica LookAtMyQuant con transformada de Hadamard aleatorizada y trellis por filas de 12 bits, orientado a streaming en GPU mediante CUDA, MLX y Pool Forge; y un GGUF calibrado con importance matrix (IQ2_M, 1,409 GiB) pensado para inferencia rapida en CPU con llama.cpp y llama-server.

La relevancia de esta ficha radica en que demuestra una via poco habitual de compresion extrema (por debajo de 3 bits por peso) sobre un modelo instruct reciente de la familia Qwen3, con verificacion empirica declarada por el autor. No obstante, se trata de una publicacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, y con datos de parametros que no coinciden con el modelo base, lo que exige cautela antes de usarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 301.523.328 segun safetensors del repo; el autor declara 4.020 millones en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en el ejemplo de llama-server (valor de configuracion, no limite arquitectonico confirmado) |
| Tipos de cuantizacion | LAMQ Trellis + Hadamard a 2,387 bpw (safetensors); GGUF IQ2_M calibrado con imatrix |
| Idiomas soportados | Ingles (segun metadatos del repo) |
| Licencia | No disponible |
| Formato de pesos | safetensors + lamq.json; GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3 en su variante instruct de julio de 2025. Esta publicacion no entrena un modelo nuevo, sino que aplica un pipeline de cuantizacion post-entrenamiento sobre los pesos del modelo base. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre si el modelo base uso RLHF o DPO; esos datos corresponden a la model card de Qwen y no se reproducen aqui.

La innovacion tecnica reside en el metodo de compresion. El autor describe dos vias: por un lado, LookAtMyQuant Randomized Hadamard Incoherence, que aplica una transformada de Hadamard rapida basada en el producto de Sylvester y Paley para redistribuir la energia de los pesos y reducir outliers antes de cuantizar, combinada con un trellis por filas de 12 bits con Viterbi de 4.096 estados (variantes rtr2 y rtr3); por otro, un GGUF IQ2_M calibrado con importance matrix y trellis sobre retículo E8, orientado a inferencia en CPU. El autor reporta un RMSE relativo medio de 0,20466 sobre matrices rotadas y una tasa de acierto del 0,98 (49 de 50 preguntas) en una evaluacion de soporte RAG con recuperacion, con precision de intencion de 1,0.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento de un solo turno en modo instruct (la variante 2507 elimina el modo thinking hibrido de otras versiones de Qwen3, segun la convencion de la familia).
- Generacion de codigo y resolucion de tareas de matematicas basicas, sujetas a la perdida de precision propia de una cuantizacion a 2,387 bpw.
- Soporte de tool calling y function calling heredado del modelo base, aunque no verificado en esta cuantizacion.
- Capacidades multilingues limitadas al ingles segun los metadatos del repo.
- Ejecucion en CPU con llama.cpp y llama-server, y en GPU mediante CUDA, MLX y Pool Forge.
- Sin soporte declarado de vision, audio ni modo thinking explicito en esta publicacion.

## Casos de uso

- Atencion al cliente en contenedores de bajo coste: el GGUF IQ2_M de 1,409 GiB permite desplegar un modelo instruct de 4B en instancias de 2 GB de RAM en Fly.io o Railway, gestionando conversaciones multi-turno con contexto de hasta 4.096 tokens configurados.
- Respuesta aumentada por recuperacion (RAG) en dispositivos edge: el autor reporta una tasa de acierto del 0,98 en un test de soporte RAG con 50 preguntas, lo que lo hace adecuado para asistentes documentales en portatiles de 4 GB sin GPU.
- Clasificacion de intenciones y enrutamiento de consultas: la precision de intencion de 1,0 reportada en la evaluacion del autor sugiere utilidad en pipelines de triaje de tickets o mensajes antes de derivar a un modelo mayor.
- Prototipado rapido en CPU: con llama-server y 4 hilos, el modelo arranca en entornos sin GPU, lo que sirve para validar prompts y flujos conversacionales antes de escalar a hardware dedicado.
- Herramientas de escritorio y plugins locales: el tamano de 1,409 GiB cabe en aplicaciones de escritorio que necesitan un asistente integrado sin depender de la nube.
- Educacion y demostraciones: util para mostrar las capacidades y limitaciones de la cuantizacion extrema a estudiantes e investigadores, comparando la salida con el modelo base en BF16.
- Inferencia en streaming GPU con Pool Forge: el formato LAMQ permite cargar los pesos por streaming en CUDA o MLX, reduciendo la VRAM necesaria frente a una carga completa en BF16.

## Benchmarks y rendimiento

| Metrica | Resultado medido |
|---|---|
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (4,02B parametros) |
| Tamano original BF16 | 7,492 GiB |
| Tamano LAMQ Trellis+Hadamard | 1,118 GiB (compresion 6,7x, 2,387 bpw) |
| Tamano GGUF IQ2_M calibrado | 1,409 GiB (1,513 GB) |
| RMSE relativo medio en matrices rotadas | 0,20466 |
| Tasa de acierto en evaluacion RAG con recuperacion | 0,98 (49/50 preguntas) |
| Precision de intencion en la misma evaluacion | 1,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son los de la evaluacion propia del autor, no comparables directamente con metricas de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GiB en formato LAMQ y 1,4 GiB en formato GGUF IQ2_M, mas overhead de contexto y cache KV.
- GPU recomendadas: no especificadas por el autor; el formato LAMQ declara compatibilidad con CUDA y MLX, y el GGUF esta optimizado para CPU con -ngl 0 (sin offload a GPU).
- Cabe en GPU consumer: si, en cualquier GPU con 2 GB o mas de VRAM, aunque el autor no publica pruebas especificas en RTX 4090, A100 o H100.
- Opciones de despliegue: llama.cpp y llama-server para el GGUF; Pool Forge, CUDA y MLX para el formato LAMQ. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica que el GGUF esta pensado para inferencia rapida en CPU con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tjarvis91/Qwen3-4B-Instruct-2507-quanted | 4,02B (base) | 4.096 configurados | 1,118 GiB (LAMQ) / 1,409 GiB (GGUF) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | No disponible en esta ficha | 7,492 GiB (BF16) | No disponible en esta ficha | Hugging Face, oficial |
| Cuantizaciones GGUF Q4_K_M de Qwen3-4B | 4,02B | Segun modelo base | Aproximadamente 2,5 GiB (estimacion tipica, no verificada) | Segun modelo base | Multiples repositorios de la comunidad |

La comparativa con otras cuantizaciones de la comunidad no puede completarse con datos verificados en la informacion proporcionada; los tamanos de Q4_K_M son estimaciones de referencia y no cifras confirmadas para este modelo concreto.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. El modelo base Qwen suele publicarse bajo Apache 2.0, pero esta cuantizacion no lo especifica.
- Discrepancia en el recuento de parametros: el safetensors del repo declara 301.523.328 parametros, mientras el autor afirma 4,02B para el modelo base. Esta inconsistencia debe resolverse antes de confiar en la ficha.
- Cero descargas y cero likes: no hay evidencia de uso por terceros ni validacion independiente de los resultados.
- Cuantizacion a 2,387 bpw: la perdida de calidad frente al BF16 es esperable y no se ha medido con benchmarks estandar; el RMSE de 0,20466 indica un error relativo considerable en los pesos.
- Riesgo de alucinacion: agravado por la compresion extrema y por la ausencia de evaluaciones de fidelidad factual mas alla del test RAG del autor.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea degradado.
- Contexto: el valor de 4.096 tokens es una configuracion de ejemplo, no un limite arquitectonico confirmado; superarlo puede provocar degradacion o fallos.
- Dependencia de herramientas propietarias: el formato LAMQ requiere Pool Forge, CUDA o MLX, lo que limita la portabilidad frente al GGUF estandar.
- Fecha de creacion futura (2026-12-11): inconsistente con el calendario actual, lo que sugiere metadatos poco fiables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-quanted
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Sitio del autor (JE Horizon): https://jehorizon.com/
- Pool Forge: https://jehorizon.com/poolforge/
- PyRe GPU: https://jehorizon.com/pyre/
- Line ContractorDesk: https://jehorizon.com/apps/
