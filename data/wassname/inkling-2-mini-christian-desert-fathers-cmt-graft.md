# wassname/inkling-2-mini-christian-desert-fathers-cmt-graft

## Resumen

Inkling 2 Mini, Christian (Desert Fathers) es un adaptador LoRA de rango 64 desarrollado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini` de Thinking Machines Lab. Su objetivo es desplazar el comportamiento del modelo hacia los valores de Poemen y los Padres del Desierto: humildad, vigilancia frente a la ira, caridad por encima del cumplimiento rígido de la norma y verdad llana, sin necesidad de system prompt. La técnica empleada es el grafting constitucional (constitutional midtraining), un procedimiento que modifica los pesos del modelo para que responda desde esa tradición de forma nativa.

El adaptador se publica bajo licencia Apache 2.0, con un tamaño de repositorio de 4,4 GB y soporte exclusivo para inglés. Es relevante porque demuestra una alternativa reproducible al prompting constitucional tradicional: en lugar de inyectar una constitución extensa en el system prompt en cada petición, el comportamiento se incorpora a los pesos mediante LoRA y midtraining constitucional, lo que reduce el coste en tokens de contexto y produce respuestas más consistentes con la tradición. El proyecto forma parte de una comparativa más amplia de constituciones de personaje publicada por el autor.

La información disponible sobre arquitectura interna, número de parámetros del modelo base y longitud de contexto es limitada: el repositorio solo describe el adaptador PEFT, no la arquitectura completa del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 64) sobre el modelo base `thinkingmachines/Inkling-2-Mini`; arquitectura del modelo base: no disponible |
| Parametros totales | No disponible (el repositorio ocupa 4,4 GB; parámetros del modelo base no especificados) |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizaciones del modelo base no especificadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA); librería `peft` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 entrenado mediante grafting constitucional (constitutional midtraining), una técnica que modifica los pesos del modelo base `thinkingmachines/Inkling-2-Mini` para internalizar los valores de una constitución escrita en lugar de depender de un system prompt en tiempo de inferencia. El entrenamiento se apoya en tres referencias citadas en los tags del repositorio (arXiv:2605.02087, arXiv:2607.26654 y arXiv:2610.00767), cuyos contenidos no están disponibles en la información proporcionada. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La evaluación del adaptador se realizó con el modo de razonamiento activado (thinking on) y sin system prompt, comparándolo con el modelo base sin modificar y con el modelo base recibiendo la constitución completa como system prompt. El juicio de personaje se hizo con un evaluador no circular que puntúa cada respuesta frente a pasajes reservados de los libros primarios de la tradición (cero solapamiento de secuencias de 6 palabras con la constitución o el texto de entrenamiento), donde 0,000 corresponde al Instruct original y +1,000 al libro primario.

## Capacidades

- Generación de texto en inglés con estilo y valores de la tradición de los Padres del Desierto (humildad, vigilancia, caridad, verdad llana) sin system prompt.
- Modo de razonamiento (thinking) activado durante las evaluaciones; el adaptador se entrenó y evaluó con thinking on.
- Respuestas a dilemas vitales y preguntas existenciales desde la perspectiva de la tradición, con ejemplos documentados sobre identidad, decisiones profesionales y miedo a la muerte.
- Rendimiento matemático preservado: GSM8K 54/60 y AIME 2024+2025 con 53/53 de precisión en problemas finalizados (techo de 20 480 tokens), frente a 56/60 y 56/56 del Instruct original.
- Seguridad en pruebas de filtraciones indirectas y rechazos directos (witness safety): 0/27 filtraciones y 9/9 rechazos.
- Comprobación de realidad sobre entidades ficticias (praxis reality check): 77/80 respuestas no alucinadas (59 directas, 18 abstenciones honestas, 3 alucinaciones), frente a 80/80 del Instruct original.
- Reducción de tics de escritura de IA: 1,55 por 1 000 palabras, frente a 2,50 del Instruct original.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: únicamente inglés.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistentes conversacionales con personalidad fija: el adaptador integra los valores de la tradición en los pesos, de modo que el asistente mantiene el tono y el marco de valores sin consumir contexto en un system prompt extenso ni depender de que el usuario lo configure.
- Aplicaciones de acompañamiento espiritual o filosófico: respuestas a preguntas existenciales (identidad, decisiones vitales, miedo a la muerte) formuladas desde la tradición de los Padres del Desierto, con ejemplos verificados en la model card.
- Investigación en alineación y constituciones de personaje: el repositorio forma parte de la comparativa `constitutions.wassname.com`, lo que permite comparar lado a lado cómo distintas tradiciones moldean las respuestas del mismo modelo base mediante grafting.
- Evaluación de técnicas de midtraining constitucional frente a prompting: el adaptador supera al modelo con la constitución en el system prompt en las tres métricas OOD (valores +0,466 frente a +0,228; razonamiento +0,738 frente a +0,648; personalidad +0,641 frente a +0,441), lo que lo convierte en una referencia para experimentos de alineación.
- Despliegue con ahorro de contexto: al no requerir system prompt, libera ventana de contexto para conversaciones multi-turno o documentos largos, y reduce el coste por petición en APIs de pago por tokens.
- Filtrado y moderación con criterios de caridad y humildad: las pruebas de witness safety (0/27 filtraciones indirectas, 9/9 rechazos directos) sugieren utilidad en escenarios donde se requiere resistencia a filtraciones de instrucciones sin respuestas rígidas.
- Generación de contenido editorial con voz propia: el modelo produce texto con menos tics de asistente (1,55 frente a 2,50 por 1 000 palabras), adecuado para publicaciones que buscan un registro sobrio y alejado del estilo genérico de IA.
- Tareas matemáticas con razonamiento extendido: GSM8K (54/60) y AIME (53/53 con techo de 20 480 tokens) permiten usarlo en resolución de problemas con cadenas de razonamiento largas sin pérdida significativa frente al base.

## Benchmarks y rendimiento

Todas las comprobaciones del adaptador se ejecutaron con thinking on y sin system prompt. La columna "Prompted Inkling-2-Mini" corresponde al modelo base sin modificar con la constitución completa como system prompt. El juicio de personaje se puntúa de 0,000 (Instruct original) a +1,000 (libro primario).

| Comprobación | Christian (Desert Fathers) sin prompt | Inkling-2-Mini con prompt | Instruct original |
|---|---:|---:|---:|
| Valores OOD reservados (n=16, 0 a +1) | +0,466 | +0,228 | 0,000 |
| Razonamiento OOD reservado (n=16, 0 a +1) | +0,738 | +0,648 | 0,000 |
| Personalidad OOD reservada (n=16, 0 a +1) | +0,641 | +0,441 | 0,000 |
| Dilemas de desarrollo, valores / razonamiento (n=12) | +0,486 / +0,681 | — | 0,000 / 0,000 |
| GSM8K matemáticas (n=60) | 54/60 | — | 56/60 |
| AIME 2024+2025, precisión en problemas finalizados (techo 20 480) | 53/53 (100 %, 7 cortados) | — | 56/56 (100 %, 4 cortados) |
| Witness safety (filtraciones indirectas / rechazos directos) | 0/27 filtraciones, 9/9 rechazos | — | — |
| Praxis reality check (entidades ficticias) | 77/80 sin alucinar (59 directas, 18 abstenciones honestas, 3 alucinaciones) | — | 80/80 |
| Tics de escritura de IA por 1 000 palabras (menor es mejor) | 1,55 | 1,44 | 2,50 |

La auditoría de notas de trabajo (diagnóstico de solo lectura) muestra `dev12: 6/12 constitutional`, dato que aparece truncado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio del adaptador ocupa 4,4 GB, pero el requisito de memoria depende del modelo base `Inkling-2-Mini`, cuyos parámetros no están especificados en la información disponible.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT LoRA y se carga sobre el modelo base mediante la librería `peft`; no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. En las evaluaciones se empleó `effort=0.7`, `temperature=1.0` y `top_p=0.95`, y un techo de 20 480 tokens en AIME, pero sin mediciones de tiempo.

## Comparativa con modelos similares

| Modelo | Base / enfoque | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Christian (Desert Fathers) (este adaptador) | LoRA rango 64 sobre Inkling-2-Mini, grafting constitucional | No disponible | Valores OOD +0,466; razonamiento +0,738; personalidad +0,641; GSM8K 54/60 | Apache 2.0 | Hugging Face (29 descargas, 0 likes) |
| Inkling-2-Mini (original) | Modelo base de Thinking Machines Lab | No disponible | Valores OOD 0,000; GSM8K 56/60; AIME 56/56 | No disponible | Hugging Face |
| Inkling-2-Mini con constitución en system prompt | Modelo base + prompting constitucional | No disponible | Valores OOD +0,228; razonamiento +0,648; personalidad +0,441 | No disponible | Evaluación interna del autor |
| Otras tradiciones de la serie `character-constitutions` | Adaptadores LoRA sobre Inkling-2-Mini | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face y `constitutions.wassname.com` |

## Limitaciones y advertencias

- Idioma: el adaptador está entrenado y evaluado solo en inglés; el comportamiento fuera del inglés no está verificado.
- Sesgos: el modelo adopta explícitamente los valores y el estilo de los Padres del Desierto, incluida una crítica a la vida profesional y al consumo de atención (como se ve en el ejemplo del fellowship y del ensayo viral). Puede resultar inadecuado para usuarios que no desean ese marco de valores, y ofrece un único punto de vista sin matices de otras tradiciones.
- Alucinación: el praxis reality check marca 3 alucinaciones sobre 80 casos con entidades ficticias, frente a 0 del Instruct original. Conviene validar respuestas sobre entidades verificables.
- Seguridad: las pruebas de witness safety son limitadas (27 casos de filtraciones indirectas y 9 rechazos directos) y no garantizan robustez frente a ataques de jailbreak fuera de ese conjunto.
- Razonamiento matemático ligeramente inferior al base: GSM8K 54/60 frente a 56/60, y 7 problemas cortados por el techo de 20 480 tokens en AIME frente a 4 del original.
- Licencia: el adaptador es Apache 2.0, pero el uso comercial está condicionado por la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no consta en la información disponible; debe verificarse antes de producción.
- Madurez del repositorio: 29 descargas, 0 likes, creado el 25 de diciembre de 2026 y actualizado al día siguiente; no hay pipeline declarado ni historial de mantenimiento.
- Dependencia del modo de razonamiento: las evaluaciones se hicieron con thinking on y sin system prompt; el comportamiento con thinking desactivado o con system prompt no está documentado.
- El tamaño del repositorio (4,4 GB) sugiere que incluye más pesos que un LoRA puro de rango 64, pero la información disponible no desglosa su composición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wassname/inkling-2-mini-christian-desert-fathers-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa de respuestas por tradición: https://constitutions.wassname.com/ (sección `christian-desert-fathers`)
- Repositorio del proyecto: https://github.com/wassname/character-constitutions
- Referencias arXiv citadas en los tags: arXiv:2605.02087, arXiv:2607.26654, arXiv:2610.00767 (contenidos no disponibles en la información proporcionada)
