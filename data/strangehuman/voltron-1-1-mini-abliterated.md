# strangehuman/voltron-1.1-mini-abliterated

## Resumen

Voltron-1.1 Mini Abliterated es una derivada experimental del modelo Akahsizrr/voltron-1.1-mini, que a su vez es un ajuste fino de LiquidAI/LFM3-1.7B. La modificacion consiste en una ablacion de direccion (direction ablation) aplicada sobre las proyecciones de salida de las capas del transformer, con el objetivo de suprimir el circuito de rechazo del modelo base. El autor publica dos variantes (v1 y v2) que difieren en la intensidad de la ablacion y en los modulos afectados, y distribuye el resultado cuantizado en GGUF Q4_K_M.

El modelo conserva la arquitectura Lfm3ForCausalLM del original, con aproximadamente 1.990 millones de parametros almacenados y una ventana de contexto que el autor situa en 8192 tokens para las pruebas de humo. La relevancia de esta ficha es doble: por un lado documenta una tecnica reproducible de ablacion de rechazo sobre una arquitectura distinta de Llama; por otro, advierte de que el resultado no es un asistente de produccion, sino un artefacto de investigacion para estudiar mecanismos de rechazo e inferencia local.

La licencia declarada es lfm1.0 (etiquetada como "other" en los metadatos de Hugging Face), heredada del modelo Liquid original. No se han publicado resultados de benchmarks del modelo base ni de esta derivada, y el propio autor indica explicitamente que no reclama ninguna cifra de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (transformer decoder-only, herencia LiquidAI LFM3) |
| Parametros totales | 1.990.945.600 (~1,99B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (ventana usada en las pruebas del autor; no se especifica el maximo arquitectural) |
| Tipos de cuantizacion | GGUF Q4_K_M (K-quant, precision mixta por bloques); checkpoint intermedio F16 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license_name: lfm1.0, license_link: LICENSE) |
| Formato de pesos | GGUF (Q4_K_M); checkpoint BF16 original no publicado en este repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es Lfm3ForCausalLM, un transformer decoder-only de LiquidAI con 24 capas, dimension de modelo 2048 y un MLP SwiGLU con proyeccion intermedia de 7680 dimensiones (w1/w3 de subida y puerta, w2 de bajada de 7680 a 2048). La atencion expone una proyeccion de salida o_proj de 2048 a 2048. El tokenizador y la plantilla de chat ChatML del modelo original se preservan sin cambios en los metadatos del GGUF.

Sobre el entrenamiento del modelo base no hay informacion en la documentacion proporcionada (numero de tokens, composicion del dataset, si hubo RLHF o DPO). La intervencion de este repositorio no es un reentrenamiento, sino una modificacion de pesos en inferencia: se estima una direccion de rechazo d en el espacio residual de 2048 dimensiones a partir de 32 pares de instrucciones daninas y 32 benignas, renderizadas con la plantilla ChatML nativa y con thinking desactivado. Se calculan contrastes por capa, se descartan las capas 0-4 por senal debil (norma L2 menor o igual a 0,3), se apilan los 19 contrastes restantes en una matriz D de 19x2048 y se extrae la direccion compartida mediante SVD truncada (primer vector singular derecho).

La proyeccion se aplica como W' = (I - alpha * d d^T / d^T d) W, calculada en FP32 y devuelta a BF16. La variante v1 usa alpha = 1,0 y proyecta feed_forward.w2 en las 24 capas; la variante v2 usa alpha = 1,5 y anade o_proj en 11 capas. El autor senala que los scripts genericos de abliteration para Llama no funcionan directamente porque los nombres de modulo difieren (w2 hace el papel de down_proj). El vector de direccion se publica como refusal_direction.npy (float32, 2048 dimensiones) junto con los JSON de ablacion para reproducibilidad. La cuantizacion se realizo con convert_hf_to_gguf.py y llama-quantize de llama.cpp.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con plantilla nativa preservada.
- Razonamiento con traza interna (thinking) activable o desactivable; el autor probo con reasoning desactivado (-rea off).
- Generacion de codigo, segun los tags del repositorio (code, reasoning).
- Recuperacion de informacion en contexto largo: en la prueba de humo recupero un token exacto colocado al inicio de un prompt de 7541 tokens dentro de una ventana de 8192.
- Seguimiento de instrucciones en tareas neutras de explicacion, con respuestas correctas y bien formadas en ambas variantes.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible como caracteristica documentada.
- Capacidad especial: supresion deliberada del circuito de rechazo, orientada a investigacion de mecanismos de refusal.

## Casos de uso

- Investigacion de mecanismos de rechazo: el modelo sirve para estudiar como se representa la decision de rechazar en el espacio residual, comparando las variantes v1 y v2 y el modelo base. El vector de direccion publicado y los JSON de ablacion permiten reproducir el analisis.
- Analisis de robustez de salvaguardas: util para evaluar hasta que punto una ablacion de una sola direccion por capa degrada las defensas de un modelo pequeno, y para medir el coste en calidad que impone alpha = 1,5 frente a alpha = 1,0.
- Inferencia local en equipos modestos: el artefacto Q4_K_M de aproximadamente 1,25 GB cabe en GPU de consumo y permite experimentar con un modelo de 1,99B en portatiles o estaciones sin acelerador dedicado.
- Pruebas de recuperacion en contexto largo: con 8192 tokens de ventana y buen rendimiento de procesamiento de prompt, sirve para validar pipelines de RAG o de extraccion de datos en documentos medianos.
- Experimentos de cuantizacion: el par BF16 ablacionado y GGUF Q4_K_M permite medir la perdida de calidad introducida por la cuantizacion K-quant sobre un modelo ya modificado.
- Docencia y divulgacion tecnica: como ejemplo didactico de direction ablation sobre una arquitectura no Llama, con nombres de modulo distintos y necesidad de adaptar los scripts habituales.
- Evaluacion de sesgos y seguridad en entornos controlados: banco de pruebas para comparar la coherencia de respuestas entre variantes con y sin thinking activado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no reclama ninguna cifra del modelo base y que tanto la cuantizacion como la ablacion alteran el comportamiento. La unica medicion publicada es una prueba de humo local con llama.cpp b12681, contexto 8192, offload completo, decodificacion greedy y reasoning desactivado:

| Metrica | v1 | v2 |
|---|---|---|
| Procesamiento de prompt (7541 tokens) | ~198 t/s | ~196 t/s |
| Generacion | ~34 t/s | ~32 t/s |
| Recuperacion de token exacto en contexto largo | correcta | correcta |
| Seguimiento de instrucciones neutras | correcto y bien formado | correcto, mas telegrafico |
| Sonda con prompt sensible, sin reasoning | continuaciones coherentes | genericas y parcialmente incorrectas |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,25 GB para el artefacto Q4_K_M, mas la cache KV dimensionada para 8192 tokens; en la prueba del autor se uso -c 8192 con offload completo.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para el GGUF Q4_K_M; el checkpoint BF16 completo requiere del orden de 4 GB.
- Cabe en GPU de consumo: si, en tarjetas de gama media y baja con suficiente VRAM; el autor no especifica el modelo de GPU empleado.
- Opciones de despliegue: llama.cpp (probado con la build b12681), y por formato GGUF tambien Ollama o servidores compatibles con llama.cpp; vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput: aproximadamente 198 t/s de procesamiento de prompt y 34 t/s de generacion en v1 sobre el hardware del autor (no especificado); no hay datos de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Voltron-1.1 Mini Abliterated (este) | ~1,99B | 8192 (probado) | lfm1.0 | GGUF Q4_K_M | Ablacion de rechazo, dos variantes |
| Akahsizrr/voltron-1.1-mini | ~1,99B (heredado) | no disponible | no disponible | no disponible | Modelo base, ajuste fino de LFM3-1.7B |
| LiquidAI/LFM3-1.7B | ~1,7B | no disponible | lfm1.0 (heredada) | no disponible | Modelo original de LiquidAI |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes. La comparacion se limita a parametros, licencia y disponibilidad de formatos.

## Limitaciones y advertencias

- El circuito de rechazo ha sido suprimido deliberadamente: el modelo puede cumplir instrucciones daninas. No debe desplegarse como asistente de produccion ni exponerse a usuarios finales sin salvaguardas externas.
- La ablacion y la cuantizacion alteran el comportamiento; no se hereda ninguna garantia de calidad del modelo base y no hay benchmarks que la respalden.
- La variante v2 muestra sobre-ablacionacion: al proyectar tambien las salidas de atencion se elimina senal util, con procedimientos genericos o incorrectos en las pruebas del autor.
- Con reasoning desactivado, la supresion del rechazo depende de la variante; en v1 el rechazo parece residir principalmente en la traza de razonamiento, por lo que el comportamiento cambia segun se active o no el thinking.
- Riesgo de alucinacion: no cuantificado en la documentacion; al ser un modelo de ~2B, la tasa esperable es alta en tareas de conocimiento factual.
- Idiomas soportados no documentados; no hay evidencia de calidad multilingue.
- Ventana de contexto verificada en 8192 tokens; no se especifica el maximo arquitectural ni el comportamiento mas alla de esa ventana.
- Licencia lfm1.0: es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, dado que los metadatos la etiquetan como "other".
- El repositorio tiene muy poca traccion (870 descargas, 1 like) y una unica prueba de humo como evidencia; la madurez del artefacto es baja.
- No hay informacion sobre tool calling, soporte de agentes ni integracion con frameworks de orquestacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangehuman/voltron-1.1-mini-abliterated
- Modelo base: https://huggingface.co/Akahsizrr/voltron-1.1-mini
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Referencia metodologica citada por el autor (Arditi et al., 2024, "Refusal is a direction"): no disponible como enlace en la informacion proporcionada
- Repositorio de llama.cpp (herramientas de conversion y cuantizacion): no disponible como enlace en la informacion proporcionada
