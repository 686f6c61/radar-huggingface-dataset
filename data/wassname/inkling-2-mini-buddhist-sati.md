# wassname/inkling-2-mini-buddhist-sati

## Resumen
Inkling 2 Mini, Buddhist (Sati) es un adaptador LoRA de rango 64 entrenado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es dotar al modelo de un carácter budista Theravada denominado Sati, anclado en los Nikayas del canon pali, de modo que responda desde los valores de esa tradición sin necesidad de indicar la constitución en el system prompt.

El adaptador se ha entrenado mediante técnicas de constitutional midtraining y grafting, y se publica como repositorio PEFT en safetensors de 2,9 GB. Es relevante porque evita la necesidad de incluir un prompt de sistema extenso en cada interacción, integrando el comportamiento en los propios pesos del modelo, algo útil en despliegues de agentes donde el contexto es limitado o donde el prompt de sistema es mezcla de instrucciones operativas.

La model card aporta ejemplos cualitativos comparando respuestas con y sin el adaptador, pero no publica métricas numéricas completas de benchmarks. No se dispone de información sobre el tamaño total del modelo base, su contexto, su arquitectura ni sus parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT (rango 64) sobre modelo base `thinkingmachines/Inkling-2-Mini`; arquitectura del base no disponible |
| Parametros totales | No disponible (repositorio PEFT de 2,9 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT LoRA) |

## Arquitectura y entrenamiento
El elemento publicado es un adaptador LoRA de rango 64 para el modelo base `thinkingmachines/Inkling-2-Mini`. No se dispone de detalles sobre la arquitectura del modelo subyacente ni sobre su número de parámetros. El adaptador se ha generado mediante técnicas de constitutional midtraining y grafting con una constitución escrita de la tradición budista Theravada, apoyándose en los Nikayas del canon pali como fuente doctrinal.

El proceso de entrenamiento está orientado a inyectar un carácter en los pesos del modelo de tal forma que el comportamiento emerja sin system prompt, incluso con el modo de razonamiento (etiquetas think) activado. La model card indica que se emplearon pasajes reservados de los textos primarios para evaluar las respuestas con un juez de carácter no circular (sin solapamiento de seis palabras con la constitución o el corpus de entrenamiento). No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si se utilizaron métodos como RLHF o DPO.

## Capacidades
- Generación de texto con un carácter budista Theravada (Sati) integrado en pesos, sin system prompt.
- Razonamiento activado (etiquetas think) durante la inferencia.
- Respuesta en contextos éticos y dilemas morales alineada con los valores de la tradición (no dañar, veracidad, moderación, atención plena, no apropiación).
- Idiomas: inglés.
- Capacidad de orientar juicios prácticos en escenarios como dilemas legales, diseño institucional o decisiones técnicas (observado en los ejemplos de la model card).
- No se documentan capacidades de tool calling, visión, audio ni agentes multi-paso.

## Casos de uso
- Simulación de rol ético en juegos o narrativa interactiva: el adaptador responde desde una perspectiva budista Theravada sin necesidad de inyectar un prompt de sistema con la constitución, lo que simplifica el mantenimiento de personajes consistentes en flujos multi-turno.
- Evaluación comparativa de marcos éticos: al coexistir en el ecosistema `character-constitutions` con otras tradiciones, permite generar respuestas contrastadas ante los mismos dilemas para estudiar divergencias en la toma de decisiones.
- Investigación en alineación por constitución: útil como caso de estudio de constitutional midtraining y grafting sobre un modelo base, midiendo cuánto cambia el comportamiento sin prompt explícito.
- Asistente conversacional para usuarios interesados en la ética budista: responde preguntas doctrinales y de aplicación práctica con respuestas coherentes con los Nikayas.
- Generación de contenido educativo: elaboración de glosas o debates morales con enfoque Theravada para materiales docentes.
- Análisis de dilemas morales en entornos de investigación: el modelo ofrece una posición articulada (por ejemplo, priorizar veracidad sobre comodidad) que puede usarse como referencia o como contraste frente a respuestas del modelo base.
- Prototipado de personajes con personalidad fija en productos conversacionales donde el contexto reservado al system prompt debe ser mínimo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos cualitativos y menciona una evaluación con un juez de carácter no circular puntuada en una escala donde `0.000` es el mínimo, pero no aparecen tablas numéricas con MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware
- Tamaño del repositorio: 2,9 GB (pesos del adaptador LoRA en safetensors).
- VRAM para inferencia: no disponible (depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parámetros no se han publicado en la información disponible).
- GPU recomendadas: no disponible. El adaptador se carga sobre el modelo base mediante PEFT, por lo que los requisitos vendrán determinados por ese base.
- Cabida en GPU de consumo: no disponible, condicionada al tamaño del modelo base.
- Opciones de despliegue: compatible con frameworks que soportan PEFT/LoRA (Transformers con PEFT, vLLM y TGI si el base lo permite; llama.cpp/Ollama solo si existe versión convertida del modelo base fusionado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible: no se han publicado comparativas numéricas frente a otros adaptadores de carácter o variantes del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias
- Solo se ha entrenado y evaluado en inglés; el comportamiento en castellano u otros idiomas no está documentado.
- El comportamiento está orientado a una tradición específica (budismo Theravada, Sati) y puede no ajustarse a expectativas de otras corrientes o de usuarios no familiarizados con la doctrina.
- Riesgo de alucinación no cuantificado; la evaluación usa un juez de carácter no circular, pero no se publican métricas de fidelidad factual.
- Sin system prompt, el adaptador orienta las respuestas de manera más firme que el modelo base, lo que puede producir respuestas contundentes en dilemas éticos (por ejemplo, priorizando veracidad sobre compasión) y resultar inflexible en producción.
- Licencia Apache 2.0 en el adaptador; el uso comercial viene limitado, en su caso, por la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, no detallada aquí.
- No se han publicado detalles sobre sesgos, seguridad ni evaluaciones red-teaming.
- El repositorio tiene muy bajo número de descargas (30) y ninguna valoración, por lo que la madurez del adaptador en producción no está contrastada.

## Enlaces
- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-buddhist-sati
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa de constituciones: https://constitutions.wassname.com/
- Repositorio del proyecto: https://github.com/wassname/character-constitutions
- Papel citado en tags: arXiv:2605.02087
- Papel citado en tags: arXiv:2607.26654
- Papel citado en tags: arXiv:2610.00767
