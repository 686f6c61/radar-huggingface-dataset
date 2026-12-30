# Skelletunes/draw-seven-qwen3-4b-smoke-MLC

## Resumen

draw-seven-qwen3-4b-smoke-MLC es un ajuste fino (fine-tune) de Qwen/Qwen3-4B publicado por el usuario Skelletunes, orientado a un unico dominio: Magic: The Gathering y, en concreto, el simulador de solitario (goldfish) draw-seven. El modelo recibe texto de cartas y lo traduce al formato de efectos JSON que consume el simulador (documentado en docs/CARD_SCHEMA.md), y analiza mazos de Commander devolviendo una estructura con bracket, lineas de victoria, velocidad, recuento de roles frente al bracket y recomendaciones.

El ajuste se realizo sobre objetivos verificados manualmente o por el propio simulador, lo que convierte al modelo en un componente de extraccion estructurada dentro de un pipeline, no en un asistente conversacional general. La relevancia es acotada pero clara para el nicho: sustituir o asistir a los lectores de cartas basados en reglas de draw-seven a la hora de convertir texto de carta en una representacion numerica evaluable.

Con un total de 0 descargas y 0 me gusta en el momento de la consulta y una ejecucion de entrenamiento de unos 90 segundos segun la model card, se trata de un artefacto experimental ("smoke") mas que de un modelo de produccion. La model card no documenta idiomas, arquitectura detallada ni entrenamiento adicional, por lo que la ficha se limita a lo verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (heredada de Qwen/Qwen3-4B); detalles de capas y atencion no disponibles |
| Parametros totales | 4B (heredados de Qwen3-4B; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el sufijo "MLC" del identificador sugiere compilacion para MLC LLM, pero no hay ficha de cuantizacion publicada |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el identificador incluye MLC; no se detalla el peso) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. Sobre esa base se aplico un fine-tune especifico de dominio cuyo objetivo es el formateo de cartas en el esquema JSON de draw-seven y el analisis estructurado de mazos Commander. La model card no indica la composicion del dataset, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO; tampoco se documentan innovaciones tecnicas del ajuste.

El unico dato de entrenamiento disponible es el bloque de metricas del entrenador, que reporta un tiempo de ejecucion (`train_runtime`) de 89,9364 segundos, lo que es coherente con un ajuste muy breve de tipo smoke test. La evaluacion se realizo sobre cartas y mazos reservados (held-out), con supervisores verificados manualmente o por el simulador. No se han publicado resultados de benchmarks en la informacion disponible.

## Capacidades

- Generacion de JSON estructurado que describe el efecto de una carta de Magic en el esquema de draw-seven: contadores, fichas, palabras clave, tipos, potenciadores ("anthem", "pump") y disparadores ("etb", "cast", "hit", "end").
- Analisis de mazos Commander: devuelve un objeto con `bracket`, `wins`, `speed`, `counts`, `vs_bracket` y `advice`.
- Reconocimiento de lineas de victoria (`win_line_recall`) y velocidad estimada del mazo por turnos (t6, t8, t10).
- Recuento de roles del mazo (interaccion, removal, ramp, draw, tierras) y comparacion con las expectativas del bracket.
- Generacion de recomendaciones textuales sobre el mazo.
- Capacidad de rechazar entradas invalidas devolviendo un campo `error` en JSON (por ejemplo, mazos con numero de cartas incorrecto).
- Soporte de tool calling, modo de razonamiento extendido ("thinking"), vision, audio y agentes multi-paso: no disponible; el ajuste no los documenta y el comportamiento observado es el de un formateador de un solo turno.

## Casos de uso

- Lectura automatica de cartas nuevas para draw-seven: enviar el texto de cada carta al modelo para obtener su representacion JSON en el esquema de efectos, y validar despues con el simulador. Es el caso de uso principal y para el que se diseno el ajuste.
- Enriquecimiento de bases de datos de cartas: poblar un indice con campos estructurados (fichas, contadores, palabras clave) a partir del texto impreso, como paso previo a una simulacion.
- Analisis de mazos de Commander en herramientas de terceros: alimentar un panel que muestre bracket estimado, recuentos de roles y velocidad, sin escritura manual de reglas.
- Control de calidad de listas de mazo: detectar listas incompletas o mal formateadas gracias a la respuesta con `error` cuando el numero de cartas no coincide con las 100 exigidas.
- Generacion de sugerencias de ajuste de mazo: obtener avisos sobre desequilibrios, por ejemplo tierras bajas frente al bracket, como punto de partida para recomendaciones al jugador.
- Experimentacion comparativa de lectores de cartas: usar el modelo junto a los lectores basados en texto y a Qwen3-4B sin ajustar para medir que preprocesado mejora la cobertura del esquema.
- Pruebas de regresion de pipelines de extraccion: como el entrenamiento fue muy corto, sirve para detectar roturas de formato introducidas al cambiar el esquema JSON.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre cartas y mazos reservados:

| Tarea | Metrica | Lectores de texto | Qwen3-4B sin ajustar | Ajustado |
|---|---|---|---|---|
| card | f1 | 0.0 | 0.0 | 0.0 |
| card | matters_accuracy | 0.667 | 0.667 | 0.667 |
| card | parsed | 1.0 | 0.667 | 1.0 |
| card | precision | 0.0 | 0.0 | 0.0 |
| card | recall | 0.0 | 0.0 | 0.0 |
| deck | bracket_accuracy | – | 0.167 | 0.0 |
| deck | bracket_calls | – | 0.075 | 0.0 |
| deck | parsed | – | 0.833 | 0.833 |
| deck | turn8_error | – | 0.154 | 0.122 |
| deck | win_line_recall | – | 0.5 | 0.0 |

Lectura de los datos: el ajuste aumenta la tasa de analisis sintacticamente valido en cartas (de 0,667 a 1,0) pero no mejora precision ni recall (ambas en 0,0), por lo que las cartas se parsean sin extraer los efectos correctos. En mazos, la validez estructural se mantiene en 0,833, el error de velocidad en el turno 8 mejora ligeramente (0,154 a 0,122), pero la precision del bracket cae a 0,0, el modelo ajustado no emite llamadas de bracket y el recall de lineas de victoria pasa de 0,5 a 0,0. En las muestras publicadas, Qwen3-4B sin ajustar devuelve objetos `{}` para las cartas, mientras el ajustado genera estructuras detalladas; sin embargo, en los ejemplos de cartas aparecen campos y valores dudosos (contadores negativos, claves no presentes en todas las cartas), lo que explica el f1 de 0,0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia basada en el tamano de Qwen3-4B, en cuantizacion BF16 se necesitarian aproximadamente 8-9 GB solo de pesos; en cuantizaciones de 8 bits unos 4-5 GB y en 4 bits unos 2,5-3 GB, mas la cache KV.
- GPUs recomendadas: no especificadas por el autor. Un modelo de 4B en cuantizacion reducida deberia caber en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4070 con 8-12 GB, y en BF16 en GPUs de centro de datos (A100, H100) sin problema.
- Cabe en GPU de consumo: si, al tratarse de un 4B; las cifras exactas no estan documentadas.
- Opciones de despliegue: el sufijo MLC del identificador apunta a MLC LLM; no hay informacion sobre conversiones a GGUF, vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card proporciona directamente la comparacion contra el modelo base sin ajustar y contra los lectores de cartas basados en texto de draw-seven, que es la unica referencia documentada. No hay informacion sobre otros fine-tunes comparables de Qwen3-4B para Magic: The Gathering.

| Modelo | Parametros | Contexto | Tarea | Metricas relevantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| draw-seven-qwen3-4b-smoke-MLC | 4B (base Qwen3) | no disponible | Lectura de cartas y analisis de mazos Commander en JSON | card parsed 1.0, f1 0.0; deck parsed 0.833, bracket_accuracy 0.0, turn8_error 0.122 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B (stock) | 4B | no disponible en esta ficha | Proposito general | card parsed 0.667, f1 0.0; deck parsed 0.833, bracket_accuracy 0.167, win_line_recall 0.5 | Apache 2.0 | Hugging Face |
| Lectores de texto de draw-seven | no aplica (basados en reglas) | no aplica | Lectura de cartas | card parsed 1.0, matters_accuracy 0.667, f1 0.0 | no disponible | Repositorio draw-seven en GitHub |

## Limitaciones y advertencias

- Calidad de extraccion muy baja: f1, precision y recall de lectura de cartas son 0,0. El modelo produce JSON valido pero el contenido no se corresponde con el efecto real de la carta. No es apto para uso sin validacion manual o por el simulador.
- Regresiones frente al modelo base: bracket_accuracy cae de 0,167 a 0,0, bracket_calls de 0,075 a 0,0 y win_line_recall de 0,5 a 0,0. El ajuste empeora tareas que la base resolvia parcialmente.
- Riesgo de alucinacion alto en el dominio: los ejemplos de muestras incluyen campos inventados o no presentes en el esquema de forma consistente, y valores atipicos como contadores negativos en cartas que no los tienen.
- Entrenamiento extremadamente corto (unos 90 segundos segun `train_runtime`), por lo que no debe interpretarse como un modelo final; el nombre "smoke" indica una prueba de humo.
- Idioma y contexto no documentados: no hay informacion sobre idiomas soportados ni longitud de contexto, por lo que la entrada de listas de mazo largas no esta garantizada.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, pero el contenido y la terminologia de Magic: The Gathering estan sujetos a la politica de contenido de fans de Wizards of the Coast; la model card indica que es contenido no oficial y no aprobado por Wizards, lo que condiciona la distribucion de contenido derivado.
- Uso comercial: la licencia Apache 2.0 permite uso comercial de los pesos, pero la combinacion con propiedad intelectual de Wizards requiere revision legal propia.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento extendido; el comportamiento observado es de un turno y salida JSON.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Skelletunes/draw-seven-qwen3-4b-smoke-MLC
- Repositorio draw-seven: https://github.com/AidanPlayfair/draw-seven
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Esquema de efectos de cartas: docs/CARD_SCHEMA.md dentro del repositorio draw-seven
