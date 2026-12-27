# Rhyelr/rhytex3

## Resumen

rhytex3 es un modelo de lenguaje pequeno (SLM) de 134,5 millones de parametros derivado de SmolLM2-135M-Instruct de Hugging Face. Lo publica el usuario Rhyelr en formato GGUF listo para Ollama y con licencia Apache 2.0. Su propuesta es una variante "reparada" del modelo base: aplica una tecnica que el autor denomina "programacion en el espacio de pesos" (weight-space programming), seguida de un ajuste fino con ejemplos de conversacion, instrucciones, aritmetica y problemas verbales generados para el proyecto, y una mezcla final con los pesos originales.

La relevancia de esta ficha radica en que documenta un experimento de mejora de un modelo muy pequeno mediante datos sinteticos propios, con resultados reportados por el autor en pruebas informales: la aritmetica pasa de 2/16 a 15/16 y los problemas verbales de 3/10 a 10/10 frente a smollm2:135M en Ollama, a costa de un descenso en recall de hechos (de 11/16 a 6/16). Es un modelo de ventana de contexto de 8.192 tokens, solo en ingles y con un tamano de repositorio de 0,3 GB.

Conviene leerlo como una prueba de concepto de bajo coste computacional (puede ejecutarse en CPU) mas que como un modelo de proposito general: el propio autor advierte de que inventa detalles en temas abiertos y no debe confiarse en el para hechos, matematicas o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de SmolLM2-135M-Instruct (no se publican detalles adicionales de la variante) |
| Parametros totales | 134.515.008 (metadatos del Hub; 134,5M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (segun la model card) |
| Tipos de cuantizacion | GGUF en F16 segun la model card; no se listan otras cuantizaciones en el repositorio |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,3 GB); plantilla de chat ChatML y token de fin de turno `<|im_end|>` |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M-Instruct de Hugging Face (HuggingFaceTB), un transformer decoder-only denso de 135 millones de parametros. Sobre esa base, el autor aplica un proceso en tres fases: primero una modificacion de pesos que llama weight-space programming; despues un ajuste fino supervisado con ejemplos de chat, instrucciones, aritmetica y problemas verbales escritos por script especificamente para el proyecto; y por ultimo una mezcla (blend) de los pesos resultantes con los originales del modelo base. Segun los creditos de la model card, todas las ponderaciones fueron modificadas y las respuestas de "preservation" del dataset de entrenamiento fueron generadas por el propio modelo base.

No se publican detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF o DPO, ni la implementacion concreta de la tecnica de programacion en pesos. La unica indicacion cuantitativa del autor es que el ajuste se hizo con ejemplos del mismo tipo que las pruebas luego aplicadas, con redactados distintos. El repositorio esta etiquetado como `quantized`, por lo que el artefacto distribuido es una conversion GGUF del modelo ya modificado.

## Capacidades

- Generacion de texto conversacional en ingles: saludos, agradecimientos, despedidas y respuestas afectivas segun las pruebas del autor.
- Seguimiento de instrucciones en tareas cortas y de formato simple (8/10 en las pruebas del autor frente a 3/10 del base).
- Aritmetica elemental: 15/16 en la bateria del autor frente a 2/16 del original.
- Resolucion de problemas verbales aritmeticos sencillos: 10/10 en la bateria del autor.
- Memoria de un turno anterior dentro de la conversacion (7/8 en la prueba de "recuerda un mensaje previo").
- Soporte de conversacion mediante plantilla ChatML con el token `<|im_end|>` como fin de turno.
- Ejecucion local con Ollama (`ollama run rhyel/rhytex3:135M`).
- Capacidades NO cubiertas o no documentadas: vision, audio, tool calling o function calling, uso de agentes, razonamiento multi-paso, modo "pensamiento", multilingue (solo ingles) y generacion fiable de codigo.

## Casos de uso

- Prototipado de chatbots minimos en local: para validar una interfaz conversacional o un flujo de integracion antes de migrar a un modelo mayor, con 8.192 tokens de contexto y ejecucion en CPU sin GPU dedicada.
- Asistentes de formulario de un solo proposito: el modelo acierta en instrucciones breves y respuestas cortas en ingles, por lo que encaja como clasificador o generador de plantillas en tareas acotadas y bien especificadas.
- Generacion de datos sinteticos de aritmetica y problemas verbales: su mejora en aritmetica (15/16) y problemas verbales (10/10) lo hace util como generador de ejemplos para destilar en otros sistemas en entornos sin GPU.
- Bots de ayuda de un turno con memoria inmediata: la capacidad de recordar un mensaje anterior (7/8) permite conversaciones cortas de tipo FAQ con seguimiento de la pregunta previa.
- Educacion inicial en IA: el artefacto es pequeno (0,3 GB), distribuible y abre la puerta a experimentos sobre ajuste fino, conversion a GGUF y evaluacion propia con el dataset del autor.
- Respuestas de cortesia y enrutado dialogico: en tareas de saludo, cierre y reconocimiento de intencion el modelo supera al base segun el autor (14/16 frente a 11/16), por lo que puede servir como capa de salida en agentes mas grandes.
- Evaluacion comparativa de tecnicas de mejora en modelos minusculos: las pruebas del autor (conversacion, instrucciones, aritmetica, problemas verbales, hechos) ofrecen una bateria repetible para replicar o contestar sus resultados.

## Benchmarks y rendimiento

El autor publica una bateria de pruebas propias de preguntas cortas comparando contra smollm2:135M tal como se distribuye en Ollama, con respuestas greedy:

| Prueba | smollm2:135M | rhytex3:135M |
|---|---|---|
| Conversacion (saludos, gracias, despedidas, sentimientos) | 11/16 | 14/16 |
| Recuerda un mensaje anterior | 6/8 | 7/8 |
| Instrucciones | 3/10 | 8/10 |
| Aritmetica | 2/16 | 15/16 |
| Problemas verbales | 3/10 | 10/10 |
| Hechos | 11/16 | 6/16 |
| Respuestas bloqueadas en repeticion (de 18; menor es mejor) | 2 | 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte de que sus pruebas son pequenas, de preguntas cortas y que incluyen ejemplos del mismo tipo que los usados en el entrenamiento, por lo que el rendimiento en conversacion libre es inferior a lo que sugieren los numeros. Tambien se senala que el base obtiene mas en hechos porque su build de Ollama incluye un prompt de sistema y rhytex3 no.

## Requisitos de hardware

- VRAM estimada: por debajo de 1 GB para el artefacto F16 (el repositorio GGUF ocupa 0,3 GB). En cuantizaciones de 4 a 8 bits el peso de memoria queda muy por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM sirve sin problemas; tambien se puede ejecutar en CPU con llama.cpp u Ollama, sin necesidad de GPU dedicada.
- Cabe en GPU de consumo: si, incluidas RTX 3050, RTX 3060, RTX 4060, RX 6600 o iGPUs modernas; el cuello de botella no sera la memoria sino el ancho de banda y la latencia de procesos.
- Opciones de despliegue: Ollama (`ollama run rhyel/rhytex3:135M`) y llama.cpp por tratarse de GGUF; el tag `endpoints_compatible` del Hub indica compatibilidad con la API de endpoints de Inferencia. vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponible; al ser un modelo de 134,5M en F16, la inferencia es de pocos milisegundos por token en GPU y decenas en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fortaleza principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rhytex3-135M | 134,5M | 8.192 | Aritmetica, instrucciones y problemas verbales (bateria del autor) | Apache 2.0 | Hugging Face (GGUF), Ollama |
| SmolLM2-135M-Instruct | 135M | 8.192 | Base original; mejor recall de hechos en las pruebas del autor (11/16) | Apache 2.0 | Hugging Face, Ollama |
| SmolLM2-360M-Instruct | 360M | No disponible en la informacion proporcionada | Mayor capacidad general por tamano | Apache 2.0 | Hugging Face, Ollama |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la informacion proporcionada | Multilingue y contexto mayor (no verificado) | Apache 2.0 | Hugging Face, Ollama |

No se dispone de datos publicados de benchmarks estandar que permitan comparar numericamente rhytex3 con estas alternativas; la unica comparativa reproducible es la tabla del autor frente a smollm2:135M.

## Limitaciones y advertencias

- Riesgo alto de alucinacion: el propio autor afirma que el modelo inventa detalles en temas abiertos y que no debe confiarse en el para hechos, matematicas ni codigo, pese a sus buenos resultados en aritmetica de prueba.
- Perdida de recall de hechos: cae a 6/16 frente a 11/16 del base, atribuido por el autor al ajuste con ejemplos de conversacion y aritmetica.
- Sobreajuste a la bateria de pruebas: los ejemplos de entrenamiento incluyen el mismo tipo de preguntas que las pruebas, con enunciados distintos, de modo que las puntuaciones publicadas sobreestiman el comportamiento en conversacion libre.
- Solo ingles: el campo `language: en` y el aviso explicito del autor limitan su uso a ese idioma; no hay soporte multilingue documentado.
- Contexto corto para tareas complejas: 8.192 tokens, suficiente para chat corto pero no para documentos extensos ni agentes de largo horizonte.
- Sin tool calling, sin capacidades de agente, sin vision ni audio documentadas.
- Reproducibilidad limitada: no se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni la tecnica de weight-space programming; las metricas provienen solo del autor.
- Adopcion nula en el momento de la consulta: 0 descargas y 0 likes en Hugging Face, sin validacion independiente.
- Licencia Apache 2.0: permite uso comercial y modificado; sin embargo, el dataset de ajuste y la tecnica de intervencion en pesos no se publican con su licencia propia, lo que conviene verificar antes de uso en produccion.
- El build de Ollama de rhytex3 no incluye prompt de sistema, a diferencia del de smollm2:135M; los resultados pueden variar segun la configuracion del entorno de ejecucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rhyelr/rhytex3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Ejecucion en Ollama: `ollama run rhyel/rhytex3:135M`
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
