# singhabhishekkk/apprentice-4b-banking77

## Resumen

Apprentice 4B (Banking77) es un adaptador LoRA con cabeza de clasificacion logistica entrenado sobre el modelo base Qwen3.5-4B (cuantizado a 4 bits) para la tarea de clasificacion de intenciones en el conjunto Banking77. Lo desarrolla singhabhishekkk (proyecto Apprentice, con entrenamiento reproducible desde el repositorio publico apprentice-benchmark) y responde a una necesidad concreta: obtener un clasificador de 77 intenciones bancarias con alta precision sin depender de modelos frontera ni de generacion de texto en cada peticion.

El modelo no genera texto para clasificar: una cabeza logistica lee el estado oculto residual de la capa 32 en el ultimo token del prompt y emite directamente la etiqueta de intencion, evitando la decodificacion. Con 93,6 % de exactitud en el conjunto de test completo de Banking77 (3.080 filas), iguala practicamente a un BERT-Large ajustado (93,66 %) y supera en 3,7 puntos a la mejor variante evaluada de Claude Opus 5.5 (89,9 %), segun los datos publicados por el autor.

Es relevante ahora por dos motivos: demuestra que un clasificador de intenciones empaquetado sobre un modelo de 4B cuantizado compite con modelos propietarios de escala mucho mayor en una tarea de produccion, y porque se distribuye con una frontera de riesgo selectivo calibrada al 5 % que permite derivar peticiones de baja confianza a un revisor o a otro sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (16 capas) sobre Qwen3.5-4B mas cabeza logistica de 77 clases sobre el estado oculto de la capa 32 |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen/Qwen3.5-4B (recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (OptiQ-4bit para MLX, Q4_K_M para GGUF); adaptador: f16 en GGUF para llama.cpp y safetensors para MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador MLX), GGUF (adaptador para llama.cpp), npz (cabeza logistica) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador en dos piezas: un adaptador LoRA de rango aplicado sobre el transformer Qwen3.5-4B, y una cabeza logistica lineal que toma el estado oculto residual de la capa 32 en el ultimo token del prompt, lo estandariza y aplica softmax sobre 77 clases. La cabeza se compone de un vector `coef` de 77 x 2560, un `intercept` de 77 dimensiones y los parametros de escalado (`scaler_mean`, `scaler_scale`), ademas de la lista ordenada de etiquetas y el SHA-256 de los archivos del adaptador para que un proceso de servicio pueda rechazar cabezas desacopladas.

El adaptador se entreno sobre el split de entrenamiento de PolyAI/banking77 con el entrenador MLX de Apprentice en un Mac Apple silicon (16 capas, dos epocas, batch 1, learning rate 1e-5, seed 42). Posteriormente se repitio la receta con cinco semillas (1 a 5) en una RTX 5090 alquilada con PyTorch y PEFT, obteniendo una precision media de 93,7 % (rango 92,9-94,2 %) con la cabeza y 90,6 % (rango 89,2-91,5 %) con respuesta generada; los pesos de esas cinco ejecuciones no se publican. No se indica el numero de tokens de entrenamiento ni si hubo tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Clasificacion de intenciones en 77 etiquetas del dominio bancario (Banking77) mediante lectura del estado oculto sin decodificacion.
- Clasificacion generativa alternativa: el adaptador puede producir la etiqueta como texto (91,2 % de exactitud exacta), util cuando no se dispone de la cabeza.
- Calibracion por confianza: la cabeza permite aplicar umbrales de riesgo selectivo (Geifman y El-Yaniv, 2017) para rechazar peticiones dudosas.
- Integridad de despliegue: el archivo de la cabeza incluye el hash SHA-256 del adaptador para validacion en produccion.
- Ejecucion en dos entornos: MLX en Apple silicon (GPU) y llama.cpp en CPU.
- Capacidad multilingue: no disponible, el modelo declara unicamente ingles.
- Tool calling, agentes y vision: no disponibles para este adaptador, orientado exclusivamente a clasificacion.

## Casos de uso

- Enrutamiento de peticiones en un chatbot bancario: clasificar el mensaje entrante en una de las 77 intenciones y derivarlo al flujo o agente adecuado, con 63 ms de latencia mediana en Mac M3 Pro (p50) y 337 ms en 4 nucleos de CPU.
- Triaje con revision humana: usando la cota de riesgo selectivo al 5 %, el sistema conserva entre el 88,8 y el 90,6 % de las peticiones con un error real del 2,3-2,6 %, y envia el resto a revision o a un modelo mayor.
- Clasificacion por lotes de tickets y registros de atencion al cliente: al no requerir decodificacion, el coste por peticion se limita a una pasada de prefill del modelo de 4B, apta para volumeres de auditoria retrospectiva.
- Despliegue local o en el borde (edge): el adaptador (32 MB en MLX, 16 MB en GGUF) mas la cabeza (0,8 MB) se ejecutan sobre una base de 3,3 GB o 2,7 GB, ejecutable en un Mac de 8 GB o en CPU mediante llama.cpp, util en entornos con requisitos de privacidad de datos.
- Modulo de evaluacion de modelos: reproduccion del benchmark completo con 3.080 filas de test y comparacion contra modelos frontera, gracias al repositorio apprentice-benchmark y al script `export_head.py` que reentrena la cabeza desde los estados ocultos registrados.
- Filtro de intencion en pipelines de analitica: como paso previo a un LLM generativo, descartar rapidamente consultas fuera de dominio o etiquetarlas antes de pasar al modelo de mayor coste.
- Deteccion de variacion de dominio: monitorizar la sceptica del umbral de confianza para detectar cambios en la mezcla de peticiones, aunque el autor advirte que la auditoria realizada no cubre cambios en la distribucion de entrada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test completo de Banking77 (3.080 filas, 77 intenciones, exact match):

| Sistema | Exactitud (%) | Quien lo ejecuto |
|---|---|---|
| Cabeza sobre este adaptador, sin decodificacion | 93,6 | Apprentice |
| Respuesta generada de este adaptador | 91,2 | Apprentice |
| Claude Opus 5.5, etiquetas y un ejemplo por etiqueta en el prompt | 89,9 | Apprentice, 26 nov 2026 |
| Claude Opus 5.5, etiquetas en el prompt | 89,1 | Apprentice, 26 nov 2026 |
| Claude Opus 5, etiquetas en el prompt | 84,5 | Apprentice, 26 nov 2026 |
| Claude Opus 5, etiquetas en el prompt, temperatura 0 | 84,4 | OpenRouter |
| Claude Haiku 5.5, etiquetas en el prompt | 80,9 | Apprentice, 26 nov 2026 |
| Jev 1.13, Decisions API | 81,0 | OpenRouter |

Referencias del articulo original de Banking77 (Casanueva et al., 2020, tabla 3): BERT-Large ajustado 93,66; USE+ConveRT 93,36; ConveRT 93,01; USE 92,81. El autor cita ademas DeepOpen (arXiv 2610.31104, octubre 2026) con 94,1 y no reclama estado del arte. Sobre las filas de test con solapamiento de tokens superior al 80 % con una fila de entrenamiento (460 filas, 14,9 %), la cabeza obtiene 93,1 y la respuesta generada 90,6.

Repeticion con cinco semillas en RTX 5090 (PyTorch + PEFT):

| Medida | Media | Rango |
|---|---|---|
| Cabeza, sin decodificacion | 93,7 | 92,9 a 94,2 |
| Respuesta generada | 90,6 | 89,2 a 91,5 |
| Peticiones conservadas con limite del 5 % | — | 88,7 a 91,2 % |
| Error maximo en peticiones conservadas (15 comprobaciones) | 3,1 % | — |

Auditoria del limite del 5 %: 0 de 5.000 divisiones aleatorias superaron el 5 % de error; el control sin garantia lo supero en 446-467 de 1.000 divisiones por modelo. La auditoria cubre divisiones aleatorias del mismo conjunto de test, no cambios en la mezcla de peticiones. No se han publicado resultados en otros benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- MLX en Apple silicon: base `mlx-community/Qwen3.5-4B-OptiQ-4bit` (3,3 GB) mas `adapters.safetensors` (32 MB) y `head_L32.npz` (0,8 MB). Pico de memoria de 4,7 GB medido en un M3 Pro con 36 GB sobre otra tarea con prompts mas largos, adecuado para Mac con 8 GB o mas.
- llama.cpp en CPU: base `unsloth/Qwen3.5-4B-GGUF` en `Qwen3.5-4B-Q4_K_M.gguf` (2,7 GB) mas `adapter_llamacpp_f16.gguf` (16 MB) y `head_L32_llamacpp.npz` (0,8 MB). Memoria no medida; el archivo base ocupa 2,7 GB.
- Latencia medida: p50 de 63 ms por decision en M3 Pro con GPU (MLX) y 337 ms en 4 nucleos de CPU en Docker sobre M3 Pro (arm64 Linux), con exactitud identica de 93,6 % en ambos entornos.
- GPU NVIDIA: no hay cifras de inferencia publicadas en RTX 5090; el propio autor aclara que el recuento de parametros de Hugging Face sin verificar no debe usarse para inferir tamano de pesos ni VRAM. La caja de compatibilidad de hardware de Hugging Face solo lee el tamano del adaptador, por lo que hay que sumar la base.
- Opciones de despliegue: MLX (entorno principal del autor), llama.cpp en CPU; no se documentan vLLM, Ollama ni TGI.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apprentice 4B Banking77 (cabeza) | Adaptador sobre Qwen3.5-4B | No disponible | 93,6 % | Apache 2.0 | Hugging Face (mlx, gguf) |
| BERT-Large ajustado (Casanueva et al., 2020) | ~340 M | No disponible | 93,66 % | No disponible | No disponible |
| DeepOpen (arXiv 2610.31104) | Encoder clasificador, no disponible | No disponible | 94,1 % | No disponible | No disponible |
| Claude Opus 5.5 con etiquetas en prompt | No disponible | No disponible | 89,9 % (con un ejemplo por etiqueta) | Propietaria | API |
| Jev 1.13 (Decisions API) | No disponible | No disponible | 81,0 % | Propietaria | API |

## Limitaciones y advertencias

- El modelo solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Solo cubre las 77 intenciones de Banking77; las consultas fuera de dominio o las intenciones nuevas no estan contempladas y deben gestionarse con el umbral de confianza o con un clasificador externo.
- La frontera de riesgo selectivo se audito con divisiones aleatorias del conjunto de test; no garantiza el 5 % de error si cambia la mezcla de peticiones en produccion.
- El 14,9 % de las filas de test (460) comparte un 80 % o mas de tokens con una fila de entrenamiento; sin esas filas la exactitud baja a 93,1 (cabeza) y 90,6 (generada), por lo que la cifra de 93,6 puede ser optimista frente a datos realmente nuevos.
- La exactitud depende de disponer de la cabeza logistica; sin ella, la respuesta generada cae a 91,2 %.
- Los pesos de las cinco repeticiones con semillas en GPU no se publican; los archivos del repositorio corresponden a la ejecucion original en MLX.
- La licencia Apache 2.0 es permisiva, pero el modelo base Qwen/Qwen3.5-4B y sus archivos cuantizados (OptiQ-4bit, GGUF de unsloth) tienen sus propias condiciones que deben revisarse antes de uso comercial.
- Latencia y memoria en llama.cpp no estan medidas; la cifra de 4,7 GB de pico proviene de otra tarea con prompts mas largos y en un hardware distinto.
- El recuento de parametros de Hugging Face no esta verificado y no debe usarse para dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/singhabhishekkk/apprentice-4b-banking77
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Base cuantizada para MLX: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit
- Base cuantizada GGUF: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Repositorio del benchmark: https://github.com/singhabhishekkk/apprentice-benchmark/tree/main/tasks/intent-classification
- Apprentice: https://runapprentice.com
- Entrada de blog de OpenRouter sobre clasificacion: https://openrouter.ai/blog/insights/jev-vs-claude-opus-5-classification/
- Paper de referencia Banking77: Casanueva et al., 2020 (tabla 3)
- DeepOpen: arXiv 2610.31104 (octubre 2026), https://arxiv.org/abs/2610.31104
- Metodo de riesgo selectivo: Geifman y El-Yaniv, 2017 (Selective Risk Minimization)
