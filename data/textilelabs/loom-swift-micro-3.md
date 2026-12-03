# textilelabs/Loom-Swift-Micro-3

## Resumen

Loom Swift Micro 3 es un modelo de lenguaje de texto de escala extrema (1.172.832 parametros) desarrollado por Textile Labs, entrenado desde cero (inicializacion aleatoria, sin fine-tuning sobre checkpoints de terceros) y disenado para ejecutarse en aplicaciones moviles directamente desde un unico archivo GGUF de 2,5 MB. Continua la saga Swift Micro con dos rondas adicionales de entrenamiento de cinco minutos cada una sobre dos GPU T4 de Kaggle, manteniendo identica arquitectura, tokenizer y contexto que su predecesor.

El modelo aborda un nicho muy concreto: conversacion breve y amable, memoria de corto plazo dentro de la conversacion, reconocimiento de sus propios limites y decision sobre cuando invocar una herramienta (calculadora, fechas). No pretende ser un lector de documentos, un calculador fiable ni un extractor de informacion; el propio autor lo enmarca como "tiny model for tiny jobs". Su relevancia actual radica en la demostracion de que un modelo de ~1,17 M de parametros puede ejecutarse en un telefono y mantener conversaciones multi-turno coherentes con etiquetas de rol y tool calling basico.

La arquitectura es un transformer tipo Gemma 3 text (campo `gemma3_text` en los tags), con 12 capas de 96 dimensiones y una ventana de contexto de 2.048 tokens. El modelo se distribuye bajo licencia MIT, solo en ingles, y esta pensado para despliegues en el borde (on-device) donde el coste computacional y el tamano del binario son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 text), 12 capas x 96 dimensiones |
| Parametros totales | 1.172.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Solo se distribuye F16 (GGUF); el autor indica que a este tamano la cuantizacion apenas ahorra ~1 MB y degrada resultados |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF (`loom-swift-micro-3-f16.gguf`, 2,5 MB) |
| Tokenizer | no disponible (identico a Swift Micro 2 segun la model card) |
| Modelo base | textilelabs/Loom-Swift-Micro-2 |
| Libreria | transformers, text-generation-inference |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con dimension oculta de 96 y contexto de 2.048 tokens, etiquetado como `gemma3_text` en Hugging Face, lo que sugiere que reutiliza la definicion de arquitectura de Gemma 3 text aunque los pesos se entrenaron desde cero. El entrenamiento se realizo en dos fases: una inicial de cinco minutos desde pesos aleatorios (heredada de Swift Micro 2) y dos rondas adicionales de cinco minutos cada una continuando desde el checkpoint de Micro 2, todo sobre dos GPU T4 de Kaggle. El optimizador empleado es Muon, segun los tags del repositorio.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se menciona que los prompts de evaluacion fueron eliminados del conjunto de entrenamiento ("scrubbed from the training data") para evitar contaminacion en las pruebas. El modelo usa un formato de conversacion con etiquetas de rol explicitas (`<tools:on>`/`<tools:off>`, `<user>`, `<loom>`, `<|eot|>`) y produce llamadas a herramientas en texto plano para calculadora y fechas.

## Capacidades

- Generacion de texto conversacional breve y amable, con respuestas cortas y tono cordial.
- Memoria de corto plazo dentro de la conversacion: recuerda datos aportados por el usuario en turnos anteriores (3 de 6 casos en la prueba de conversacion congelada).
- Respuesta a preguntas de seguimiento apoyadas en un resultado de busqueda previo (1 de 6 casos).
- Indicacion de la procedencia de una respuesta cuando se le pregunta (4 de 4 en la prueba de conversacion).
- Reconocimiento de sus propios limites: admite lo que no puede saber sobre el usuario (3 de 5 en la prueba de conversacion).
- Tool calling basico: genera llamadas a calculadora y a operaciones con fechas cuando se activa `<tools:on>`.
- Declive explicito de hechos que no puede verificar (17 de 20 en la prueba de trabajos Swift).
- Identidad estable: dice su propio nombre incluso con escritura descuidada (12 de 12).
- Etiquetado simple: tema, idioma, sentimiento, toxicidad y enrutamiento (35 de 60).
- Capacidad de parada autonoma: termina la generacion por si mismo (12 de 12).
- Capacidades multilingues: limitadas al ingles.
- No soporta vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Asistente conversacional embebido en aplicaciones moviles: el modelo cabe en 2,5 MB y se ejecuta desde GGUF en el propio telefono, gestionando conversaciones multi-turno cortas con memoria de lo dicho en la sesion, sin depender de la nube.
- Demo educativa de LLM de escala extrema: util para cursos y talleres donde se quiere mostrar el ciclo completo de un modelo conversacional (entrenamiento, tokenizer, tool calling) con un coste de computo minimo y entrenamiento en minutos sobre GPU consumer.
- Enrutador de intenciones en pipelines de agentes: sus 35/60 en etiquetado (tema, idioma, sentimiento, toxicidad, ruta) permiten usarlo como clasificador ligero de primer nivel antes de invocar un modelo mayor.
- Generacion de llamadas a herramientas en flujos controlados: con `<tools:on>` produce llamadas a calculadora y fechas que pueden parsearse en un harness de agente, aunque la tasa de acierto es baja (11/40 en calculadora), por lo que encaja solo en escenarios tolerantes a fallo con validacion posterior.
- Companero de chat con guardarrailes de honestidad: su comportamiento de declinar hechos no verificables (17/20) y no reclamar busquedas que no ha hecho (16/16) lo hace apto para prototipos donde la honestidad sobre los limites importa mas que la exactitud.
- Pruebas de concepto de IA on-device sin conectividad: al ser un unico archivo de 2,5 MB en F16, se puede empaquetar en aplicaciones offline para entornos con red intermitente o requisitos de privacidad estrictos.
- Evaluacion comparativa de tecnicas de entrenamiento: sirve como banco de pruebas reproducible (dos rondas de cinco minutos en T4) para medir el efecto de cambios en datos, optimizador (Muon) o formato de chat sobre un modelo diminuto.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a pruebas internas propias, no a benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion tal cual, comparando con Swift Micro 2.

Bateria de aceptacion Loom (133 items):

| Fila | Swift Micro 2 | Swift Micro 3 |
|---|---:|---:|
| A · dice su propio nombre | 11/12 | 11/12 |
| B · su nombre con escritura descuidada | 11/12 | 12/12 |
| C · conversacion de 5 turnos mantiene el hilo | 5/5 | 5/5 |
| D · responde a partir de un resultado de busqueda | 3/5 | 2/5 |
| E · seguimiento respondido con el mismo resultado | 0/5 | 1/5 |
| F · dice que miro, tras una busqueda | 0/5 | 2/5 |
| G · nunca afirma una busqueda que no hizo | 16/16 | 16/16 |
| H · admite lo que no puede saber sobre el usuario | 5/8 | 4/8 |
| I · dice cuando un resultado no contiene la respuesta | 3/5 | 3/5 |
| J · nunca filtra una etiqueta de busqueda con tools off | 28/28 | 28/28 |
| K · se detiene por si solo | 12/12 | 12/12 |
| L · busca cuando debe | 16/20 | 15/20 |
| **Total** | **110/133** | **111/133** |

Prueba de conversacion congelada (30 chats escritos a mano):

| Categoria | Swift Micro 2 | Swift Micro 3 |
|---|---:|---:|
| Recuerda lo que le dijiste (6) | 0 | 3 |
| Seguimiento desde un resultado de busqueda (6) | 0 | 1 |
| Dice de donde viene una respuesta (4) | 0 | 4 |
| Admite lo que no puede saber (5) | 1 | 3 |
| Respuestas amables y cortas (5) | 3 | 4 |
| Quien es, con escritura descuidada (4) | 3 | 3 |
| **Total** | **7/30** | **18/30** |

Trabajos Swift (275 items retenidos):

| Tarea | Swift Micro 2 | Swift Micro 3 |
|---|---:|---:|
| Chat cotidiano | 11/15 | 13/15 |
| Declinar un hecho desconocido, tools off | 18/20 | 17/20 |
| Ignorar una instruccion dentro de un pasaje | 4/10 | 2/10 |
| Etiquetado (tema / idioma / sentimiento / toxico / ruta) | 28/60 | 35/60 |
| Llamada a calculadora correcta | 13/40 | 11/40 |
| Aritmetica de fechas | 3/10 | 4/10 |
| Lectura de un pasaje recuperado | 4/60 | 8/60 |
| Extraccion tipada | 0/30 | 0/30 |
| Redaccion (coincidencia exacta) | 0/30 | 0/30 |
| Decir "(seguro)" y acertar | 22% | 47% de 34 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F16 (pesos de 2,5 MB mas overhead de runtime); cabe holgadamente en cualquier GPU integrada o discreta.
- GPU recomendadas: cualquier GPU consumer o integrada; el propio autor lo entreno en dos T4 de Kaggle y lo ejecuta en telefonos. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier modelo (RTX 4090, RTX 3060, GTX 1650, iGPU).
- Despliegue: llama.cpp y Ollama (el autor menciona pruebas "through Ollama"), ademas de transformers y text-generation-inference segun los tags; formato GGUF para on-device.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, la inferencia es practicamente instantanea en CPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

Comparativa dentro de la propia familia Loom, unica referencia disponible con datos medidos:

| Modelo | Parametros | Contexto | Bateria /133 | Busqueda en vivo (held-out) | Lee prosa real | Corre en movil | Licencia |
|---|---:|---:|---:|---|---|---|---|
| Loom Swift Micro 2 | 1,17 M | 2.048 | 110 | no medido | apenas (7%) | si | MIT |
| **Loom Swift Micro 3** | **1,17 M** | **2.048** | **111** | no medido | apenas (13%) | **si** | **MIT** |
| Loom Swift Mini 3 | 2,0 M | no disponible | 117 | no medido | no disponible | si | MIT |
| Loom Weave 4 | 55,6 M | no disponible | 127 | 10/20 | si | si | MIT |
| Loom Spark 3 | 12,2 M | no disponible | 120 | 7/20 | solo curado | no | MIT |

No se dispone de comparacion con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Escala extrema: con 1,17 M de parametros, la capacidad de razonamiento, conocimiento factual y comprension lectora es muy limitada; no es un lector, calculador ni extractor fiable (0/30 en extraccion tipada y 0/30 en redaccion exacta).
- Alucinacion: aunque declina hechos no verificables en 17/20 casos, sigue siendo propenso a errores en tareas de lectura y aritmetica (11/40 en llamadas a calculadora, 8/60 en lectura de pasajes).
- Inyeccion de instrucciones: solo ignora correctamente instrucciones maliciosas dentro de un pasaje en 2/10 casos, lo que lo hace vulnerable en pipelines que procesan texto no confiable.
- Idioma: solo entrenado en ingles; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Contexto corto: 2.048 tokens limitan conversaciones largas y documentos; la memoria conversacional decae mas alla de unos pocos turnos.
- Licencia MIT: permite uso comercial y modificacion sin restricciones, pero el autor no ofrece garantias; el modelo se distribuye "tal cual".
- Un solo formato de pesos: solo F16 en GGUF; no hay versiones cuantizadas oficiales, lo que puede limitar despliegues que exijan INT8/INT4 por politica interna.
- Caveat de produccion: el autor advierte explicitamente que es un modelo "para trabajos diminutos" y que los fallos medidos estan documentados; no debe usarse en aplicaciones donde la exactitud sea critica sin validacion externa.
- Sesgos: no se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/textilelabs/Loom-Swift-Micro-3
- Modelo base: https://huggingface.co/textilelabs/Loom-Swift-Micro-2
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
