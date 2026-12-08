# PurpleYoba/qwen4-35b-a3b-abliterated-orcarouter-ud-q8-k-xl

## Resumen

Qwen4-35B-A3B-abliterated-orcarouter-ud-q8-k-xl es una cuantizacion GGUF en formato UD-Q8_K_XL del modelo Qwen4-35B-A3B de Alibaba Cloud, sobre el que se ha aplicado una edicion de pesos de tipo abliteration (eliminacion de la direccion de rechazo) realizada por OrcaRouter. El empaquetado GGUF, la matriz de importancia y el layout de cuantizacion son de Unsloth, mientras que PurpleYoba se encarga de reconstruir la edicion sobre el fichero cuantizado. El resultado es un modelo de investigacion orientado a estudiar la eliminacion de rechazos y la edicion de pesos, no un lanzamiento probado.

El modelo base es un transformer de tipo MoE (mixture of experts) con 35B parametros nominales y 3B activos por token, segun la nomenclatura A3B. El repositorio safetensors declara 56.376.690.560 parametros reales, lo que refleja el desajuste habitual entre el nombre comercial y el conteo efectivo de pesos. La edicion abliterated proyecta fuera del flujo residual tres direcciones R compartidas en las 40 capas y el bloque MTP, afectando a 125 tensores.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de edicion de pesos sobre un MoE cuantizado en Q8, y por otro advierte de que el propio autor lo marca como no probado (sin mediciones de rechazos, benchmarks ni deriva). Es, por tanto, material de experimentacion reproducible mas que un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con bloque MTP (multi-token prediction) |
| Parametros totales | 56.376.690.560 (segun safetensors del repo) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_K_XL (UD, Unsloth Dynamic); tensores residuales en BF16, expertos enrutados en Q8_0, embedding en Q8_0, MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards) mas un GGUF separado para la cabeza MTP en Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parametros nominales con 3B activos por token, lo que reduce el coste de inferencia frente a un denso equivalente. Incluye una cabeza MTP (multi-token prediction) que permite decodificacion especulativa interna: llama.cpp la usa con `--spec-type draft-mtp --spec-draft-n-max 2`, y el modelo principal verifica cada token propuesto, de modo que la MTP solo afecta a la velocidad y no a la distribucion de salida. El repositorio incluye tambien un borrador DFlash2 de RadixArk (convertido a GGUF por gufo-org) como alternativa.

La edicion abliterated de OrcaRouter aplica una proyeccion de rango 3 sobre todos los tensores que escriben en el flujo residual: W' = (I − R Rᵀ) W, con las mismas tres direcciones R en las 40 capas y en el bloque MTP. El token embedding pasa a ser E (I − R Rᵀ). En total cambian 125 tensores. PurpleYoba reconstruye R a partir de los pesos de OrcaRouter y verifica que reproduce sus tensores hasta el redondeo BF16 (98.5% de elementos bit-identicos, el resto a un paso de redondeo). No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla de chat heredada del modelo base.
- Razonamiento multi-paso y respuesta a instrucciones, segun las capacidades del Qwen4-35B-A3B original.
- Generacion de codigo y matematicas, presumiblemente heredadas del modelo base (no verificadas en esta edicion).
- Decodificacion especulativa mediante la cabeza MTP integrada o el fichero MTP separado.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta edicion.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.
- Multilingue: no disponible; el modelo base Qwen suele ser multilingue, pero no se detalla en esta ficha.
- Comportamiento sin rechazos (uncensored): puede responder a peticiones que el modelo base rechazaria, por diseno de la abliteration.

## Casos de uso

- Investigacion sobre eliminacion de rechazos: comparar las respuestas del modelo abliterated con las del Qwen4-35B-A3B original para medir cuanto cambia la tasa de rechazo y que deriva introduce la proyeccion R.
- Estudio de edicion de pesos en MoE cuantizados: usar el diff de 125 tensores y el manifest de construccion para analizar como se propaga una edicion de rango 3 a traves de expertos enrutados y capas.
- Evaluacion de decodificacion especulativa: medir el speedup real de la cabeza MTP con `--spec-type draft-mtp` frente a decodificacion autoregresiva estandar en llama.cpp.
- Despliegue local controlado: ejecutar el modelo en estaciones de trabajo con GPU de gran memoria para experimentos internos donde el operador aplica su propia politica de contenido.
- Generacion de texto sin filtros en entornos de investigacion: redaccion de contenido que el modelo base rechazaria, siempre con revision humana y dentro de un marco legal y etico.
- Pruebas de robustez y red teaming: usar la version sin censura como sujeto de pruebas para evaluar clasificadores de seguridad y sistemas de moderacion.
- Benchmarking de cuantizacion Q8_K_XL: comparar la calidad de esta UD-Q8_K_XL frente a otras cuantizaciones (Q4_K_M, Q6_K, Q8_0) del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el fichero esta sin probar: no ha medido rechazos, benchmarks ni deriva, y no ha ejecutado una conversacion con el.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 64,3 GB; en Q8_K_XL se necesita al menos esa cantidad mas overhead, por lo que se recomienda un sistema con 80 GB o mas de VRAM (o descarga parcial a RAM/CPU).
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2x RTX 4090 de 24 GB no bastan para cargar todo en VRAM; requeriria offload a RAM del sistema).
- Consumer GPU: no cabe completo en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB); es viable con offload parcial a RAM mediante llama.cpp, a costa de latencia.
- Opciones de despliegue: llama.cpp con soporte `qwen4exp` (obligatorio); llama-server para servidor; Ollama si incorpora el soporte `qwen4exp`; vLLM y TGI no estan confirmados para este formato GGUF concreto.
- Latencia y throughput: no disponibles; el autor no publica mediciones. La cabeza MTP puede reducir la latencia de decodificacion, pero no se cuantifica el speedup.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-orcarouter-ud-q8-k-xl (este) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF Q8_K_XL | Sin censura, sin probar, orientado a investigacion |
| Qwen4-35B-A3B (original) | 35B nominales / 3B activos | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base con rechazos intactos |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B nominales / 3B activos | no disponible | Apache 2.0 | BF16 | Edicion abliterated en precision completa, fuente de la proyeccion R |
| unsloth/Qwen4-35B-A3B-GGUF | 35B nominales / 3B activos | no disponible | Apache 2.0 | GGUF UD-Q8_K_XL | Cuantizacion de referencia sin edicion, usada como base de este fichero |

## Limitaciones y advertencias

- El autor declara el fichero como no probado: no hay mediciones de tasa de rechazo, benchmarks ni deriva, y no se ha ejecutado una conversacion con el.
- La abliteration elimina la direccion de rechazo de forma deliberada; el modelo puede responder a peticiones daninas. No es apto para productos publicos sin moderacion.
- La edicion de pesos puede degradar capacidades (razonamiento, codigo, matematicas) de forma no medida; no hay datos que cuantifiquen esa deriva.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no medido; presumiblemente similar al del modelo base, sin datos que lo confirmen.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el autor restringe el uso previsto a investigacion y uso local con politica de contenido propia; el operador asume la responsabilidad legal.
- Requiere llama.cpp con soporte `qwen4exp`; otras herramientas (vLLM, TGI) pueden no cargar este GGUF.
- El fichero MTP separado es una reconstruccion de PurpleYoba, no una publicacion de OrcaRouter; verificar su integridad antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-abliterated-orcarouter-ud-q8-k-xl
- Modelo base (abliterated): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
