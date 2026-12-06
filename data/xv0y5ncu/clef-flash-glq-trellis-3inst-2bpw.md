# xv0y5ncu/clef-flash-GLQ-trellis-3inst-2bpw

## Resumen

clef-flash-GLQ-trellis-3inst-2bpw es una cuantizacion de 2.0 bits por peso del modelo multimodal Cloudflare/clef-flash, publicada por el usuario xv0y5ncu. El modelo base es un transformer hibrido de tipo Qwen3.5 (según los tags) orientado a una tarea muy concreta: recibir un estado en lenguaje natural (texto, y potencialmente imagen) y devolver respuestas tipadas y estructuradas a un conjunto de preguntas definidas por el usuario, con probabilidades sobre opciones cerradas. Es, por tanto, un modelo de decision y clasificacion estructurada, no un generador de texto libre.

La cuantizacion emplea GLQ (trellis-coded quantization QTIP en variante 3inst, con transformada de Hadamard aleatorizada y LDLQ), manteniendo los pesos comprimidos en memoria y decodificandolos al vuelo mediante un kernel CUDA fusionado. El checkpoint ocupa 3,42 GB en disco y carga 3,23 GiB de pesos en VRAM, frente a los 17,8 GiB del modelo en bf16. Esto lo hace atractivo para desplegar el modelo en GPUs con memoria limitada o compartida.

El modelo tiene 1.584.681.202 parametros totales y se sirve exclusivamente con vLLM (version 0.33.0 probada) mediante el plugin glq. Su relevancia actual radica en que demuestra una via practica para comprimir modelos de decision multietapa a 2 bits por peso con una perdida de precision moderada (0,8384 frente a 0,8526 en bf16 sobre EvalSafe O*NET), a costa de aproximadamente la mitad de velocidad de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido basado en Qwen3.5 (capas de atencion completa y GatedDeltaNet), con torre de vision y cabeza de esquema conjunta (joint schema head) |
| Parametros totales | 1.584.681.202 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de servicio con `--max-model-len 16384`) |
| Tipos de cuantizacion | GLQ trellis 2.0 bpw (QTIP TCQ variante 3inst + RHT + LDLQ); existe una variante de 4 bpw del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados GLQ, decodificados por kernel CUDA fusionado) |

## Arquitectura y entrenamiento

El modelo base clef-flash combina 32 capas de decodificador de texto con atencion completa (q/k/v/o) y capas GatedDeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`), ademas de una torre de vision y una cabeza de esquema conjunta que produce salidas tipadas. La cuantizacion GLQ afecta a las 200 proyecciones lineales de las 32 capas de texto y a las tablas de consulta de embeddings (`embed_tokens`) y `lm_head`, cada una de 248.320 x 4.096, codificadas fila a fila. Se mantienen en bf16 la torre de vision, las proyecciones `in_proj_a` e `in_proj_b` de GatedDeltaNet y la propia cabeza de esquema conjunta, copiada sin cambios del repositorio base.

La calibracion de la cuantizacion uso 128 muestras de 2.048 tokens de WikiText-2, alcanzando un SQNR medio de pesos de 10,24 dB sobre 202 capas cuantizadas. No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el esquema de cuantizacion trellis con decodificacion al vuelo: los pesos permanecen comprimidos en memoria y se decodifican mediante un kernel CUDA fusionado en cada pasada, sin apilar residuos, lo que permite una sola pasada de decodificacion a la tasa nativa del trellis.

## Capacidades

- Clasificacion estructurada y salida tipada: responde a preguntas definidas por el usuario con probabilidades sobre opciones cerradas, en tres tipos: `noul` (si/no), `choice` (opciones nominales) y `score` (niveles con puntuacion esperada).
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text`, aunque las entradas de imagen y video no se probaron con esta compilacion cuantizada.
- Razonamiento de decision sobre estados: evalua un estado en lenguaje natural (por ejemplo, un mensaje de soporte tecnico) y emite juicios tipados sobre urgencia, categoria u otras dimensiones definidas por el usuario.
- Soporte de multiples preguntas por peticion, cada una con sus propias instrucciones (hasta 26 opciones por pregunta).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No soporta tool calling ni function calling segun la informacion disponible; su interfaz es la de un endpoint de decision (`/v1/systemone`), no la de un chat generativo.
- No dispone de modo de razonamiento extendido ni etiquetas think segun la model card.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto de un mensaje de cliente y devuelve probabilidades tipadas sobre urgencia, categoria y sentimiento, lo que permite enrutar automaticamente en un sistema de helpdesk. Su ventana de 16.384 tokens admite conversaciones multi-turno o mensajes largos.
- Moderacion de contenido con criterios configurables: se definen preguntas de tipo `noul` y `choice` (por ejemplo, "¿el mensaje contiene lenguaje ofensivo?") y el modelo devuelve distribuciones de probabilidad que se pueden umbralizar en un pipeline de moderacion.
- Extraccion de atributos estructurados de documentos: dado un estado textual, el modelo responde preguntas de tipo `score` y `choice` para poblar campos tipados de una base de datos, con la ventaja de que la salida es un esquema cerrado y validable.
- Evaluacion de agentes de codigo: la model card mide la clasificacion de estados de un agente de codificacion (9 estados) en 63-87 ms por peticion, lo que permite monitorizar y puntuar interacciones de agentes en produccion en tiempo casi real.
- Clasificacion de riesgo en flujos financieros o de cumplimiento: con preguntas de tipo `score`, el modelo puede asignar niveles de riesgo a transacciones o comunicaciones y devolver la puntuacion esperada, integrable en sistemas de decision automatizada.
- Enrutamiento de conversaciones en asistentes virtuales: el modelo decide, con probabilidades calibradas, si un mensaje requiere escalado humano, que tipo de accion solicita o que nivel de prioridad tiene, alimentando un orquestador de agentes.
- Despliegue en GPUs compartidas o de gama media: con 3,23 GiB de pesos, el modelo puede convivir con otros servicios en una misma GPU (ajustando `--gpu-memory-utilization`), lo que lo hace adecuado para entornos de inferencia con presupuesto de memoria ajustado.

## Benchmarks y rendimiento

Datos publicados en la model card sobre EvalSafe O*NET (1.500 preguntas):

| Benchmark | Metrica | Preguntas | bf16 | GLQ 4 bpw | GLQ 2 bpw (este repo) |
|---|---|--:|--:|--:|--:|
| EvalSafe O*NET, global | media de las 3 medias por tipo | 1.500 | 0,8526 | 0,8507 | 0,8384 |
| Preguntas si/no | 1 - JSD | 810 | 0,9208 | 0,9187 | 0,9073 |
| Preguntas de puntuacion | acuerdo de puntuacion | 480 | 0,8810 | 0,8799 | 0,8709 |
| Preguntas de eleccion | 1 - JSD | 210 | 0,7560 | 0,7534 | 0,7371 |
| Global sin las 13 preguntas rechazadas | media de las 3 medias por tipo | 1.487 | 0,8692 | 0,8672 | 0,8547 |

Rendimiento medido en una RTX PRO 6000 (96 GB) con vLLM 0.33.0:

| Metrica | bf16 | GLQ 4 bpw | GLQ 2 bpw |
|---|--:|--:|--:|
| Pesos en VRAM | 17,8 GiB | 5,33 GiB | 3,23 GiB |
| Una evaluacion de un estado de agente de codigo (9 estados, peticiones secuenciales) | 23-38 ms | 62-86 ms | 63-87 ms |
| Las 1.500 preguntas de EvalSafe (una peticion cada una, 8 en vuelo) | 165 s | 371 s | 371 s |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,23 GiB de pesos para esta compilacion de 2 bpw; 5,33 GiB para la de 4 bpw; 17,8 GiB para el modelo base en bf16. A esto se suma la cache KV que vLLM reserva segun `--gpu-memory-utilization`.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la tarjeta de referencia en las mediciones; cualquier GPU con al menos 6-8 GiB libres de VRAM deberia poder alojar los pesos de 2 bpw, aunque no se han publicado pruebas en otras tarjetas.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090), aunque no hay mediciones publicadas en estas GPU.
- Opciones de despliegue: exclusivamente vLLM 0.33.0 con el plugin glq 0.8.40 o superior. No se probo con SGLang ni con la ruta Python del modelo base (`joint_schema_model.py`, `load_release_model`), que no esta incluida en este repositorio. No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 63-87 ms por evaluacion de estado de agente (9 estados secuenciales); 371 s para 1.500 peticiones con 8 en vuelo. Aproximadamente la mitad de velocidad que bf16 en la misma tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EvalSafe O*NET global | Licencia | Formato / despliegue |
|---|--:|--:|--:|---|---|
| clef-flash-GLQ 2 bpw (este repo) | 1,58 B | 16.384 | 0,8384 | Apache 2.0 | safetensors GLQ, vLLM |
| clef-flash-GLQ 4 bpw | 1,58 B | 16.384 | 0,8507 | Apache 2.0 | safetensors GLQ, vLLM |
| Cloudflare/clef-flash (bf16) | 1,58 B | 16.384 | 0,8526 | Apache 2.0 | safetensors bf16, vLLM |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (clasificacion estructurada multimodal) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision respecto a bf16: el global de EvalSafe O*NET baja de 0,8526 a 0,8384, con la mayor caida en preguntas de eleccion (0,7560 a 0,7371). El autor recomienda la variante de 4 bpw cuando la memoria lo permita, ya que puntua mejor en todos los tipos de pregunta.
- Velocidad reducida: aproximadamente la mitad de throughput que bf16 en la misma GPU (371 s frente a 165 s para 1.500 peticiones).
- Restriccion de opciones: cada pregunta admite como maximo 26 opciones; mas se rechaza con HTTP 400.
- Sin instrucciones globales: un campo `instructions` de nivel superior se rechaza con HTTP 400; las instrucciones deben ir por pregunta.
- Entradas de imagen y video no probadas con esta compilacion cuantizada, pese a que el pipeline declarado es image-text-to-text.
- Dependencia estricta de versiones: requiere glq 0.8.40 o superior (con el cambio de cnygaard/glq#212) y vLLM 0.33.0; con glq 0.8.39 el servidor falla al cargar.
- Unico runtime validado: vLLM. SGLang y la ruta Python del modelo base no se probaron con pesos GLQ.
- Idiomas soportados no documentados, por lo que el rendimiento multilingue es incierto.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser un modelo de clasificacion con salida cerrada, el riesgo se manifiesta como calibracion deficiente mas que como texto inventado.
- Uso comercial permitido por licencia Apache 2.0, sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/clef-flash-GLQ-trellis-3inst-2bpw
- Variante de 4 bpw: https://huggingface.co/xv0y5ncu/clef-flash-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Pull request del plugin glq: https://github.com/cnygaard/glq/pull/212
- Dataset de evaluacion: https://huggingface.co/datasets/typesafeAI/evalsafe-onet
- Paper de referencia (arxiv:2406.11235): https://arxiv.org/abs/2406.11235
