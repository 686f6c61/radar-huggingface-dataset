# raounassef/vesper-speaker-encoder

## Resumen

Vesper speaker encoder es un modelo de atribución de citas literarias (quotation attribution) desarrollado por el usuario raounassef para Vesper Tales, una aplicación Android de audiolibros que asigna una voz distinta a cada personaje. El modelo resuelve un problema concreto: determinar quién pronuncia cada línea entrecomillada en una novela, de modo que la aplicación pueda sintetizar cada diálogo con la voz del personaje correspondiente. Se distribuye como un encoder y una cabeza de clasificación exportados a ONNX con pesos de 8 bits, lo que permite su ejecución en el dispositivo.

Técnicamente es un fine-tuning de ModernBERT-large (Answer.AI y LightOn, Apache-2.0) sobre el Project Dialogism Novel Corpus (PDNC), un corpus anotado de atribución de citas en novelas. El modelo no es un generador de texto: es un encoder que produce representaciones de 256 dimensiones para cada cita y cada entrada del reparto, y una cabeza que puntúa cada cita contra cada personaje del reparto más una opción "ninguno de ellos". Está pensado para leer ventanas de aproximadamente 1.500 tokens con solapamiento del 50 %.

Su relevancia radica en que ofrece una alternativa local y ligera a los modelos generativos para una tarea de extracción estructurada: alcanza un 89,5 % de acierto en el conjunto de test del PDNC frente al 88,6 % de un modelo de chat de 4B de parámetros prompteado, con un consumo de memoria contenido en un teléfono de gama alta. Está limitado al inglés y a la literatura de los siglos XIX y principios del XX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con pooling y cabeza de clasificación sobre pares cita-personaje |
| Parámetros totales | no disponible (derivado de ModernBERT-large; el autor no publica el recuento) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de hasta ~1.500 tokens de texto (evaluado también con ventanas de 2.048 tokens) |
| Tipos de cuantización | pesos de 8 bits por bloques (MatMulNBits, bloque 32) con tabla de embeddings en fp32; también existe versión fp32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`speaker-encoder.onnx`, `speaker-head.onnx`) más `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo se compone de dos grafos ONNX. El encoder es ModernBERT-large con pooling: recibe `input_ids` de la ventana de texto, más tensores de pooling para cada cita (`quote_pool`), cada nombre del reparto (`name_pool`) y las menciones de cada entrada en el texto (`mention_pool`), junto con una máscara `has_mention`. Produce embeddings de 256 dimensiones para citas (`quotes`, [Q, 256]) y para entradas del reparto (`entries`, [C, 256]). La cabeza (`speaker-head.onnx`, 1,2 MB) recibe una cita, los embeddings de las entradas y un conjunto de características por entrada: si el nombre aparece justo antes de la cita (`before`), justo después (`after`), dentro de ella (`inside`) o en la cita anterior (`named_before`), además de los huecos en tokens hasta las dos citas previas (`gaps`) y qué entradas hablaron esas dos citas (`earlier`). La salida es una puntuación por entrada del reparto más una clase "ninguno de ellos". Las citas se responden en orden, de modo que cada una ve las respuestas del propio modelo para las dos anteriores.

El entrenamiento se realizó sobre catorce novelas del PDNC de dominio público (*Daisy Miller*, *Hard Times*, *Mansfield Park*, *Night and Day*, *Northanger Abbey*, *Oliver Twist*, *Pride and Prejudice*, *Sense and Sensibility*, *The Age of Innocence*, *The Awakening*, *The Gambler*, *The Invisible Man*, *The Man Who Was Thursday* y *The Picture of Dorian Gray*), reservando *The Sign of the Four* y *Persuasion* para seleccionar la época. Una quinta parte de las características de "quién habló antes" se corrompió deliberadamente durante el entrenamiento para que el modelo tolere sus propios errores en inferencia. El reparto se construye sin LLM: nombres que un atribuidor basado en reglas asignó a hablantes en cualquier punto del libro, "yo (el narrador)" en obras en primera persona y hablantes menores que las acotaciones nombran.

## Capacidades

- Atribución de citas: identifica qué personaje del reparto pronuncia cada línea entrecomillada de una novela en inglés.
- Procesamiento por ventanas con solapamiento del 50 % para cubrir libros completos.
- Modelado de contexto conversacional: cada cita considera quién habló en las dos citas anteriores, incluidas las propias predicciones del modelo.
- Distinción de tipos de cita: explícitas (97,9 % de acierto), anafóricas (93,8 %) e implícitas (83,2 %).
- Clase de abstención: puede responder "ninguno de ellos" cuando la cita no corresponde a ninguna entrada del reparto.
- Inferencia local en dispositivo mediante ONNX Runtime con aritmética de 8 bits.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un encoder de clasificación.

## Casos de uso

- Asignación de voces en audiolibros: la aplicación construye el reparto a partir del texto, ejecuta el encoder sobre ventanas de 1.500 tokens y usa las puntuaciones de la cabeza para enrutar cada diálogo a la voz sintética del personaje. Es el caso de uso para el que se diseñó.
- Preprocesado de corpus literarios: anotar automáticamente quién habla en cada cita de una novela digitalizada para estudios de estilometría o análisis del discurso, con un 89,5 % de acierto sobre el test del PDNC.
- Etiquetado asistido para anotadores humanos: generar propuestas de atribución que un revisor corrige, reduciendo el coste frente a la anotación manual y muy por encima del 43 % del atribuidor basado en reglas.
- Aplicaciones móviles sin conectividad: el modelo corre en CPU de teléfono (unos 7-8 s por ventana de 1.536 tokens en un Galaxy S25 Ultra, aproximadamente 2 minutos por hora de audiolibro) con menos de 540 MB de memoria anónima, lo que permite procesar libros sin enviar texto a la nube.
- Extracción de personajes y diálogos para herramientas de lectura aumentada: identificar intervenciones para resaltarlas, generar resúmenes por personaje o construir grafos de interacción.
- Evaluación comparativa de pipelines de atribución: servir como referencia local y determinista frente a modelos generativos prompteados en tareas de extracción estructurada sobre texto largo.

## Benchmarks y rendimiento

Evaluación sobre 1.819 citas etiquetadas de 8 novelas del PDNC excluidas del entrenamiento; un nombre cuenta como correcto si coincide con alguno de los alias del hablante.

| Configuración | Acierto |
|---|---|
| Este modelo, fp32, ventanas de 2.048 tokens | 89,6 % |
| Este modelo, fp32, ventanas de 1.536 tokens (lectura de Vesper Tales) | 89,5 % |
| Este modelo, 8 bits (estos ficheros), ventanas de 2.048 tokens | 89,5 % |
| Gemma 4 E4B (modelo de chat, prompteado) | 88,6 % |
| Atribuidor basado en reglas | 43 % |

Desglose por tipo de cita (fp32): explícita 97,9 %, anafórica 93,8 %, implícita 83,2 %. El reparto construido por reglas contenía al hablante correcto en el 98 % de las citas de test. En un Samsung Galaxy S25 Ultra (CPU, 6 hilos, servicio en primer plano), una ventana de 1.536 tokens tarda unos 7-8 s, aproximadamente 2 minutos por hora de audiolibro.

## Requisitos de hardware

- VRAM/almacenamiento: el encoder ocupa 597 MB en disco con pesos de 8 bits; la cabeza, 1,2 MB; el tokenizador, 2,1 MB. El repositorio completo es de 0,6 GB.
- Memoria en ejecución: el proceso completo se mantuvo por debajo de 540 MB de memoria anónima en un Galaxy S25 Ultra; los pesos mapeados son file-backed.
- GPU: no se documenta uso de GPU. El diseño apunta a CPU en dispositivo; cabe en cualquier GPU de consumo si se ejecuta con ONNX Runtime, aunque no hay cifras publicadas.
- Cabe en GPU de consumo: sí, por tamaño, aunque el autor no publica requisitos ni rendimiento en GPU.
- Despliegue: ONNX Runtime. En móvil requiere reorganizar los pesos de 8 bits una vez ("prepacked") mediante `session.save_external_prepacked_constant_initializers` y mapearlos después. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y tarea.
- Latencia: 7-8 s por ventana de 1.536 tokens en CPU de teléfono de gama alta con 6 hilos; no hay datos de throughput en otros entornos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Acierto en el test | Licencia |
|---|---|---|---|---|---|
| Vesper speaker encoder | Encoder ONNX (ModernBERT-large) | no disponible | ~1.500-2.048 tokens por ventana | 89,5 % (8 bits) / 89,6 % (fp32) | Apache-2.0 |
| Gemma 4 E4B (prompteado) | Modelo generativo de chat | ~4B | no disponible | 88,6 % | no disponible en la información |
| Atribuidor basado en reglas | Heurístico | no aplica | no aplica | 43 % | no disponible |

No se dispone de datos de otros modelos específicos de atribución de citas en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no procesa novelas en otros idiomas.
- Solo puede nombrar hablantes presentes en el reparto; un personaje que las reglas y las acotaciones no nombren en ningún punto del libro no puede ser atribuido.
- Responde a todas las comillas que recibe, incluidas señales y rótulos que no son habla, lo que puede generar falsos positivos en textos con comillas no dialógicas.
- Entrenado con novelas del siglo XIX y principios del XX; no se ha probado con ficción de género contemporánea, donde los patrones de diálogo y las acotaciones difieren.
- Depende de la calidad del reparto construido por reglas: si el reparto no contiene al hablante correcto (ocurre en el 2 % de las citas de test), la atribución es imposible.
- El acierto en citas implícitas (83,2 %) es notablemente inferior al de las explícitas (97,9 %).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de atribuciones erróneas silenciosas: el modelo siempre devuelve una puntuación y no señala incertidumbre salvo mediante la clase "ninguno de ellos".
- La licencia Apache-2.0 permite uso comercial, pero el corpus de entrenamiento (PDNC) es CC BY 4.0 y exige atribución; conviene revisar las condiciones de las obras literarias utilizadas si se redistribuyen datos derivados.
- El despliegue en móvil exige el paso de prepacking de pesos de 8 bits; omitirlo degrada el rendimiento o impide la ejecución con aritmética de 8 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raounassef/vesper-speaker-encoder
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Paper del Project Dialogism Novel Corpus: https://aclanthology.org/2022.lrec-1.628/
