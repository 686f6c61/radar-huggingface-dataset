# SpiritKing/VISION-Ornith-1.5-9B-Mature-GGUF

## Resumen

VISION-Ornith-1.5-9B es un adaptador LoRA (PEFT) en formato GGUF cuantizado que convierte el modelo base `ornith-ai/Ornith-1.5-9B` en un asistente de escritorio que se ejecuta íntegramente en la máquina del usuario. Lo desarrolla SPIRIT ORG (publicado bajo el usuario de Hugging Face `SpiritKing`) y su objetivo es enseñar a un modelo causal de 9 000 millones de parámetros cuatro habilidades concretas: invocar 27 herramientas de escritorio (clima, bolsa, criptomonedas, ficheros, búsqueda de código, renderizado de UI, control de ventanas y portapapeles, temporizadores, estado del sistema), escribir y reparar código en Python y otros lenguajes, razonar paso a paso en problemas de matemáticas y lógica, y responder en forma hablada para el modo voz de la aplicación.

El adaptador se reentrena automáticamente cada día en la capa gratuita de GPU T4 de Kaggle con un presupuesto fijo de 4,2 horas, y solo sustituye al adaptador vigente si no empeora una puerta de evaluación fija. Esta variante concreta añade un 10 % de ficción para adultos (500 filas etiquetadas con nivel de intensidad 0-1 en 9 categorías) al conjunto de entrenamiento, con 45 prompts de evaluación reservados que nunca entran en el entrenamiento.

Su relevancia ahora mismo es doble: por un lado, demuestra un flujo de entrenamiento continuo de bajo coste (actualización diaria verificada por puerta de calidad); por otro, es un caso claro de adaptador que hereda la licencia MIT del modelo base y se publica como pesos cuantizados listos para inferencia local, sin necesidad de reentrenar nada. La información pública disponible es escasa: descargas y likes a cero, sin paper ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo causal decoder-only; pesos distribuidos en GGUF cuantizado |
| Parametros totales | 9B en el modelo base `ornith-ai/Ornith-1.5-9B`; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (niveles concretos no disponibles) |
| Idiomas soportados | Inglés (etiqueta `language: en`; el campo de idiomas de HF figura como no disponible) |
| Licencia | MIT, heredada del modelo base |
| Formato de pesos | GGUF (repositorio de cuantización); adaptador original en PEFT/LoRA |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre un transformer causal decoder-only de 9 000 millones de parámetros. El adaptador se entrenó con QLoRA (el tag `qlora` figura en el repositorio) en 2× T4 con unas pocas horas de cómputo diarias, dentro de un ciclo de aprendizaje continuo. La mezcla de datos se regenera cada día con estos componentes: currículo de código y razonamiento (~690 filas, con Evol-Instruct, Magicoder, GSM8K y MATH-500), voz (~89 filas para la forma de respuesta hablada, robustez frente a erratas de ASR e intenciones habladas), llamadas a herramientas y forma de código (~61 filas con llamadas explícitas a las 27 herramientas), replay de 200 filas del dataset publicado para evitar olvido catastrófico y realimentación de telemetría (0 filas hasta que se publique la app). Cada candidato se valida antes de entrar en el pool (por ejemplo, el código Python se parsea con `ast`).

La variante «Mature» añade 500 filas de ficción para adultos con procedencia registrada por fila (`source`, `license`) y evaluación retenida de 45 prompts. El modelo base emite razonamiento envuelto en etiquetas think antes de la respuesta, y las llamadas a herramientas aparecen en un formato XML propio con `tool_call`, `function` y `parameter`, aunque también se acepta un formato JSON. El adaptador solo sustituye al anterior si la puntuación en la puerta de evaluación no empeora.

## Capacidades

- Llamada a herramientas y function calling con 27 herramientas de escritorio: clima, bolsa, cripto, ficheros, búsqueda de código, renderizado de UI, control de ventanas y portapapeles, temporizadores y estado del sistema.
- Escritura y reparación de código en Python y otros lenguajes.
- Razonamiento paso a paso en matemáticas y lógica, con el razonamiento envuelto en etiquetas think antes de la respuesta.
- Respuesta en forma hablada para el modo voz: frases cortas, sin Markdown y con números escritos tal como se pronuncian.
- Modo de llamada a herramientas en dos formatos aceptados: XML con `tool_call`/`function`/`parameter` y estilo JSON.
- Generación de ficción en 9 categorías (gótico, noir, ficción oscura, thriller, violencia/acción, romance, literaria, fantasía/ciencia ficción e histórica).
- Robustez frente a erratas de reconocimiento automático del habla (ASR) en el componente de voz.
- Capacidades multilingües: no disponibles; el modelo está entrenado en inglés.

## Casos de uso

- Asistente de escritorio local con control de ventanas y portapapeles: el adaptador se entrenó explícitamente para las 27 herramientas de VISION, de modo que un bucle de agente puede invocar `get_weather`, leer el estado del sistema o consultar la bolsa sin salir de la máquina del usuario.
- Búsqueda de código en un repositorio local: la combinación de la herramienta de búsqueda de código y la capacidad de reescribir código permite localizar una función y proponer un parche que el usuario revisa y aplica en su editor.
- Reparación de errores de Python: con el currículo de código (Magicoder, Evol-Instruct) y la validación por `ast`, el modelo puede recibir un traceback y devolver una corrección estructurada.
- Resolución guiada de problemas de matemáticas: el razonamiento en etiquetas think y el entrenamiento con GSM8K y MATH-500 hacen útil al modelo como tutor que muestra los pasos antes de dar el resultado.
- Interfaz por voz de un asistente personal: las ~89 filas de voz enseñan al modelo a responder en frases cortas, sin Markdown y con números pronunciables, lo que encaja con un pipeline de texto a voz sin postprocesado.
- Generación asistida de ficción temática: las 500 filas de ficción con nivel de intensidad permiten generar borradores en categorías concretas (noir, gótico, thriller) con control aproximado de tono.
- Agente multi-paso con función de temporizador y estado del sistema: el modelo propone acciones y explica el plan, mientras la aplicación aplica los permisos; es el caso de uso previsto (propone, no ejecuta).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica únicamente que existe una puerta de evaluación fija con la que se comparan los adaptadores candidatos cada día, pero no se publican puntuaciones por categoría (MMLU, HumanEval, GSM8K u otras). El propio autor advierte de que la evaluación es «deliberadamente poco halagüeña» y consiste en una prueba de humo sobre un conjunto fijo pequeño, no una encuesta exhaustiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Como referencia por tamaño del modelo base (9B), la inferencia en GGUF suele requerir del orden de 5-6 GB en cuantizaciones de 4 bits, 7-8 GB en 5 bits y 10-11 GB en 8 bits; estas cifras son estimaciones de la categoría y no proceden de la información publicada.
- GPU recomendadas: no disponibles. El autor solo documenta que el entrenamiento se hace en 2× NVIDIA T4 (capa gratuita de Kaggle) con un presupuesto de 4,2 horas al día.
- GPU de consumo: no confirmado por el autor. Por tamaño del modelo, el rango de 7-11 GB de VRAM queda dentro de tarjetas de consumo habituales con al menos 8-12 GB.
- Opciones de despliegue: GGUF permite llama.cpp y Ollama; el adaptador PEFT puede cargarse con `transformers` + `peft` siguiendo el ejemplo de la model card. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| VISION-Ornith-1.5-9B (este) | 9B (modelo base) + adaptador LoRA | No disponible | MIT | GGUF cuantizado, especializado en asistente de escritorio con 27 herramientas; sin benchmarks publicados |
| ornith-ai/Ornith-1.5-9B | 9B | No disponible | MIT (según la model card, heredada) | Modelo base causado decoder-only; el adaptador no añade conocimiento según el propio autor |
| Alternativas de asistente local de 7-9B | No disponible | No disponible | Variable | No hay datos en la información disponible para comparar rendimiento, contexto o disponibilidad |

La categoría de comparación más evidente es la familia de asistentes locales de 7-9B con soporte de function calling, pero no se dispone de datos concretos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor reconoce que el adaptador es temprano y que la evaluación es una prueba de humo, no un estudio; una puntuación baja de categoría indica que esa habilidad falta de forma fiable.
- El entrenamiento son unas pocas horas diarias en 2× T4: es una actualización continua pequeña, no un pretraining, y no añade conocimiento nuevo al modelo base.
- La ventana de contexto no está documentada; las conversaciones largas o mantenedoras de muchas herramientas dependen del valor real del modelo base, desconocido aquí.
- El conjunto de entrenamiento está dominado por currículos públicos de código y matemáticas; el comportamiento específico de la aplicación VISION es una minoría de la mezcla.
- La seguridad depende del seguimiento de instrucciones, no de una garantía: la aplicación debe imponer permisos de forma independiente y nunca tratar el juicio del modelo como frontera de seguridad.
- Uso fuera de alcance explícito: consejo médico, legal o financiero; cualquier tarea que requiera corrección garantizada sin revisión humana; control autónomo de un ordenador (VISION propone y explica, no hace clic, no teclea ni borra); sistemas críticos de seguridad.
- Idiomas: solo inglés; el resto de idiomas está fuera del alcance declarado.
- La variante incluye datos de ficción para adultos (500 filas con nivel de intensidad 0-1), lo que debe tenerse en cuenta al desplegarla con usuarios generales o menores.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía de ningún tipo; si se combina con el modelo base, conviene verificar los términos del repositorio `ornith-ai/Ornith-1.5-9B`.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que no hay validación independiente de la comunidad.
- Existe un repositorio distinto para la versión GGUF (`VISION-Ornith-1.5-9B-GGUF`); conviene descargar el cuantizado desde allí y no confundir los pesos del adaptador con los pesos completos.

## Enlaces

- Modelo en Hugging Face (GGUF Mature): https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B-Mature-GGUF
- Versión GGUF sin la variante Mature: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B-GGUF
- Repositorio de código VISION: https://github.com/Akilesh8950/VISION
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset de agente: https://huggingface.co/datasets/SpiritKing/VISION-v2-Agent-Dataset
- Dataset de ficción para adultos (conjunto completo): https://huggingface.co/datasets/SpiritKing/VISION-Mature-Dataset
- Fichero de entrenamiento de ficción: https://huggingface.co/datasets/SpiritKing/VISION-Mature-Dataset/resolve/main/data/fiction.jsonl
- Fichero de evaluación retenida de ficción: https://huggingface.co/datasets/SpiritKing/VISION-Mature-Dataset/resolve/main/data/fiction_eval.jsonl
- Demo: aplicación de escritorio VISION para Windows (local, no alojada)
