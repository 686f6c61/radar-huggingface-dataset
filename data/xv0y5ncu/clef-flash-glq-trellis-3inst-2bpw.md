# xv0y5ncu/clef-flash-GLQ-trellis-3inst-2bpw

## Resumen

clef-flash-GLQ-trellis-3inst-2bpw es una cuantizacion a 2 bits por peso (2 bpw) del modelo multimodal Cloudflare/clef-flash, publicada por el usuario xv0y5ncu. El modelo base es un modelo de decision post-entrenado sobre Qwen3.5 que transforma entradas de imagen y texto en salidas estructuradas tipadas (clasificacion, puntuaciones y eleccion entre opciones), disenado para el sistema SystemOne/Jev de Cloudflare.

Se trata de un checkpoint cuantizado con GLQ (trellis-coded quantization QTIP TCQ, variante 3inst, mas transformada de Hadamard aleatorizada y LDLQ), con un tamano en disco de 3,42 GB y unos 3,23 GiB de pesos en VRAM, frente a los 17,8 GiB de la version bf16. El objetivo es reducir drasticamente el consumo de memoria manteniendo una precision casi identica en la tarea de evaluacion EvalSafe O*NET.

Es relevante ahora porque demuestra que es posible servir un modelo de decision multimodal de 1.584 millones de parametros con una calidad cercana a bf16 en menos de 4 GiB de VRAM, algo util para despliegues en tarjetas consumer o entornos con memoria limitada mediante vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas GatedDeltaNet y atencion completa (herencia Qwen3.5) |
| Parametros totales | 1.584.681.202 |
| Parametros activos | no disponible |
| Longitud de contexto | 16384 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | GLQ trellis 2 bpw (QTIP TCQ 3inst + RHT + LDLQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion GLQ, libreria vLLM) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash es un modelo de decision post-entrenado sobre Qwen3.5 con un bloque de decodificador de texto de 32 capas. Combina atencion completa (proyecciones q/k/v/o) con capas GatedDeltaNet (proyecciones in_proj_qkv, in_proj_z y out_proj). Incluye una torre de vision y una cabeza de esquema conjunta (joint schema head) que permite emitir salidas tipadas estructuradas.

La cuantizacion aplicada en este checkpoint es GLQ a 2 bpw uniforme mediante trellis-coded quantization (QTIP TCQ, variante 3inst) combinada con transformada de Hadamard aleatorizada (RHT) y LDLQ. Se cuantizan las 200 proyecciones lineales de las 32 capas del decodificador de texto y las tablas de embeddings (embed_tokens y lm_head, cada una de 248.320 x 4096, codificadas fila a fila). Se mantienen en bf16 la torre de vision, las proyecciones GatedDeltaNet in_proj_a e in_proj_b y la cabeza de esquema conjunta. La calibracion se realizo con 128 muestras de 2048 tokens de WikiText-2, obteniendo una SQNR media de pesos de 10,24 dB sobre 202 capas cuantizadas. El algoritmo de decodificacion en el kernel CUDA se aplica en tiempo de carga y decodificacion; el modelo usa el formato de prompt fijo de SystemOne para preguntas estructuradas.

## Capacidades

- Generacion de salidas estructuradas tipadas: preguntas yes/no (noul), eleccion entre opciones (choice) con hasta 26 opciones y preguntas de puntuacion (score) con indice de nivel y valor esperado.
- Clasificacion y decision sobre entradas de texto y, segun la arquitectura base, imagen (pipeline image-text-to-text; en este checkpoint las entradas de imagen y video no fueron probadas con vLLM).
- Salida de probabilidades por pregunta clave, lo que permite calibrar y deshacer las decisiones de clasificacion.
- Capacidad conversacional y de decision multi-turno segun los tags del modelo.
- Sin soporte documentado de tool calling ni de agentes multi-paso en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Moderacion y triaje de mensajes: evaluar si una incidencia (por ejemplo, un fallo de integracion con Stripe) expresa urgencia mediante preguntas noul, con probabilidades por opcion para establecer umbrales de escalado.
- Clasificacion de tickets de soporte: emitir preguntas choice para asignar categoria y prioridad de forma estructurada y consistente, con hasta 26 opciones por pregunta.
- Puntuacion de riesgo o severidad: usar preguntas score para obtener un indice de nivel y su valor esperado, util en flujos de triaje automatico.
- Evaluacion de estados de agentes de codigo: el modelo puede calificar estados de un agente de programacion (los benchmarks miden una calificacion de estado de 9 estados) para decidir si continuar o corregir el plan.
- Analisis de entradas visuales: con la torre de vision del modelo base, potencial procesamiento de capturas o imagenes acompanadas de texto para generar decisiones tipadas (no probado en esta build cuantizada).
- Despliegue en entornos de memoria limitada: servir el modelo en una GPU consumer o compartida gracias a los 3,23 GiB de pesos en VRAM, con vLLM y la cuantizacion glq.
- Sistemas de evaluacion automatica con esquemas fijos: al leer un prompt fijo, es adecuado para pipelines donde se requiere consistencia de formato y probabilidades calibradas en lugar de texto libre.

## Benchmarks y rendimiento

| Benchmark | Metrica | Preguntas | bf16 | GLQ 4 bpw | GLQ 2 bpw |
|---|---|---:|---:|---:|---:|
| EvalSafe O*NET, global | media de las 3 medias por tipo | 1.500 | 0.8526 | 0.8507 | 0.8384 |
| ... preguntas yes/no | 1 - JSD | 810 | 0.9208 | 0.9187 | 0.9073 |
| ... preguntas score | acuerdo de puntuacion | 480 | 0.8810 | 0.8799 | 0.8709 |
| ... preguntas choice | 1 - JSD | 210 | 0.7560 | 0.7534 | 0.7371 |

La fila adicional "global sin las 13 preguntas rechazadas" aparece truncada en la informacion disponible y no se incluye.

Rendimiento de servido medido en una RTX PRO 6000 (96 GB) con vLLM 0.33.0:

| Metrica | bf16 | GLQ 4 bpw | GLQ 2 bpw |
|---|---:|---:|---:|
| Pesos en VRAM | 17,8 GiB | 5,33 GiB | 3,23 GiB |
| Calificar un estado de agente de codigo (9 estados, secuencial) | 23-38 ms | 62-86 ms | 63-87 ms |
| 1.500 preguntas EvalSafe (1 peticion cada una, 8 en vuelo) | 165 s | 371 s | 371 s |

## Requisitos de hardware

- VRAM: 3,23 GiB de pesos en VRAM mas la cache KV que vLLM reserve segun --gpu-memory-utilization; en disco el repo ocupa 3,42 GB.
- GPU recomendadas: RTX PRO 6000 (96 GB) fue el hardware de medida; por el tamano de pesos cabe en GPUs consumer de 8-12 GB o mas, siempre que la cache KV y la torre de vision en bf16 lo permitan.
- Cabe en GPU consumer: si, con 4-8 GB de VRAM destinados a pesos y cache, aunque no se documentan medidas concretas en tarjetas consumer.
- Opciones de despliegue: vLLM 0.33.0 con el plugin glq >= 0.8.40 es el unico runtime probado; llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible. SGLang no fue probado.
- Latencia y throughput: calificacion de un estado de agente de codigo en 63-87 ms; el conjunto completo de 1.500 preguntas en 371 s con 8 peticiones en vuelo; aproximadamente la mitad de velocidad que la version bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | VRAM de pesos | EvalSafe global | Licencia |
|---|---|---:|---:|---:|---|
| Cloudflare/clef-flash (bf16) | 1.584 M | bf16 | 17,8 GiB | 0.8526 | Apache 2.0 |
| clef-flash GLQ 4 bpw | 1.584 M | GLQ 4 bpw | 5,33 GiB | 0.8507 | Apache 2.0 |
| clef-flash GLQ 2 bpw (este) | 1.584 M | GLQ 2 bpw | 3,23 GiB | 0.8384 | Apache 2.0 |

No se dispone de datos de modelos comparables de otros autores en la informacion disponible.

## Limitaciones y advertencias

- El modelo base es de decision con prompt fijo: se rechaza con HTTP 400 cualquier campo instructions de nivel superior; las instrucciones deben ir en cada pregunta.
- Limite de 26 opciones por pregunta; mas opciones se rechazan con HTTP 400.
- Las entradas de imagen y video no se probaron con esta build cuantizada, pese a que el pipeline declarado es image-text-to-text.
- La calidad cae respecto a bf16: 0.8384 frente a 0.8526 de media global en EvalSafe, con mayor caida en preguntas choice (0.7371 frente a 0.7560).
- El servido es aproximadamente dos veces mas lento que bf16 en el hardware medido.
- El runtime Python del modelo base (joint_schema_model.py, load_release_model) no se incluye en este repo ni se probo con los pesos GLQ; SGLang no se probo.
- Requiere glq >= 0.8.40 y vLLM 0.33.0; con versiones anteriores el servidor falla al cargar.
- Idiomas soportados no documentados; sesgos conocidos no documentados.
- Riesgo de alucinacion inherente a modelos de lenguaje, aunque las salidas tipadas con probabilidades limitan el impacto en tareas de clasificacion.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/clef-flash-GLQ-trellis-3inst-2bpw
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Build GLQ 4 bpw: https://huggingface.co/xv0y5ncu/clef-flash-GLQ-trellis-3inst-4bpw
- Repositorio GLQ: https://github.com/cnygaard/glq
- Pull request glq: https://github.com/cnygaard/glq/pull/212
- Paper referenciado: https://arxiv.org/abs/2406.11235
