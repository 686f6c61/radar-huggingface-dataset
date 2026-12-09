# TheRiverbed/Quarry

## Resumen

Quarry es un modelo de lenguaje de 4.022 millones de parametros, ajustado mediante LoRA a partir de Qwen/Qwen3-4B-Instruct-2507, desarrollado por TheRiverbed. Su proposito es especializado y acotado: lee el registro de un dia de la vida de una persona (una entrada de diario, un chat, la transcripcion de una nota de voz o una carta) y devuelve un JSON estructurado con los elementos que podrian ser relevantes: personas, lugares, promesas e identidad. El autor denomina a esas entidades "stones".

El modelo forma parte de la infraestructura de the Riverbed, un entorno autoalojado para companeros de IA que se ejecuta en el ordenador del usuario. Quarry se descarga tras la instalacion y se ejecuta durante la noche en local, de modo que los datos del dia nunca salen del equipo. Esta orientado a la extraccion de informacion y a la construccion de grafos de conocimiento, no a la conversacion general.

La relevancia del modelo reside en su enfoque de privacidad por diseno y en su tamano reducido, que permite inferencia en CPU. Se distribuye unicamente como GGUF cuantizado en 8 bits (4,0 GB) y esta afinado para las instrucciones de lectura propias de Riverbed; con otras instrucciones se comporta como un modelo pequeno generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507), ajuste fino con LoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | minimo recomendado de 16.384 tokens (segun la model card) |
| Tipos de cuantizacion | GGUF Q8_0 (unico archivo publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quarry-v1.2-q8_0.gguf, 4,0 GB) |

## Arquitectura y entrenamiento

Quarry hereda la arquitectura transformer decoder-only de Qwen3-4B-Instruct-2507, con 4.022 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA utilizando unos pocos cientos de ejemplos de un dia y sus "stones", revisados manualmente. Los ejemplos de entrenamiento son privados y no se han publicado. El modelo esta afinado especificamente para las instrucciones de lectura de Riverbed y rinde mejor con ellas; con otras instrucciones funciona como un modelo pequeno convencional.

El entrenamiento se orienta a una tarea de extraccion estructurada: dada una entrada de texto libre, generar JSON con una lista de elementos, cada uno con un tipo, una etiqueta corta y una linea de detalle. Antes del lanzamiento se realizo una evaluacion de fuga de datos: el modelo proceso 143 dias ficticios con formatos diversos (exportaciones de chat, diarios, registros de Discord, cartas, notas de voz) y se comprobo que no aparecieron nombres, lugares ni frases del material de entrenamiento, ni siquiera tras intentos repetidos de extraer cadenas privadas.

## Capacidades

- Extraccion de informacion estructurada: convierte texto narrativo o conversacional en JSON con entidades tipadas (personas, lugares, promesas, identidad).
- Generacion de texto y comprension lectora en ingles sobre documentos de un solo dia.
- Salida en formato JSON con campos definidos: tipo, etiqueta corta y linea de detalle por entidad.
- Buen rendimiento en identificacion de nombres de personas y lugares: en una prueba con los dias de 14 personas desconocidas, todas las personas y lugares mencionados estaban realmente presentes en el texto.
- Comportamiento conservador: tiende a omitir elementos antes que inventarlos; las menciones unicas pueden no convertirse en "stones", mientras que las personas relevantes reaparecen.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Procesamiento nocturno de diarios personales en local: Quarry lee la entrada del dia y extrae personas, lugares y promesas en JSON, que se encolan para revision del usuario antes de incorporarse a su grafo personal. Es adecuado porque corre en CPU en 10-30 segundos por dia y no requiere GPU.
- Construccion de grafos de conocimiento personales: los "stones" extraidos alimentan una base de entidades y relaciones que el usuario valida manualmente, aprovechando la fortaleza del modelo en nombres y lugares.
- Extraccion de entidades de transcripciones de notas de voz: a partir del texto transcrito, el modelo identifica interlocutores y ubicaciones mencionadas, con la ventaja de que el dato no abandona el equipo.
- Analisis de exportaciones de chat (Discord, mensajeria): el modelo procesa conversaciones multi-turno y extrae las entidades relevantes del dia, aunque con tendencia a omitir menciones unicas.
- Procesamiento de cartas y correspondencia: lectura de documentos epistolares para identificar remitentes, lugares y compromisos adquiridos, con salida estructurada lista para indexar.
- Pipeline de revision con intervencion humana: cualquier sugerencia del modelo pasa por una cola de revision antes de incorporarse al sistema, lo que mitiga el riesgo de errores en la linea de detalle (por ejemplo, atribuir una relacion de pareja no explicitada).
- Despliegue en entornos con requisitos estrictos de privacidad: al ejecutarse con llama.cpp en el propio ordenador, es apto para casos en los que enviar datos a la nube no es aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta una prueba cualitativa: sobre los dias de 14 personas desconocidas, todas las personas y lugares nombrados por el modelo estaban realmente presentes en el texto. Tambien se menciona una evaluacion de fuga con 143 dias ficticios sin que se detectaran cadenas del entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el unico archivo publicado es GGUF Q8_0 de 4,0 GB, por lo que se necesita en torno a esa cifra mas el espacio para el contexto (16.384 tokens recomendados).
- Ejecucion en CPU: soportada, con latencias declaradas de 10 a 30 segundos por dia procesado.
- GPU: no se especifican modelos recomendados; el autor indica que funciona en tarjeta grafica sin detallar cuales. Cualquier GPU consumer con 6-8 GB de VRAM o mas deberia poder alojar el archivo Q8_0 con contexto amplio.
- Opciones de despliegue: cualquier runner basado en llama.cpp (llama-server, LM Studio, Ollama). El propio Riverbed gestiona la ejecucion de forma automatica.
- Contexto: se recomienda un minimo de 16.384 tokens.
- Throughput y latencia en GPU: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Quarry (TheRiverbed) | 4.022 M | 16.384 recomendado | Extraccion de informacion / grafo personal | Apache 2.0 | GGUF Q8_0 |
| Qwen3-4B-Instruct-2507 (base) | 4.000 M aprox. | no disponible en la informacion | Generacion general, instrucciones | Apache 2.0 | safetensors, GGUF |
| Alternativas especializadas en extraccion de entidades | no disponible | no disponible | Extraccion de informacion | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre Quarry y otros modelos de extraccion de informacion en la informacion proporcionada.

## Limitaciones y advertencias

- Punto debil documentado en la linea de detalle: el modelo a veces infiere relaciones no explicitas (por ejemplo, "pareja romantica" cuando el texto no lo indica) o atribuye incorrectamente la pertenencia de un objeto.
- Tendencia a la omision: las menciones unicas pueden no convertirse en "stones"; el autor lo presenta como comportamiento conservador, pero implica posibles falsos negativos.
- Especializacion estrecha: esta afinado para las instrucciones de lectura de Riverbed; con otras instrucciones se degrada a un modelo pequeno generico.
- Solo ingles: no se documenta soporte de otros idiomas.
- Riesgo de alucinacion: aunque el autor reporta bajo indice de invencion en nombres y lugares, la linea de detalle puede contener inferencias no sustentadas.
- Dependencia de revision humana: el diseno asume una cola de revision; no debe usarse para incorporar datos automaticamente sin validacion.
- Datos de entrenamiento privados: no es posible auditar la composicion del dataset, aunque se realizo una evaluacion de fuga antes del lanzamiento.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantias ni soporte.
- Ausencia de benchmarks publicos: no hay evidencia cuantitativa estandar para comparar su calidad con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheRiverbed/Quarry
- Proyecto Riverbed: https://theriverbed.org
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
