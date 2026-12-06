# xv0y5ncu/clef-flash-GLQ-trellis-3inst-4bpw

## Resumen

clef-flash-GLQ-trellis-3inst-4bpw es una cuantizacion GLQ de 4 bits por peso del modelo multimodal Cloudflare/clef-flash, publicada por el usuario xv0y5ncu. El modelo base es un transformer hibrido de Qwen3.5 con torre de vision, orientado a la produccion de salidas estructuradas tipadas (decisiones, clasificaciones y puntuaciones) a partir de entradas de imagen y texto. Esta version cuantizada mantiene los pesos comprimidos en memoria y los decodifica al vuelo mediante un kernel CUDA fusionado, reduciendo el peso en VRAM de 17,8 GiB a 5,33 GiB.

La relevancia de este checkpoint es que demuestra que la cuantizacion por trellis (QTIP TCQ) combinada con transformada de Hadamard aleatorizada y LDLQ permite bajar a 4 bits por peso con una perdida de precision minima: 0,8507 frente a 0,8526 de media en el benchmark EvalSafe O*NET sobre 1.500 preguntas. El modelo tiene 2.702.987.506 parametros totales y un contexto configurable de hasta 16.384 tokens en el ejemplo de despliegue.

El modelo esta pensado para servir mediante vLLM con el plugin glq, exponiendo un endpoint `/v1/systemone` que responde preguntas tipadas con probabilidades sobre opciones permitidas. No es un modelo conversacional generalista, sino un motor de decision estructurada con soporte multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 con atencion completa y GatedDeltaNet, mas torre de vision |
| Parametros totales | 2.702.987.506 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | GLQ trellis 4 bpw (QTIP TCQ, variante 3inst) + RHT + LDLQ; existe build a 2 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria vllm) |
| Tamano en disco | 5,66 GB (repo: 14,1 GB) |
| SQNR medio de pesos | 22,02 dB sobre 202 capas cuantizadas |
| Calibracion | 128 muestras x 2048 tokens (WikiText-2) |
| Capas cuantizadas | 200 proyecciones lineales de 32 capas del decodificador de texto + embed_tokens y lm_head |
| Capas en bf16 | Torre de vision, in_proj_a / in_proj_b de GatedDeltaNet, joint schema head |

## Arquitectura y entrenamiento

El modelo base clef-flash emplea una arquitectura hibrida que combina capas de atencion completa con capas GatedDeltaNet (un mecanismo de estado recurrente lineal), organizadas en 32 capas de decodificador de texto, mas una torre de vision para entrada de imagen. La cabeza de salida es un joint schema head que produce salidas tipadas (preguntas con opciones yes/no, choice o score) en lugar de texto libre.

Esta version GLQ cuantiza las 200 proyecciones lineales del decodificador (q/k/v/o de atencion completa, in_proj_qkv, in_proj_z y out_proj de GatedDeltaNet, y las MLP) a 4,0 bits por peso uniformes mediante trellis-coded quantization QTIP en variante 3inst, con transformada de Hadamard aleatorizada y LDLQ. Las tablas de lookup de token embeddings y lm_head (248.320 x 4096) se codifican fila a fila y se decodifican solo para las filas consultadas, pasando de 1,89 GiB a 0,47 GiB cada una. La torre de vision, los parametros in_proj_a e in_proj_b de GatedDeltaNet y el joint schema head se mantienen en bf16. La calibracion se realizo con 128 muestras de 2.048 tokens de WikiText-2. No se dispone de informacion sobre el volumen de datos de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de salidas estructuradas tipadas: responde preguntas con opciones yes/no, choice o score, devolviendo probabilidades sobre cada opcion permitida.
- Clasificacion y puntuacion: produce niveles de score y la puntuacion esperada calculada a partir de las probabilidades.
- Entrada multimodal de imagen y texto (image-text-to-text), aunque las entradas de imagen y video no se probaron en este build segun la model card.
- Razonamiento de decision sobre estados de agentes: evalua estados de un agente de codificacion y emite ratings.
- Soporte de hasta 26 opciones por pregunta; mas opciones se rechazan con HTTP 400.
- Integracion con vLLM mediante el endpoint `/v1/systemone` y la clase ClefFlashForJointSchema.
- No soporta un campo `instructions` de nivel superior: las instrucciones deben ir en cada pregunta.
- Capacidades multilingues: no disponible.

## Casos de uso

- Moderacion y triaje de mensajes de soporte: el modelo evalua si un mensaje expresa urgencia (pregunta tipo noul) y devuelve la probabilidad de yes/no, adecuado para enrutar tickets en colas prioritarias.
- Clasificacion de intenciones en atencion al cliente: con preguntas tipo choice de hasta 26 opciones, se puede mapear un mensaje entrante a una categoria de incidencia concreta y obtener la distribucion de probabilidad para umbrales de confianza.
- Puntuacion de calidad o severidad: mediante preguntas tipo score, asigna un nivel y una puntuacion esperada, util para priorizar incidencias tecnicas o valorar la gravedad de un fallo reportado.
- Evaluacion de estados de agentes de codificacion: la model card mide el rating de un estado de agente de codificacion en 9 estados, lo que permite integrar el modelo como juez en pipelines de agentes que necesitan decidir el siguiente paso.
- Extraccion de decisiones estructuradas en pipelines de CI/CD: al devolver JSON con probabilidades por opcion, se puede consumir desde scripts que deciden si un cambio pasa una compuerta de calidad.
- Despliegue en GPUs con memoria limitada: con 5,33 GiB de pesos en VRAM a 4 bpw, cabe junto a otros modelos en una misma GPU ajustando `--gpu-memory-utilization`, lo que permite servir el clasificador en paralelo a un LLM generativo.
- Procesamiento por lotes de evaluaciones: la model card reporta 1.500 preguntas EvalSafe en 371 s con 8 peticiones en vuelo, adecuado para ejecuciones de evaluacion a gran escala.

## Benchmarks y rendimiento

Resultados sobre EvalSafe O*NET (1.500 preguntas), comparando el modelo base en bf16 con las dos cuantizaciones GLQ:

| Benchmark | Metrica | Preguntas | bf16 | GLQ 4 bpw (este repo) | GLQ 2 bpw |
|---|---|--:|--:|--:|--:|
| EvalSafe O*NET, global | media de las 3 medias por tipo | 1.500 | 0,8526 | 0,8507 | 0,8384 |
| Preguntas yes/no | 1 - JSD | 810 | 0,9208 | 0,9187 | 0,9073 |
| Preguntas score | acuerdo de score | 480 | 0,8810 | 0,8799 | 0,8709 |
| Preguntas choice | 1 - JSD | 210 | 0,7560 | 0,7534 | 0,7371 |
| Global sin las 13 preguntas rechazadas | media de las 3 medias por tipo | 1.487 | 0,8692 | 0,8672 | 0,8547 |

Rendimiento medido en una RTX PRO 6000 (96 GB) con vLLM 0.33.0:

| Metrica | bf16 | GLQ 4 bpw | GLQ 2 bpw |
|---|--:|--:|--:|
| Pesos en VRAM | 17,8 GiB | 5,33 GiB | 3,23 GiB |
| Un rating de estado de agente de codificacion (9 estados, peticiones secuenciales) | 23-38 ms | 62-86 ms | 63-87 ms |
| 1.500 preguntas EvalSafe, 8 en vuelo | 165 s | 371 s | 371 s |

## Requisitos de hardware

- VRAM estimada para inferencia: 5,33 GiB solo de pesos a 4 bpw; 3,23 GiB a 2 bpw; 17,8 GiB en bf16.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la tarjeta de referencia de las mediciones; cualquier GPU con al menos 8-10 GiB libres deberia poder cargar los pesos a 4 bpw, aunque no se han publicado pruebas en consumer GPU.
- Cabe en GPU consumer: previsiblemente si a 4 bpw y 2 bpw por el tamano de pesos, pero no hay mediciones publicadas en tarjetas como RTX 4090 o RTX 3090.
- Opciones de despliegue: exclusivamente vLLM 0.33.0 con el plugin glq >= 0.8.40 (`pip install 'glq[vllm]>=0.8.40' 'vllm==0.33.0'`). SGLang y la ruta Python del modelo base no se probaron con pesos GLQ.
- Latencia: 62-86 ms por rating de estado de agente a 4 bpw, aproximadamente el doble que bf16.
- Throughput: 1.500 peticiones en 371 s con 8 en vuelo a 4 bpw.
- Nota: vLLM llena el resto de la GPU con KV cache segun `--gpu-memory-utilization`; reducirlo si se comparte GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento EvalSafe O*NET | Licencia | Formato |
|---|---|--:|--:|---|---|
| clef-flash-GLQ 4 bpw (este repo) | 2,70 B | 16.384 | 0,8507 | apache-2.0 | safetensors GLQ |
| clef-flash-GLQ 2 bpw | 2,70 B | 16.384 | 0,8384 | apache-2.0 | safetensors GLQ |
| Cloudflare/clef-flash (bf16) | 2,70 B | 16.384 | 0,8526 | apache-2.0 | safetensors bf16 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (motores de decision estructurada multimodal) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha probado con vLLM 0.33.0 y glq >= 0.8.40; con glq 0.8.39 el servidor falla al cargar con el error "There is no module or parameter named 'embed_tokens.SV'".
- Las entradas de imagen y video no se probaron en este build, pese a que el pipeline declarado es image-text-to-text.
- Maximo de 26 opciones por pregunta; mas opciones devuelven HTTP 400.
- No acepta un campo `instructions` de nivel superior; debe ir en cada pregunta.
- La ruta Python del modelo base (`joint_schema_model.py`, `load_release_model`) no esta incluida en este repo y no se probo con pesos GLQ.
- La cuantizacion introduce una perdida pequena pero medible de precision (0,0019 en la metrica global frente a bf16) y duplica la latencia por peticion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de clasificacion estructurada, el riesgo se concentra en la calibracion de probabilidades.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; la model card no los declara.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Cloudflare/clef-flash.
- El repo ocupa 14,1 GB aunque los pesos efectivos son 5,66 GB, lo que implica mayor coste de almacenamiento y descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/clef-flash-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Build a 2 bpw: https://huggingface.co/xv0y5ncu/clef-flash-GLQ-trellis-3inst-2bpw
- Dataset EvalSafe O*NET: https://huggingface.co/datasets/typesafeAI/evalsafe-onet
- Pull request del plugin glq: https://github.com/cnygaard/glq/pull/212
- Paper de referencia (arxiv:2406.11235): https://arxiv.org/abs/2406.11235
