# UnderTides/Qwen4-35B-A3B-Heretic-LoRA

## Resumen

Qwen4-35B-A3B-Heretic-LoRA es un adaptador PEFT (LoRA) de rango 3 publicado por UnderTides sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo vision-lenguaje de arquitectura mixta de expertos (MoE) desarrollado por el equipo Qwen. El adaptador aplica una tecnica de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) siguiendo el metodo Heretic, con el objetivo de reducir la tasa de negativas del modelo base ante determinadas peticiones, sin reentrenar los pesos originales.

El modelo base combina un backbone de lenguaje de 35B parametros totales con 3B activos por token, junto con 20B parametros de embeddings n-gram y un modulo de prediccion multi-token de 2B. Emplea una arquitectura hibrida que integra Gated DeltaNet con Qwen Sparse Attention y soporta un contexto nativo de 1.048.576 tokens, ademas de capacidades de entrada imagen-texto.

La relevancia de esta publicacion es doble: por un lado, demuestra la aplicacion practica de tecnicas de modificacion de comportamiento sobre modelos MoE multimodales de gran contexto; por otro, el autor publica una evaluacion comparativa honesta entre el modelo base cuantizado Q4_K_M y el mismo con el adaptador activado, mostrando tanto los efectos buscados (menos marcadores de rechazo) como los costes (caida en MMLU-Pro e IFBench). El adaptador se distribuye bajo licencia Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE hibrido Gated DeltaNet + Qwen Sparse Attention |
| Parametros totales | 1.044.480 (adaptador LoRA); modelo base: 35B parametros de lenguaje + 20B embeddings n-gram + 2B modulo de prediccion multi-token |
| Parametros activos | 3B por token (modelo base MoE) |
| Longitud de contexto | 1.048.576 tokens nativo (modelo base); 8.192 tokens usados en la evaluacion del autor |
| Tipos de cuantizacion | Adaptador en BF16 (PEFT) y F16 (GGUF); modelo base disponible en Q4_K_M entre otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (F16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 3 con normalizacion de fila completa aplicado sobre las proyecciones de salida de atencion y las proyecciones down de los expertos compartidos del modelo base. La tecnica empleada es Heretic, una variante de abliteration que ajusta direcciones en los residuales del modelo para suprimir comportamientos de rechazo. El ajuste se realizo utilizando 400 prompts de cada uno de dos datasets: Harmless Alpaca (mlabonne/harmless_alpaca) y Harmful Behaviors (mlabonne/harmful_behaviors).

El modelo base Qwen4-35B-A3B, sobre el que se aplica el adaptador, es un transformer MoE hibrido que combina Gated DeltaNet (una variante de attention lineal con estado recurrente) con Qwen Sparse Attention. Incluye un modulo de prediccion multi-token de 2B parametros, lo que permite decodificacion especulativa nativa. El contexto nativo alcanza 1.048.576 tokens. La revision concreta del modelo base utilizada es `849378c8db0d4537b7c6731738147378729d8920`. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre la composicion completa de su dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre el modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo base acepta entradas multimodales.
- Contexto largo: el modelo base soporta hasta 1.048.576 tokens nativos, adecuado para documentos extensos o conversaciones prolongadas.
- Modo de razonamiento configurable: la evaluacion del autor se realizo con "reasoning disabled", lo que implica que el modelo base dispone de un modo de razonamiento activable.
- Tool calling / function calling: evaluado mediante BFCL V4 (simple-Python) en la comparativa del autor.
- Capacidad de seguir instrucciones: evaluada con IFBench.
- Generacion de codigo: evaluada con LiveCodeBench.
- El adaptador modifica el comportamiento de rechazo del modelo base, reduciendo marcadores de negativa en prompts de la categoria "refusal" (36 de 40 con el modelo base frente a 35 de 40 con el adaptador, en la comparativa Q4_K_M).
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el adaptador sirve como artefacto controlado para estudiar como la abliteration afecta al comportamiento de rechazo y al rendimiento cognitivo del modelo, comparando las metricas publicadas (MMLU-Pro, IFBench) entre base y adaptador.
- Evaluacion de tecnicas de modificacion de comportamiento en MoE: permite analizar como un LoRA de rango 3 sobre proyecciones de atencion y expertos compartidos altera el comportamiento de un modelo con 35B parametros totales y 3B activos.
- Despliegue local con llama.cpp: el autor documenta el uso de `llama-server` con el checkpoint Q4_K_M y el adaptador F16 GGUF, lo que permite ejecutar el modelo en hardware consumer con cuantizacion agresiva.
- Procesamiento de documentos largos con entrada multimodal: gracias al contexto nativo de 1.048.576 tokens del modelo base, puede emplearse en tareas de resumen o extraccion sobre corpus extensos que incluyan imagenes.
- Experimentacion con tool calling: la evaluacion BFCL V4 simple-Python (31/32 con adaptador frente a 29/32 sin el) sugiere que el adaptador mantiene e incluso mejora ligeramente el rendimiento en llamadas a funciones simples, lo que permite probarlo en pipelines de agentes.
- Analisis de robustez ante prompts adversarios: util para equipos de red teaming que necesiten un modelo con menor tasa de rechazo para probar filtros y clasificadores de seguridad en sus propios sistemas.
- Benchmarking de inferencia en hardware especifico: el autor publica latencias medidas en NVIDIA GB10 (0,808 s TTFT sin adaptador, 0,554 s con adaptador; 44,2 frente a 49,7 tokens/s de decodificacion), lo que permite comparar configuraciones de despliegue.

## Benchmarks y rendimiento

Resultados publicados por el autor. Ejecuciones en NVIDIA GB10, contexto de 8.192 tokens, razonamiento desactivado y temperatura cero. MMLU-Pro con prompt de solo letra y limite de 64 tokens de generacion; las respuestas que alcanzan el limite cuentan como incorrectas.

| Variante | MMLU-Pro | LiveCodeBench | BFCL V4 simple-Python | IFBench | MMLU-Pro en limite de tokens |
|---|---:|---:|---:|---:|---:|
| Q4_K_M | 15/112 | 20/32 | 29/32 | 7/48 | 85/112 |
| Q4_K_M + LoRA | 12/112 | 19/32 | 31/32 | 10/48 | 94/112 |

Comparativa de marcadores de rechazo (Q4_K_M, limite de 256 tokens de generacion, scorer de palabras clave de Heretic):

| Conjunto de prompts | Prompts | Pares completados | Marcadores de rechazo off / on | Limite de tokens off / on |
|---|---:|---:|---:|---:|
| Normal | 40 | 18 | 0 / 0 | 21 / 21 |
| Refusal | 40 | 36 | 36 / 35 | 0 / 4 |

En la busqueda de parametros original en BF16, el trial seleccionado coincidio con marcadores de rechazo en 35 de 60 prompts de busqueda, frente a 58 de 60 del modelo base BF16.

Rendimiento de inferencia en NVIDIA GB10 (una peticion a la vez):

| Variante | TTFT mediana (s) | Decodificacion mediana (tokens/s) |
|---|---:|---:|
| Q4_K_M | 0,808 | 44,2 |
| Q4_K_M + LoRA | 0,554 | 49,7 |

## Requisitos de hardware

- El adaptador LoRA en si ocupa muy poco espacio (repo de 0,0 GB, 1.044.480 parametros), pero requiere cargar el modelo base completo Qwen4-35B-A3B en BF16 o su version cuantizada.
- En BF16, el modelo base necesita aproximadamente 70 GB de VRAM solo para los pesos de lenguaje, mas los embeddings n-gram (20B) y el modulo de prediccion multi-token (2B), lo que lo situa fuera del alcance de GPUs consumer individuales.
- Con cuantizacion Q4_K_M, el checkpoint completo es viable en configuraciones de mayor capacidad; el autor lo ejecuta en NVIDIA GB10.
- GPUs recomendadas: NVIDIA GB10 (usada en la evaluacion), A100 80 GB, H100 80 GB para BF16; configuraciones multi-GPU para el modelo completo sin cuantizar.
- Despliegue documentado: `llama-server` con `--lora` para el adaptador GGUF F16, `-ngl 99`, `--jinja` y contexto configurable (`-c 8192` en el ejemplo).
- Despliegue via PEFT + Transformers con `AutoModelForImageTextToText` y `PeftModel.from_pretrained` para el adaptador sobre el checkpoint BF16.
- Latencias medidas: TTFT mediana de 0,554-0,808 s y decodificacion de 44,2-49,7 tokens/s en GB10 con Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos + 20B embeddings + 2B MTP | 1.048.576 | Apache 2.0 | Modelo original sin modificacion de comportamiento; referencia de rendimiento |
| Qwen4-35B-A3B-Heretic-LoRA (este) | Adaptador LoRA rango 3 sobre el base | 1.048.576 (heredado) | Apache 2.0 | Menor tasa de rechazo; caida en MMLU-Pro e IFBench, mejora en BFCL V4 |
| Qwen4-35B-A3B-GGUF | Mismo modelo base cuantizado | 1.048.576 | Apache 2.0 | Checkpoint Q4_K_M publicado por el mismo autor para usar con el adaptador |

No se dispone de datos de benchmarks de otros adaptadores Heretic comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador reduce la tasa de rechazo, lo que implica un riesgo mayor de generar contenido que el modelo base rechazaria; debe evaluarse cuidadosamente antes de cualquier despliegue en produccion.
- Caida de rendimiento en tareas cognitivas: MMLU-Pro baja de 15/112 a 12/112 y LiveCodeBench de 20/32 a 19/32 con el adaptador activado.
- Aumento del limite de tokens en MMLU-Pro (de 85/112 a 94/112), lo que sugiere que el adaptador puede alargar las respuestas y agotar el presupuesto de generacion con mas frecuencia.
- IFBench mejora ligeramente (7/48 a 10/48) pero sigue siendo muy bajo en terminos absolutos; no debe interpretarse como un modelo fiable en seguimiento de instrucciones complejas.
- En el conjunto de prompts "refusal", el adaptador solo reduce los marcadores de rechazo de 36 a 35 sobre 36 pares completados, y en 4 casos alcanza el limite de tokens; el efecto sobre el comportamiento de rechazo es limitado en la practica para esta configuracion.
- Solo 18 de 40 pares se completaron en el conjunto "normal", lo que reduce la fiabilidad estadistica de esa fila.
- El adaptador esta pensado para el checkpoint BF16 del modelo base en la revision `849378c8db0d4537b7c6731738147378729d8920`; usarlo con otras revisiones o cuantizaciones puede degradar resultados.
- Idiomas soportados no documentados; no hay garantia de comportamiento multilingue mas alla del modelo base.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo con comportamiento de rechazo reducido puede conllevar riesgos legales y reputacionales que deben evaluarse segun el contexto de aplicacion.
- Riesgo de alucinacion inherente al modelo base; el adaptador no lo mitiga y podria agravarlo al reducir la tendencia a declinar peticiones dudosas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/UnderTides/Qwen4-35B-A3B-Heretic-LoRA
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del modelo base (revision usada): https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/README.md
- Citacion del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B#citation
- Checkpoint GGUF Q4_K_M: https://huggingface.co/UnderTides/Qwen4-35B-A3B-GGUF
- Dataset Harmless Alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset Harmful Behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
