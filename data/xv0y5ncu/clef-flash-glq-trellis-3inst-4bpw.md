# xv0y5ncu/clef-flash-GLQ-trellis-3inst-4bpw

## Resumen

`xv0y5ncu/clef-flash-GLQ-trellis-3inst-4bpw` es una cuantizacion GLQ de 4 bits por peso (4.0 bpw) del modelo multimodal `Cloudflare/clef-flash`, un modelo de decision y clasificacion estructurada construido sobre Qwen3.5 y orientado a producir salidas tipadas (preguntas si/no, de eleccion multiple y de puntuacion) a partir de texto e imagen. Lo publica el usuario `xv0y5ncu` en Hugging Face bajo licencia Apache 2.0, con 2.702.987.506 parametros segun los metadatos del Hub y un tamano de repositorio de 14,1 GB, aunque el checkpoint cuantizado ocupa 5,66 GB en disco.

El modelo base pertenece a la familia Cloudflare/Jev SystemOne: un modelo de decision que responde preguntas estructuradas con distribuciones de probabilidad sobre las opciones permitidas, en lugar de generar texto libre. La cuantizacion GLQ combina un codebook con codificacion trellis (QTIP TCQ, variante `3inst`), una transformada de Hadamard aleatoria (RHT) y LDLQ, y decodifica los pesos al vuelo mediante un kernel CUDA fusionado, de modo que los pesos permanecen comprimidos en memoria.

Su relevancia practica es inmediata: reduce el peso en VRAM de 17,8 GiB en bf16 a 5,33 GiB con GLQ 4 bpw, con una perdida de calidad muy pequena en el benchmark EvalSafe O*NET (0,8507 frente a 0,8526 del bf16 en la media global de 1.500 preguntas), lo que permite desplegar el modelo en GPUs de menor capacidad manteniendo el protocolo de salida estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de 32 capas con mezcla de atencion completa y GatedDeltaNet (hibrida, segun la model card), mas torre de vision y cabecera conjunta de esquema (`joint_head`) |
| Parametros totales | 2.702.987.506 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el comando de despliegue con `--max-model-len 16384`) |
| Tipos de cuantizacion | GLQ trellis 4.0 bpw (TCQ `3inst` + RHT + LDLQ); pesos no cuantizados en bf16 (torre de vision, `in_proj_a`/`in_proj_b` de GatedDeltaNet, `joint_head`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria vLLM) |
| SQNR medio de pesos | 22,02 dB sobre 202 capas cuantizadas |
| Calibracion | 128 muestras x 2048 tokens (WikiText-2) |
| Tamano en disco | 5,66 GB; repositorio de 14,1 GB |
| Runtime probado | vLLM 0.33.0 con `glq>=0.8.40` |

## Arquitectura y entrenamiento

El modelo base `Cloudflare/clef-flash` es un transformer decoder de 32 capas que combina atencion completa con capas GatedDeltaNet (mecanismo de estado lineal con compuertas), junto con una torre de vision y una cabecera de esquema conjunta (`joint_head.safetensors`) que produce las respuestas tipadas. Una peculiaridad relevante: el `lm_head` no se usa como proyeccion densa, sino como consulta por filas para la cabecera de esquema conjunta, lo que permite cuantizarlo como tabla de busqueda codificada fila a fila (248.320 x 4096, 0,47 GiB en lugar de 1,89 GiB). Lo mismo se aplica a `embed_tokens`.

La cuantizacion GLQ, desarrollada por cnygaard (repositorio `glq`), aplica un codebook con codificacion trellis QTIP (variante `3inst`), una transformada de Hadamard aleatoria para repartir los valores atipicos y LDLQ para la asignacion de errores. A 4,0 bpw se usa la tasa nativa del trellis, sin apilado de residuales, con una unica pasada de decodificacion en un kernel CUDA fusionado. Se cuantizan las 200 proyecciones lineales de las 32 capas del decoder de texto (q/k/v/o de atencion completa, `in_proj_qkv`, `in_proj_z` y `out_proj` de GatedDeltaNet, y los MLP) y las tablas de embeddings y `lm_head`.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF o DPO); los tags indican `post-train` y `qwen3.5` como origen de la arquitectura. El unico detalle de calibracion es el citado: 128 muestras de 2048 tokens de WikiText-2.

## Capacidades

- Respuesta a preguntas estructuradas con distribuciones de probabilidad tipadas: preguntas `noul` (si/no), `choice` (eleccion multiple, hasta 26 opciones) y `score` (puntuacion con valor esperado).
- Entrada multimodal de imagen y texto segun el pipeline `image-text-to-text`, aunque la model card indica que las entradas de imagen y video no se probaron con esta variante cuantizada.
- Modelo de decision: emite probabilidades calibradas sobre opciones, no texto libre, por lo que no es adecuado para generacion abierta.
- Puntuacion de estados de agente de codigo (se menciona la puntuacion de 9 estados en las pruebas de velocidad).
- Conversacion y modo multi-turno (`conversational`), con ventana de 16.384 tokens en el despliegue recomendado.
- Integracion con el endpoint `/v1/systemone` de vLLM para peticiones Jev/SystemOne.
- No se documenta soporte de tool calling, modo de razonamiento extendido ni audio en la informacion disponible.

## Casos de uso

- Moderacion y triaje de mensajes: clasificar con una distribucion de probabilidad si un mensaje expresa urgencia, toxicidad o intencion de compra, integrando la salida en una cola de soporte; el formato `noul` da una probabilidad interpretable en lugar de una respuesta de texto.
- Enrutamiento de tickets de soporte: preguntas `choice` con hasta 26 opciones permiten mapear un ticket a una categoria con probabilidades, y el limite de opciones documentado acota el diseno del esquema.
- Evaluacion de calidad de conversaciones de agentes: puntuar con preguntas `score` el grado de resolucion o la calidad de respuesta en sistemas de evaluacion automatica (el autor lo proba con estados de agente de codigo).
- Extraccion de etiquetas en pipelines documentales que combinen imagen y texto (facturas, formularios escaneados) cuando no se requiere generacion abierta sino una etiqueta probabilistica; la torre de vision queda en bf16 para preservar la calidad.
- Decisiones de negocio con incertidumbre: usar las probabilidades de salida y, en preguntas `score`, el valor esperado, para umbrales de aprobacion o revision humana.
- Despliegue en GPU compartida o de gama media: con 5,33 GiB de pesos en VRAM, el modelo cabe junto a otros servicios en una sola tarjeta; los 371 s para 1.500 preguntas con 8 en vuelo dan un orden de magnitud de 4 preguntas por segundo.
- Ablacion de cuantizacion: comparar este 4 bpw con el build 2 bpw del mismo autor para decidir el compromiso memoria/calidad en la misma instalacion de vLLM.

## Benchmarks y rendimiento

Resultados publicados por el autor en EvalSafe O*NET (1.500 preguntas), comparando bf16, GLQ 4 bpw y GLQ 2 bpw:

| Benchmark | Metrica | Preguntas | bf16 | GLQ 4 bpw (este repo) | GLQ 2 bpw |
|---|---|---|--:|--:|--:|
| EvalSafe O*NET, global | media de las 3 medias por tipo | 1.500 | 0,8526 | 0,8507 | 0,8384 |
| Preguntas si/no | 1 - JSD | 810 | 0,9208 | 0,9187 | 0,9073 |
| Preguntas score | acuerdo de score | 480 | 0,8810 | 0,8799 | 0,8709 |
| Preguntas choice | 1 - JSD | 210 | 0,7560 | 0,7534 | 0,7371 |
| Global sin las 13 preguntas rechazadas | media de las 3 medias por tipo | 1.487 | 0,8692 | 0,8672 | 0,8547 |

Mediciones de recursos y velocidad en una RTX PRO 6000 (96 GB) con vLLM 0.33.0:

| Metrica | bf16 `Cloudflare/clef-flash` | GLQ 4 bpw | GLQ 2 bpw |
|---|--:|--:|--:|
| Pesos en VRAM (`Model loading took`) | 17,8 GiB | 5,33 GiB | 3,23 GiB |
| Una calificacion de estado de agente de codigo, 9 estados, peticiones secuenciales | 23-38 ms | 62-86 ms | 63-87 ms |
| Las 1.500 preguntas de EvalSafe, una por peticion, 8 en vuelo | 165 s | 371 s | 371 s |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos: 5,33 GiB en GLQ 4 bpw (3,23 GiB en el build 2 bpw), frente a 17,8 GiB en bf16. Hay que sumar la cache KV que vLLM asigna con `--gpu-memory-utilization`.
- GPU empleada en las pruebas: una NVIDIA RTX PRO 6000 de 96 GB. No se publican mediciones en placas mas pequenas.
- Cabe en GPU de consumo por memoria de pesos (5,33 GiB), pero no hay datos de compatibilidad ni rendimiento en RTX 4090, 3090 u otras; el kernel CUDA fusionado de GLQ solo se ha probado en el entorno descrito.
- Despliegue probado unicamente con vLLM 0.33.0 y `glq>=0.8.40`. Con glq 0.8.39 el servidor falla al cargar ("There is no module or parameter named 'embed_tokens.SV'"). No se probo con SGLang, llama.cpp, Ollama ni TGI; el camino Python del modelo base (`joint_schema_model.py`, `load_release_model`) no se incluye en este repositorio.
- Instalacion: `pip install 'glq[vllm]>=0.8.40' 'vllm==0.33.0'` en el mismo comando para que ambas resuelvan una unica version de torch.
- Latencia: 62-86 ms por calificacion de un estado de agente de codigo (9 estados secuenciales) y 371 s para 1.500 preguntas con 8 peticiones simultaneas, aproximadamente el doble de lento que bf16 en esa tarjeta.
- Servicio: `vllm serve xv0y5ncu/clef-flash-GLQ-trellis-3inst-4bpw --quantization glq --dtype bfloat16 --max-model-len 16384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en EvalSafe O*NET | Pesos en VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `xv0y5ncu/clef-flash-GLQ-trellis-3inst-4bpw` | 2,70 mil millones | 16.384 | 0,8507 | 5,33 GiB | Apache 2.0 | Hugging Face (59 descargas) |
| `Cloudflare/clef-flash` (bf16) | 2,70 mil millones | 16.384 (usado) | 0,8526 | 17,8 GiB | Apache 2.0 | Hugging Face |
| `xv0y5ncu/clef-flash-GLQ-trellis-3inst-2bpw` | 2,70 mil millones | 16.384 (usado) | 0,8384 | 3,23 GiB | Apache 2.0 | Hugging Face |

No es posible comparar con modelos de decision de otros fabricantes (por ejemplo, clasificadores tipo DeBERTa o encoders especializados) porque la informacion disponible solo cubre la familia clef-flash.

## Limitaciones y advertencias

- El modelo no genera texto libre: emite distribuciones sobre un esquema de preguntas; no sirve para tareas generativas ni de chat abierto.
- Limite de 26 opciones por pregunta; con mas opciones vLLM devuelve HTTP 400.
- No admite un campo `instructions` de nivel superior (HTTP 400, "this model reads a fixed prompt"): las instrucciones deben ir en cada pregunta.
- Las entradas de imagen y video no se probaron con esta variante cuantizada, aunque el pipeline las declare.
- Solo se probo con vLLM 0.33.0 y glq 0.8.40 o superior; otras versiones o runtimes fallan al cargar o no estan verificados.
- La cuantizacion introduce una perdida pequena pero real de calidad (0,0019 en la metrica global de EvalSafe O*NET) y reduce el rendimiento a aproximadamente la mitad frente a bf16 en la tarjeta medida.
- No se documentan sesgos, comportamiento multilingue ni idiomas soportados; el benchmark publicado es de un unico conjunto (O*NET, en ingles) y no permite extrapolar a otros dominios.
- Riesgo de calibracion erronea fuera de la distribucion: las probabilidades deben validarse en el dominio de aplicacion antes de usarse como umbrales automaticos.
- La licencia del modelo base y de esta cuantizacion es Apache 2.0, sin restricciones comerciales conocidas.
- Al compartir GPU, hay que reducir `--gpu-memory-utilization` porque vLLM llena el resto con cache KV.
- Repositorio con 0 likes y 59 descargas en el momento de la consulta; es un artefacto de terceros no oficial de Cloudflare.

## Enlaces

- Modelo: https://huggingface.co/xv0y5ncu/clef-flash-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Build GLQ 2 bpw: https://huggingface.co/xv0y5ncu/clef-flash-GLQ-trellis-3inst-2bpw
- Repositorio GLQ: https://github.com/cnygaard/glq
- Pull request con el cambio de plugin para `embed_tokens`: https://github.com/cnygaard/glq/pull/212
- Paper referenciado en los tags: arxiv:2406.11235 (https://arxiv.org/abs/2406.11235)
