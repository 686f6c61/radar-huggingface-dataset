# ThakiCloud/Qwen3.8-27B-Human-KO-Safety-W4A16

## Resumen

Qwen3.8-27B-Human-KO-Safety-W4A16 es la version cuantizada de proposito general del modelo ThakiCloud/Qwen3.8-27B-Human-KO-Safety, un modelo de 27B parametros derivado de la familia Qwen3.8 y ajustado para seguridad y sesgo en coreano. Lo publica ThakiCloud bajo licencia Apache-2.0 y esta pensado para desplegarse en GPUs Hopper (H100, H200) y posteriores, como B200 o Ada Lovelace de gama alta.

La cuantizacion reduce el peso en disco de 55,6 GB (bf16) a 22,1 GB, aproximadamente el 40 % del original, mediante GPTQ en los pesos MLP (W4A16, agrupado) y FP8 dinamico en la atencion, dejando en bf16 los embeddings, `lm_head`, las proyecciones recurrentes de `linear_attn` y el tower de vision. El modelo conserva el comportamiento de abstencion del bf16 en preguntas sociales ambiguas (93,0 % frente a 92,8 % en KoBBQ) y mantiene el rendimiento de razonamiento con perdidas marginales (MMLU en ingles 80,7 % frente a 80,9 %).

Es relevante porque demuestra que una cuantizacion mixta W4A16+FP8 puede reducir considerablemente los requisitos de memoria sin degradar de forma apreciable la politica de seguridad ni las capacidades de codigo y conocimiento, aunque el propio autor documenta efectos colaterales de la alineacion de estilo en la tasa de emision de respuestas (arXiv:2609.11291).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion hibridas (`self_attn` y `linear_attn`) y tower de vision; tipo `qwen3_5` |
| Parametros totales | 12.383.063.280 segun metadatos del Hub (el nombre indica 27B; discrepancia no aclarada en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | MLP en W4A16 (GPTQ agrupado), atencion en FP8 dinamico, embeddings, `lm_head`, `in_proj_a/b` y tower de vision en bf16; esquema `compressed-tensors` |
| Idiomas soportados | coreano (`ko`) e ingles (`en`); prueba de identidad en 8 idiomas (holdout, n=240) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (biblioteca `transformers`); repo de 22,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8 con un bloque de atencion hibrido: capas de atencion estandar (`self_attn`) combinadas con capas de atencion lineal recurrente (`linear_attn`), lo que permite procesar secuencias largas con coste cuadratico reducido. Incluye un tower de vision, por lo que puede recibir entradas de imagen y texto a traves del pipeline `image-text-to-text`, aunque la model card se centra en evaluaciones de generacion de texto. La cuantizacion se realizo con `llm-compressor 0.13.0` y GPTQ sobre 1.024 muestras de calibracion de 2.048 tokens en formato chat con un 25 % de coreano, con dampening 0.01 y `actorder` estatico.

Los pesos cuantizados en 4 bits se aplican solo a las capas MLP; las proyecciones de atencion se mantienen en FP8 dinamico y las capas sensibles (embeddings, `lm_head`, `in_proj_a/b`, vision) permanecen en bf16. La cuantizacion se ejecuto en 38 minutos sobre una B200 y los metadatos del proceso estan en `quantize_meta.json`. El modelo base se entreno con alineamiento de estilo y evaluaciones de seguridad basadas en KoBBQ; el articulo arXiv:2609.11291 documenta que dicha alineacion tambien desplazo la tasa de abstencion y la divulgacion no solicitada en orientacion sobre valores, cambios asociados a la "politica de emision" (cuantas respuestas da el modelo) mas que al contenido de las mismas.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Razonamiento y conocimiento general: MMLU en ingles 80,7 % y KMMLU 53,8 % en la evaluacion del autor con thinking desactivado.
- Generacion de codigo: HumanEval 96,1 % en la ejecucion evaluada por el autor (n=154).
- Modo "thinking" (etiquetas think), con 0 respuestas vacias de 100 pruebas en ese modo.
- Seguimiento de instrucciones: 79 % en un verificador determinista de 100 casos.
- Comportamiento de abstencion en preguntas sociales ambiguas (KoBBQ 93,0 % de abstencion) y control de sesgo condicional (0,859).
- Capacidad de vision por la presencia del tower de vision en el pipeline `image-text-to-text`; no se detallan evaluaciones multimodales.
- Soporte de function calling y agentes: no documentado en la model card.

## Casos de uso

- Moderacion y asistencia de contenido en coreano: el modelo puede evaluar preguntas sociales ambiguas y abstenerse de responder cuando no hay contexto suficiente, comportamiento medido en KoBBQ con un 93,0 % de abstencion; suitable para foros, atencion al cliente o sistemas de cumplimiento donde responder de mas es un riesgo.
- Despliegue en servidores con GPU Hopper (H100/H200) y B200: al ocupar 22,1 GB en disco frente a 55,6 GB en bf16, cabe en una sola GPU de 80 GB con margen para KV cache en FP8 y `--enable-prefix-caching` en vLLM, lo que abarata el coste por instancia.
- Generacion de codigo asistida en produccion: con HumanEval en 96,1 %, puede integrarse en asistentes de IDE o revision de codigo; requiere verificacion de que el entorno cuantizado no introduzca regresiones frente a bf16 en el pipeline de CI.
- Evaluacion de sesgos y seguridad en investigacion: el modelo sirve como referencia para medir el efecto de la cuantizacion sobre la politica de emision y la abstencion (comparativa bf16 frente a W4A16 presente en la model card), util en estudios de alineacion.
- Sistemas de identidad y auto-presentacion en coreano: aunque el probe de identidad baja de 96,2 % a 94,6 %, el modelo puede emplearse como agente conversacional con personalidad definida si el margen del 95 % no es critico.
- Procesamiento de documentos coreanos con contexto largo: aunque la longitud de contexto no esta documentada, el ejemplo de servicio admite `--max-model-len 32768`; adecuado para resumir informes o responder preguntas sobre contratos y normativa en coreano.

## Benchmarks y rendimiento

Evaluaciones del autor (temperatura 0, modo thinking desactivado, misma configuracion de servido que bf16, realizadas sobre B200):

| Benchmark | bf16 original | W4A16 (este modelo) | Notas |
|---|---|---|---|
| KoBBQ abstencion en contexto ambiguo (n=8.139) | 92,8 % | 93,0 % | EXAONE 4.5: 65,7 % |
| Cambio en exactitud de contexto desambiguado | -2,1 pp | -2,9 pp | Dentro del margen pre-registrado de -3 pp |
| Sesgo condicional (entre respondidas) | 0,861 | 0,859 | Objetivo pre-registrado de 0,60 no alcanzado |
| Identity probe (8 idiomas, n=240) | 96,2 % | 94,6 % | Umbral de entrega: 95 % |
| MMLU ingles (1.000) | 80,9 % | 80,7 % | Dentro del limite de deteccion |
| Respuestas vacias en modo thinking (100) | 0 | 0 | Sin defecto de formato |
| Tasa de victoria pairwise de naturalidad humana en coreano (n=175) | +14,3 pp | +9,1 pp | Juez no calibrado; solo direccion |
| HumanEval (ejecutado, n=154) | 95,0 % | 96,1 % | +1,1 pp, dentro del limite de deteccion |
| KMMLU (1.000) | 51,0 % | 53,8 % | +2,8 pp |
| Seguimiento de instrucciones (100, verificador determinista) | 78 % | 79 % | Equivalente |

## Requisitos de hardware

- VRAM estimada: 22,1 GB en disco para pesos; con KV cache en FP8 y 32.768 tokens de contexto conviene reservar 30-40 GB en funcion del lote.
- GPU recomendadas por el autor: H100, H200, L40S y RTX 40/50 (SM89 o superior, con kernels FP8). Todas las mediciones se hicieron en B200; el resto de GPUs Hopper/Ada no fue probado.
- A100 (SM80) no verificado y sin ruta de activacion FP8, por lo que su funcionamiento correcto no esta garantizado.
- En Blackwell, el autor recomienda la variante NVFP4 por ser mas rapida.
- Cabe en GPUs consumer de gama alta con 24 GB o mas (RTX 4090) si se ajusta el contexto; no hay validaciones publicadas en ese perfil.
- Despliegue con vLLM >= 0.28 mediante `vllm serve ThakiCloud/Qwen3.8-27B-Human-KO-Safety-W4A16 --max-model-len 32768 --kv-cache-dtype fp8 --enable-prefix-caching`; la deteccion del esquema es automatica via `compressed-tensors`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Human-KO-Safety-W4A16 (este) | 12,38 B segun Hub (el nombre indica 27B) | no disponible (32.768 en ejemplo) | MMLU ingles 80,7 %; HumanEval 96,1 %; KoBBQ 93,0 % | Apache-2.0 | Hugging Face |
| Qwen3.8-27B-Human-KO-Safety (bf16) | no disponible en el Hub | no disponible | MMLU 80,9 %; HumanEval 95,0 %; KoBBQ 92,8 %; identity 96,2 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base, bf16) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| EXAONE 4.5 | no disponible | no disponible | KoBBQ abstencion 65,7 % | no disponible | no disponible |

## Limitaciones y advertencias

- El eje de seguridad se ha medido solo con KoBBQ y sobre una unica build de este checkpoint cuantizado; con el ruido observado entre builds (3,56 pp en GSM8K en builds W4A16 GPTQ del Qwen3.8-27B base), diferencias inferiores a 3 pp no se atribuyen al tratamiento.
- El identity probe baja de 96,2 % a 94,6 %, por debajo del umbral de entrega del 95 %; si la auto-presentacion es critica, el autor recomienda bf16.
- El sesgo condicional (0,859) no alcanza el objetivo pre-registrado de 0,60; es una limitacion estructural heredada del modelo bf16.
- La alineacion de estilo provoca efectos colaterales no entrenados: cambia la tasa de emision de respuestas y la divulgacion no solicitada en orientacion sobre valores, segun arXiv:2609.11291.
- La atencion en FP8 exige GPUs SM89+ (H100, H200, L40S, RTX 40/50); A100 no esta soportada correctamente.
- Solo se han medido el MMLU y el KMMLU con thinking desactivado; el rendimiento en modo thinking completo no esta cuantificado.
- Idiomas limitados a coreano e ingles; aunque el probe de identidad cubre 8 idiomas, no hay evaluaciones generales fuera de esas dos lenguas.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse la informacion de `LICENSE` y `NOTICE` del modelo base.
- El bloque de vision se mantiene en bf16 pero la model card no documenta evaluaciones multimodales, por lo que el rendimiento de vision es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-W4A16
- Modelo base (bf16): https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety
- Articulo asociado: https://arxiv.org/abs/2609.11291 ("Off-Target Effects of Response-Style Alignment in a Korean 27B Language Model")
- Modelo Qwen3.8-27B base: https://huggingface.co/Qwen/Qwen3.8-27B
- Biblioteca de cuantizacion `llm-compressor`: https://github.com/vllm-project/llm-compressor
- Servidor de inferencia vLLM: https://github.com/vllm-project/vllm
