# sraivante/healthlm-moe-v1

## Resumen

HealthLM MoE v1 es un modelo de extraccion de spans e intenciones disenado por el autor sraivante para los agentes conversacionales de una aplicacion de planificacion sanitaria y de jubilacion. Sustituye a cuatro etiquetadores independientes (A-01 WM Healthcare, A-03 Long-Term Care, A-08 Profile y A-10 Part D) por un unico modelo de 9.425.642 parametros que, dada una intervencion del usuario junto con su historial de chat, emite las intenciones del mensaje y los spans asociados (inicio, fin, etiqueta, clase y tipo) que los resolutores de la aplicacion convierten en ediciones de pagina.

Arquitectonicamente es un encoder-decoder sobre caracteres con 4 bloques de encoder y 2 de decoder, dimension 256, 4 cabezas y RoPE. Cada bloque sustituye su feed-forward por una mezcla de 4 expertos de anchura 512 con compuerta suave condicionada por el agente (multi-gate MoE denso). El decodificador es un pointer network que escribe la secuencia de intenciones y spans apuntando a posiciones de caracter del mensaje original.

El modelo se presenta explicitamente como candidato de evaluacion, no como version de publicacion. En pruebas dentro de la aplicacion mejora a los modelos independientes en A-03 y A-10, iguala aproximadamente en A-08 y empeora ligeramente en A-01, y ademas produce ediciones erroneas con alta confianza en algunos casos, por lo que el autor advierte de leer la model card completa antes de usarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer sobre caracteres con pointer decoder y MoE denso multi-gate |
| Parametros totales | 9.425.642 |
| Parametros activos | 9.425.642 (todos activos por token; MoE denso, sin ahorro de computo) |
| Longitud de contexto | 1.024 tokens (una intervencion mas todo el historial de chat) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, pytorch |
| Pipeline | token-classification |
| Bloques | 4 encoder + 2 decoder, d = 256, 4 cabezas, RoPE |
| Mezcla de expertos | 4 expertos por bloque (anchura 512), compuerta `softmax(gate[agent] + W·x)` |
| Tokenizer | Caracteres: 105 tokens (3 especiales + 3 `[PEND:field]` + 99 caracteres) |
| Vocabulario de respuesta | 1.114 tokens; etiquetas por agente: A-01 75 clases, A-03 78, A-08 191, A-10 223 |
| Entrenamiento | Desde cero, Colab L4, 10 epocas (220,8 min); `best.pt` = epoca 8 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder transformer de caracteres. El encoder procesa la intervencion y el historial hasta 1.024 tokens; el decoder es un pointer network que genera la respuesta en el formato `[BOS] intent* [SEP] (TAG CLASS KIND START END)* [EOS]`, donde START y END apuntan a posiciones de caracter del mensaje de entrada. El agente es una entrada explicita, no una prediccion: la aplicacion conoce la pantalla activa y el decodificado se enmascara a las intenciones, etiquetas y clases propias de ese agente.

Cada bloque del modelo sustituye su feed-forward por 4 expertos de anchura 512. La compuerta de cada token es `softmax(gate[agent] + W·x)`, es decir, un MoE denso con compuerta suave y multi-gate donde la "tarea" es el agente. Todos los expertos se ejecutan para todos los tokens y la compuerta solo pondera sus salidas, por lo que no hay ahorro de computo respecto a un modelo denso del mismo tamano. La compuerta se inicializa cerca de "un experto por agente" (`gate[agent]` inicializado a +2 en el experto `agent mod 4`). El autor senala que convertirlo en un MoE disperso top-1 daria unos 4,7M parametros activos y top-2 unos 6,3M, pero esa variante no se ha entrenado ni probado.

El entrenamiento se realizo desde cero en una Colab L4 durante 10 epocas (220,8 minutos), con packing consciente de documento sobre filas completas de 1.024, atencion restringida a cada documento, perdida `-100` en padding, historial y respuestas, y un objetivo EOS que cierra cada respuesta. No se menciona uso de RLHF ni DPO. El tokenizer de caracteres se construyo a partir de los conjuntos de train, val y test.

## Capacidades

- Extraccion de spans: identifica inicio y fin en el mensaje, con etiqueta, clase y tipo, para convertirlos en ediciones de pagina.
- Clasificacion de intenciones: emite una o varias intenciones por mensaje segun las etiquetas del agente correspondiente.
- Clasificacion de tokens (pipeline declarado `token-classification`).
- Procesamiento de contexto conversacional: incorpora el historial completo de chat (mensajes previos, respuestas del modelo y respuestas de la pagina).
- Enrutado por agente: soporta cuatro agentes con vocabularios de etiquetas distintos (A-01, A-03, A-08, A-10) mediante compuerta condicionada por agente y enmascarado del decodificado.
- Dominio sanitario y de planificacion financiera: etiquetas especificas de atencion medica, cuidado a largo plazo, perfil de usuario y farmacia (Part D).
- Capacidad multilingue: limitada al ingles.
- No dispone de tool calling, function calling, razonamiento multi-paso, modo thinking, vision ni audio.

## Casos de uso

- Edicion de pagina en aplicaciones de planificacion sanitaria: el modelo recibe el mensaje del usuario y el historial y emite spans que los resolutores convierten en cambios concretos de la pagina (por ejemplo, actualizar un campo del perfil).
- Enrutado de intenciones en agentes de atencion al cliente sanitario: con el agente conocido por la pantalla, el modelo clasifica la intencion del mensaje entre las 75 a 223 clases del agente y permite dirigir la conversacion.
- Extraccion de datos de cuidado a largo plazo (A-03): el modelo supera al etiquetador independiente en este agente (0,9754 frente a 0,8713 en accuracy de fila en el conjunto single), por lo que es adecuado para capturar spans de este dominio.
- Procesamiento de informacion de farmacia y recetas (A-10 Part D): con 223 clases, extrae spans y clases de este agente con accuracy de fila de 0,9533 en single y 0,9550 en el conjunto completo.
- Gestion del perfil de usuario (A-08 Profile): con 191 clases, clasifica y extrae spans del perfil con accuracy de fila de 0,9760 en single.
- Preprocesado ligero en produccion con recursos minimos: al tener 9,43M parametros y un repositorio de 0,1 GB, puede desplegarse en CPU para tareas de etiquetado por caracter sin necesidad de GPU.
- Filtrado previo antes de un LLM: puede usarse como primera etapa para resolver ediciones estructuradas y reservar el LLM para los casos que el modelo derive, aunque el autor advierte de que en la version actual produce ediciones erroneas con alta confianza.

## Benchmarks y rendimiento

Resultados de los conjuntos de test de los etiquetadores (accuracy de fila: todos los spans, clases, tipos e intenciones correctos). La columna "standalone" es el modelo propio de cada agente, puntuado por su propio scorer, por lo que es una referencia y no una comparacion estrictamente equivalente.

| Agente | Modelo standalone (params) | Standalone row acc. | MoE single | MoE all (incl. nuevos turnos) | MoE intent F1 | MoE span+class F1 |
|---|---|---|---|---|---|---|
| A-01 WM | encdec v2 (5,82M) | single 0,9949, all 0,9709 | 0,9932 | 0,9727 | 0,9606 | 0,9854 |
| A-03 LTC | final-r7-01 (4,89M) | 0,8713, bench 0,9305 | 0,9754 | 0,9826, bench 0,9409 | 0,9969 | 0,9913 |
| A-08 Profile | ProfileLM v2.2 (5,02M) | 0,9523 | 0,9760 | 0,9751 (test fijo) | 0,9909 | 0,9901 |
| A-10 Rx | RxAgentLM v6 (4,96M) | 0,936 | 0,9533 | 0,9550 | 0,9193 | 0,9728 |

Comparacion visto frente a no visto (12.000 turnos fijos por agente, historial gold):

| Agente | train | val | test | train − val |
|---|---|---|---|---|
| A-01 | 0,9993 | 0,9819 | 0,9727 | +1,7 |
| A-03 | 1,0000 | 0,9742 | 0,9826 | +2,6 |
| A-08 | 0,9986 | 0,9783 | 0,9751 | +2,0 |
| A-10 | 0,9972 | 0,9322 | 0,9550 | +6,5 |

El autor indica que el modelo ha memorizado casi por completo el conjunto de entrenamiento y que A-10 presenta la mayor brecha de generalizacion (su F1 de intencion en validacion es 0,8728). Los resultados de las suites Playwright y API en la aplicacion real se describen de forma cualitativa en la model card, sin cifras completas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 9,43M parametros en safetensors el modelo ocupa del orden de decenas de MB en precision nativa, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una Colab L4. Para inferencia basta una GPU de gama baja o CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: al ser un modelo PyTorch personalizado con pointer decoder y tokenizer de caracteres, no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es mediante la libreria pytorch y el codigo del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HealthLM MoE v1 | 9,43M | 1.024 tokens | Encoder-decoder de caracteres con pointer network y MoE denso multi-gate | apache-2.0 | Hugging Face |
| encdec v2 (A-01) | 5,82M | no disponible | Etiquetador independiente del agente A-01 | no disponible | Uso interno del autor |
| final-r7-01 (A-03) | 4,89M | no disponible | Etiquetador independiente del agente A-03 | no disponible | Uso interno del autor |
| ProfileLM v2.2 (A-08) | 5,02M | no disponible | Etiquetador independiente del agente A-08 | no disponible | Uso interno del autor |
| RxAgentLM v6 (A-10) | 4,96M | no disponible | Etiquetador independiente del agente A-10 | no disponible | Uso interno del autor |

Los cuatro modelos independientes son los predecesores directos que HealthLM MoE v1 sustituye; sus pesos y licencias no se detallan en la informacion disponible. No se han identificado otros modelos publicos comparables de extraccion de spans sanitarios con esta arquitectura.

## Limitaciones y advertencias

- Estado de evaluacion, no de publicacion: el propio autor lo califica como candidato de evaluacion y advierte de leer la model card completa antes de usarlo.
- Produce ediciones erroneas con alta confianza en algunos casos, lo que puede propagar errores a la aplicacion si no se valida la salida.
- Rendimiento desigual: mejora a los modelos independientes en A-03 y A-10, iguala en A-08 y empeora ligeramente en A-01 (0,9932 frente a 0,9949 en single).
- Fuerte sobreajuste: accuracy de entrenamiento cercana a 1,0 en todos los agentes, con brecha de generalizacion especialmente alta en A-10 (+6,5 puntos entre train y val).
- El MoE es denso y con compuerta suave: no aporta ahorro de computo (parametros activos = parametros totales) y no se ha entrenado ni probado una variante dispersa.
- Idioma limitado al ingles; no soporta otros idiomas.
- Contexto limitado a 1.024 tokens, incluyendo el historial de chat completo.
- Dependencia del agente como entrada: el modelo asume que la aplicacion conoce la pantalla activa y enmascara el decodificado; un uso fuera de ese supuesto puede degradar el resultado.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales.
- Licencia apache-2.0, que permite uso comercial, pero el estado de evaluacion del modelo desaconseja su uso en produccion sin validacion adicional.
- El autor menciona casos en los que el modelo deriva el turno al LLM y este estaba caido (503), lo que indica dependencia de un mecanismo de fallback externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/healthlm-moe-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/sraivante/healthlm-moe-v1-data
- Repositorio de evaluacion (referencia `eval/EVAL_SEEN.md`): no disponible como enlace publico en la informacion proporcionada
- Paper o blog del autor: no disponible
- Demo: no disponible
