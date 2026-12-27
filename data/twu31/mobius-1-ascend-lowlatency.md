# Twu31/MOBIUS-1-Ascend-LowLatency

## Resumen

MOBIUS-1 Ascend Low Latency es un checkpoint cuantizado del modelo de decision MOBIUS-1 (vllm-sr/mobius-1), publicado por el usuario Twu31. Se trata de una version mixta W8A8 + BF16 optimizada para ejecucion en aceleradores Ascend 910B2 mediante torch-npu, orientada a tareas de multiple-choice y toma de decisiones sobre un mismo escenario (hasta ocho preguntas simultaneas con probabilidades por opcion).

El modelo conserva los 52 bloques del decoder original y aplica cuantizacion INT8 dinamica a 312 proyecciones, manteniendo 104 proyecciones de salida de atencion y de down de feed-forward en BF16, con lectura final en FP32. Frente al checkpoint oficial INT4 reduce la latencia mediana de una peticion de cuatro preguntas de 216,13 ms a 167,76 ms (22,38% menos) a cambio de consumir 41,37 GiB de memoria pico frente a 21,07 GiB.

Es relevante para equipos que despliegan servicios de decision en hardware Ascend y necesitan minimizar latencia sin salir del ecosistema Apache-2.0. El checkpoint es solo texto (excluye la torre de vision) e incluye un runner Python propio; la compatibilidad con un servidor vLLM estandar no ha sido probada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (tag muse_glimmer, codigo personalizado, 52 bloques decoder) |
| Parametros totales | 26.512.478.720 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (limite operativo documentado: 1.536 tokens empaquetados por peticion) |
| Tipos de cuantizacion | W8A8 + BF16 mixta: pesos INT8 simetricos por canal de salida con escalas BF16, activaciones INT8 dinamicas por token, proyecciones de atencion output y FFN down en BF16, lectura final en FP32 |
| Idiomas soportados | no disponible (se menciona un test sintetico en chino, sin lista oficial de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 36,2 GB, con shard index) |

## Arquitectura y entrenamiento

El modelo deriva de vllm-sr/mobius-1, un modelo de decision para tareas de multiple-choice con capacidad de responder hasta ocho preguntas sobre un mismo estado textual o JSON, devolviendo la opcion elegida y una distribucion de probabilidad sobre todas las alternativas. La arquitectura es un transformer decoder con 52 bloques; el checkpoint cuantizado mantiene todos ellos.

El proceso de conversion, documentado en `export.py` y verificable con `verify.py`, aplica cuantizacion simetrica por canal de salida a los pesos INT8 con escalas BF16, cuantiza las activaciones de forma dinamica por token y mantiene en BF16 las proyecciones de salida de atencion y las proyecciones down del feed-forward. La lectura final opera en FP32. Se comprueban 938 tensores del decoder y la lectura FP32 contra el recibo de conversion, y la recarga del checkpoint reprodujo los 747 vectores de probabilidad de 495 peticiones.

No se documentan en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La model card indica que el checkpoint original y la convencion de entrada proceden de vllm-sr/mobius-1 bajo Apache-2.0.

## Capacidades

- Clasificacion y decision de tipo multiple-choice: hasta ocho preguntas por peticion con 2 a 9 opciones cada una.
- Salida de probabilidades calibradas por opcion, en el orden original de las alternativas.
- Procesamiento de estado en texto plano o en JSON estructurado.
- Razonamiento sobre escenarios compartidos: varias preguntas comparten el mismo prefijo y se resuelven en una sola inferencia.
- Modo de ejecucion con kernels fusionados (`--fused`): grouped-query attention, SwiGLU y RMSNorm en el NPU.
- Inferencia solo texto: no incluye torre de vision.
- No se documenta soporte de tool calling, agentes, modo thinking, audio ni otras capacidades multimodales.

## Casos de uso

- Atencion al cliente automatizada: el modelo responde varias preguntas sobre el mismo estado del caso (por ejemplo, horarios, politicas y disponibilidad de dos sedes) en una unica peticion de hasta 1.536 tokens y ocho preguntas, con probabilidades por opcion para enrutar o escalar.
- Enrutamiento de tickets: clasificar cada incidencia en una de varias categorias con 2 a 9 opciones y usar la probabilidad maxima como umbral de confianza para derivar a revision humana.
- Validacion de formularios y politicas: dado un estado en JSON, seleccionar entre opciones de cumplimiento normativo y devolver la distribucion para auditar casos ambiguos.
- Sistemas de decision de baja latencia en Ascend: servicios desplegados sobre Ascend 910B2 con requisitos de latencia estrictos pueden usar el checkpoint para lotes de cuatro u ocho preguntas con 167,76 ms y 192,07 ms de mediana respectivamente.
- Toma de decisiones en entornos de simulacion o juegos: evaluar elecciones discretas sobre un estado estructurado de forma repetida, donde el modo de inferencia con kernels fusionados reduce el sobrecoste por peticion.
- Filtrado y moderacion: seleccionar la categoria de respuesta mas probable entre un conjunto cerrado de etiquetas y usar las probabilidades para establecer umbrales de revision.
- Analisis de encuestas o cuestionarios: procesar conjuntos de preguntas sobre un mismo texto de contexto (investigacion, evaluacion de calidad) en una sola peticion para amortizar la codificacion del prefijo.
- Evaluacion comparativa de precision en pipelines internos: el checkpoint es verificable reproduciblemente mediante `export.py` y `verify.py`, lo que facilita validar la conversion en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

| Variante | 1 pregunta | 4 preguntas | 8 preguntas | Memoria pico (GiB) | Decision Bench | Test sintetico en chino |
|---|---:|---:|---:|---:|---:|---:|
| BF16 original | 168,86 ms | 216,99 ms | 226,87 ms | 54,82 | 394/427 | 727/768 |
| INT4 oficial | 163,96 ms | 216,13 ms | 237,29 ms | 21,07 | 394/427 | 711/768 |
| W8A8 + BF16 mixto | 149,35 ms | 167,76 ms | 192,07 ms | 41,37 | 394/427 | 716/768 |
| Reduccion vs INT4 | 8,91% | 22,38% | 19,05% | — | — | — |

Las mediciones se realizaron en una Ascend 910B2 de 64 GiB con 16 repeticiones cronometradas tras warm-up, operaciones fusionadas identicas en las tres variantes y peticiones de 645, 805 y 1.023 tokens empaquetados para 1, 4 y 8 preguntas. El tiempo cubre la ejecucion del modelo desde las entradas preparadas en dispositivo hasta la lectura de la eleccion y la sincronizacion, excluyendo carga, tokenizacion y transporte de red. La model card advierte que estas dos muestras no establecen paridad general de precision.

## Requisitos de hardware

- Memoria pico medida en inferencia: 41,37 GiB en Ascend 910B2 de 64 GiB, incluyendo la carga del modelo (20,30 GiB mas que el checkpoint INT4 oficial).
- Acelerador de referencia: Ascend 910B2 de 64 GiB con PyTorch 2.10.0, torch-npu 2.10.0.post7 y Transformers 5.19.0 con soporte MuseGlimmer.
- No se documenta ejecucion en GPU NVIDIA ni en GPU de consumo (RTX 4090 y similares); los 41,37 GiB observados exceden la VRAM de cualquier GPU de consumo actual.
- Despliegue: runner Python propio (`decide.py`) con rutas por defecto y `--fused`; un solo worker por modelo. La compatibilidad con vLLM estandar no ha sido probada.
- Latencia medida: 149,35 ms para una pregunta, 167,76 ms para cuatro y 192,07 ms para ocho, con peticiones de 645, 805 y 1.023 tokens empaquetados.
- Throughput estimado: no disponible.
- Verificacion en CPU: `python verify.py .` comprueba el indice de shards, 938 tensores del decoder y la lectura FP32 sin requerir el NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto operativo | Rendimiento observado | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MOBIUS-1 Ascend Low Latency (este) | 26,5B | 1.536 tokens empaquetados, 1-8 preguntas | 167,76 ms a 4 preguntas; 394/427 Decision Bench | 41,37 GiB | Apache-2.0 | Hugging Face |
| vllm-sr/mobius-1 (BF16) | no detallado | misma convencion de entrada | 216,99 ms a 4 preguntas; 394/427 Decision Bench | 54,82 GiB | Apache-2.0 | Hugging Face |
| vllm-sr/mobius-1-INT4 | no detallado | misma convencion de entrada | 216,13 ms a 4 preguntas; 394/427 Decision Bench | 21,07 GiB | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos alternativos de otra familia sobre el mismo benchmark en la informacion proporcionada.

## Limitaciones y advertencias

- La precision general no esta establecida: las diferencias en el test sintetico en chino (716/768 frente a 711/768 de INT4 y 727/768 de BF16) proceden de muestras pequenas.
- El limite operativo es de 1 a 8 preguntas, 2 a 9 opciones por pregunta y 1.536 tokens empaquetados; superar estos limites no esta soportado segun la documentacion.
- Debe evitarse incluir delimitadores de chat reservados en la entrada.
- Es un checkpoint solo texto con cargador dedicado: excluye la torre de vision del modelo base.
- Compatibilidad con vLLM estandar no probada; el uso previsto es el runner Python incluido.
- Consumo de memoria elevado (41,37 GiB): si la memoria es la restriccion principal, el checkpoint INT4 oficial es la alternativa.
- Se recomienda un unico worker por modelo; el comportamiento con concurrencia no esta documentado.
- No se documentan sesgos, idiomas soportados ni evaluaciones de alucinacion. Al ser un modelo de seleccion sobre opciones cerradas, el riesgo se traslada a elecciones incorrectas con alta probabilidad percibida.
- La licencia Apache-2.0 permite uso comercial, pero las modificaciones deben reflejarse segun el archivo NOTICE incluido.
- La informacion procede de una publicacion con 0 descargas y 0 likes, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/MOBIUS-1-Ascend-LowLatency
- Modelo base: https://huggingface.co/vllm-sr/mobius-1
- Checkpoint INT4 oficial: https://huggingface.co/vllm-sr/mobius-1-INT4
- Decision Bench (commit referenciado): https://github.com/atlan-oss/decision-bench/tree/92b8113e2c45cd8a63f6a9b014f357945930702a
- Archivos incluidos en el repositorio: `example.json`, `export.py`, `verify.py`, `evaluation.json`, `source.json`, `NOTICE`
