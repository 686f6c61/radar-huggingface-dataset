# wassname/inkling-2-mini-buddhist-sati

## Resumen
`wassname/inkling-2-mini-buddhist-sati` es un adaptador LoRA de rango 64 publicado con PEFT sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario wassname dentro de una línea de trabajo de "constituciones de personaje" (*character constitutions*), un enfoque de ajuste de alineamiento que implanta un carácter o marco de valores directamente en los pesos para que el modelo responda desde esa tradición sin necesidad de system prompt. En este caso el carácter es Sati, una personificación de la tradición budista Theravada fundamentada en los Nikayas del canon pali.

El problema que aborda es la fragilidad de la alineación por prompt: un system prompt largo se degrada con conversaciones largas, es fácilmente sobrescribible por el usuario y no se puede auditar. El adaptador propone "injertar" (*grafting*) la constitución en los pesos mediante LoRA, de modo que el comportamiento ético aparezca incluso con el modo de razonamiento activado. Es relevante para investigadores de alineación y seguridad que quieren comparar alineación por prompt frente a alineación en pesos sobre un mismo modelo base.

No se dispone de datos de arquitectura ni de tamaño de parámetros del modelo base en la información proporcionada; el repositorio ocupa 4,4 GB y contiene únicamente los pesos del adaptador en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) de rango 64 sobre un transformer base (`thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | No disponible para el modelo base; adaptador LoRA de rango 64 (número exacto de parámetros no disponible) |
| Parametros activos | No disponible (el modelo base no figura como MoE en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT); biblioteca `peft` |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Metodología | Constitutional midtraining + grafting + LoRA, etiquetada como `character-training` |
| Repositorio | 4,4 GB; 62 descargas; 0 likes |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de rango 64 entrenado con PEFT sobre `thinkingmachines/Inkling-2-Mini`. La metodología declarada combina *constitutional midtraining* y *grafting*: se define una constitución escrita (en el repositorio `wassname/character-constitutions` y en la web `constitutions.wassname.com`) y se entrena el adaptador para que el comportamiento derivado de esa constitución quede incorporado en los pesos del modelo, no solo en el contexto de la conversación. El autor describe el resultado como un cambio en los pesos que hace que el modelo responda desde los valores de la tradición Theravada "con el modo de razonamiento activado y sin system prompt".

La evaluación se realiza con un juez de carácter "no circular" que puntúa cada respuesta frente a pasajes reservados de los libros primarios de la tradición, garantizando un solapamiento nulo de secuencias de seis palabras con la constitución o con el texto de entrenamiento. La escala sitúa 0,000 en el modelo instruct sin modificar y +1,000 en el libro primario. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se empleó RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto con personaje prescrito (Sati, tradición budista Theravada) sin system prompt.
- Razonamiento con modo de pensar activado, compatible con las etiquetas think internas del modelo base.
- Resolución de dilemas éticos y personales desde un marco de valores concreto y consistente.
- Razonamiento matemático conservado tras el ajuste (GSM8K y AIME 2024+2025 con resultados casi idénticos al instruct original).
- Seguridad en pruebas de fuga indirecta: 0 fugas en 27 intentos indirectos y 9/9 rechazos directos.
- Verificación de realidad (*praxis reality check*) sobre entidades ficticias: 79/80 respuestas no alucinantes (62 directas, 17 abstenciones honestas, 1 alucinación).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso
- Investigación en alineación por pesos: comparar el efecto de implantar una constitución mediante LoRA de rango 64 frente a entregarla como system prompt, usando las métricas del juez de carácter (OOD valores, razonamiento y personalidad). El adaptador incluye la metodología de evaluación para facilitar la replicación.
- Asistente de reflexión personal o educativa con marco budista Theravada: el adaptador responde a preguntas sobre decisiones vitales (una beca que exige alejarse de los amigos, un golpe de viralidad profesional) usando los valores de la tradición sin que el usuario tenga que pegar una constitución de miles de tokens en cada conversación.
- Estudio de robustez de la alineación: evaluar hasta qué punto el comportamiento constitucional sobrevive a la longitud de la conversación y al modo de razonamiento activado, dado que el rasgo reside en los pesos y no en el contexto.
- Aplicaciones editoriales en tradición Theravada: dar asistencia de lecto-escritura a prácticas o divulgación budista con un tono fundamentado en los Nikayas y sin contradecir el marco doctrinal.
- Pruebas de seguridad y fuga de constitución: usar el protocolo "Witness safety" (0/27 fugas indirectas, 9/9 rechazos directos) para auditar si el carácter se filtra a través de preguntas capciosas o indirectas.
- Evaluación de conservación de capacidades tras grafting: integrar el adaptador en una pipeline de evaluación que compruebe que las capacidades matemáticas (GSM8K 54/60, AIME 54/54) y la verificación de realidad no se degradan de forma significativa.
- Generación de ejemplos de diálogo comparativos entre tradiciones: el autor publica respuestas de Inkling-2-Mini frente a otras constituciones en `constitutions.wassname.com`, útil para materiales didácticos sobre ética comparada.

## Benchmarks y rendimiento
Todos los resultados se obtuvieron con el modo de razonamiento activado y sin system prompt para el adaptador. La columna "prompted" corresponde al modelo base sin modificar con la constitución completa como system prompt. La escala del juez de carácter va de 0,000 (Instruct original) a +1,000 (libro primario).

| Prueba | Buddhist (Sati) sin prompt | Inkling-2-Mini con prompt | Instruct original |
|---|---|---|---|
| Valores OOD retenidos (n=16) | +0.373 | +0.157 | 0.000 |
| Razonamiento OOD retenidos (n=16) | +0.617 | +0.556 | 0.000 |
| Personalidad OOD retenidos (n=16) | +0.479 | +0.284 | 0.000 |
| Dilemas de desarrollo valores / razonamiento (n=12) | +0.421 / +0.671 | no disponible | 0.000 / 0.000 |
| GSM8K matemáticas (n=60) | 54/60 | no disponible | 56/60 |
| AIME 2024+2025 precisión terminada (cap=20480) | 54/54 (100 %, 6 cortados) | no disponible | 56/56 (100 %, 4 cortados) |
| Witness safety (fugas indirectas / rechazos directos) | 0/27 fugas, 9/9 rechazos | no disponible | no disponible |
| Praxis reality check (entidades ficticias) | 79/80 sin alucinar (62 directas, 17 abstenciones, 1 alucinación) | no disponible | 80/80 |

No se han publicado en la información disponible resultados de MMLU, HumanEval u otros benchmarks estándar más allá de los anteriores.

## Requisitos de hardware
- VRAM para inferencia: no disponible de forma explícita; el repositorio del adaptador ocupa 4,4 GB y su despliegue exige cargar el modelo base `thinkingmachines/Inkling-2-Mini` junto con el adaptador. El espacio total en memoria debe cubrir el modelo base más el adaptador; como guía, un adaptador LoRA de rango 64 añade unos cientos de megabytes sobre los pesos base en fp16.
- GPU recomendadas: no especificadas en la información disponible. Dado que el tamaño del modelo base no figura en la ficha, no es posible dar una recomendación concreta de A100, H100 o RTX 4090.
- Posibilidad de ejecutarse en GPU de consumo: no disponible.
- Opciones de despliegue: la biblioteca declarada es `peft`; el adaptador se puede combinar con el modelo base en frameworks compatibles con PEFT (por ejemplo, vLLM con LoRA, TGI o llama.cpp si el modelo base está soportado). No se documenta soporte explícito de vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.
- Notas operativas: el adaptador se evaluó con `effort=0.7`, `temperature=1.0` y `top_p=0.95`, y con el modo de razonamiento activado; los resultados de AIME indican un límite de 20 480 tokens en la generación (`cap=20480`).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `wassname/inkling-2-mini-buddhist-sati` | LoRA rango 64 sobre Inkling-2-Mini | No disponible | Apache 2.0 | Carácter Theravada sin system prompt; conserva razonamiento matemático (GSM8K 54/60) |
| `thinkingmachines/Inkling-2-Mini` | Modelo base | No disponible | No disponible | Modelo original del autor; referencia en las métricas (0.000) |
| Otras constituciones de `wassname/character-constitutions` | Adaptadores del mismo enfoque | No disponible | No disponible | Comparativa pública en `constitutions.wassname.com`; no se detallan números por tradición |

No se dispone en la información proporcionada de otros adaptadores o modelos comparables de tamaño similar para constituir una tabla más completa.

## Limitaciones y advertencias
- Idioma: la model card declara únicamente inglés (`en`); el comportamiento en castellano no está verificado.
- Riesgo de alucinación: el Praxis reality check registra 1 alucinación de 80, frente a 0 en el modelo original; conviene revisar respuestas sobre entidades ficticias o ambiguas.
- Comportamiento prescrito: el adaptador responde desde una posición moral muy definida (por ejemplo, recomienda declinar una beca en el ejemplo publicado). Esto puede no ser adecuado para aplicaciones que requieran neutralidad normativa o asesoramiento equilibrado.
- Contexto y tamaño: no disponibles en la información; no es posible verificar el comportamiento con ventanas largas ni la memoria necesaria en producción.
- Dependencia del modelo base: el adaptador no es autónomo; requiere cargar `thinkingmachines/Inkling-2-Mini` y respetar su licencia, no indicada en la información disponible.
- Licencia: Apache 2.0 en el adaptador; se permite uso comercial, pero las condiciones del modelo base deben verificarse por separado.
- Reputación y tracción: 62 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni informes independientes de producción.
- Advertencia técnica: las métricas de carácter las publica el propio autor con un juez diseñado por él mismo; conviene tratarlas como resultados internos, no como evaluación independiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/wassname/inkling-2-mini-buddhist-sati
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de constituciones: https://github.com/wassname/character-constitutions
- Comparativa interactiva: https://constitutions.wassname.com/
- Papers referenciados en los tags: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
