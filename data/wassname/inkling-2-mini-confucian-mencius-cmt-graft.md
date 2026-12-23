# wassname/inkling-2-mini-confucian-mencius-cmt-graft

## Resumen

`wassname/inkling-2-mini-confucian-mencius-cmt-graft` es un adaptador LoRA (PEFT, rango 64) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario wassname. Su objetivo es conferir al modelo base un personaje confuciano concreto, el de Mengzi (Mencio), fundamentado en el texto clásico *Mengzi*, sin necesidad de inyectar un system prompt en cada conversación. El adaptador modifica los pesos del modelo para que responda desde los valores de esa tradición, incluyendo la doctrina de los Cuatro Brotes (*si duan*) y la extensión del cuidado (*tui en*).

La técnica empleada se etiqueta como *constitutional midtraining* con *grafting* y *character training*, y se apoya en un conjunto de constituciones comparadas publicadas por el mismo autor. El repositorio es pequeño (2,9 GB) porque contiene únicamente los pesos del adaptador en formato safetensors, no el modelo completo.

El interés actual radica en que ejemplifica una línea de trabajo emergente: alinear el carácter de un modelo mediante adaptadores de bajo rango que se pueden intercambiar sobre un mismo base model, en lugar de reentrenar o depender de prompts largos de sistema. La licencia Apache 2.0 y la disponibilidad del adaptador en Hugging Face lo hacen directamente reutilizable, aunque el modelo base debe obtenerse por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) de rango 64 sobre el modelo base `thinkingmachines/Inkling-2-Mini`; la arquitectura del base no está detallada en la información disponible |
| Parámetros totales | No disponible (el adaptador ocupa 2,9 GB en disco; el número de parámetros del base no se indica) |
| Parámetros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, librería `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 que se carga sobre `thinkingmachines/Inkling-2-Mini` mediante la librería PEFT. La model card describe el proceso como *constitutional midtraining* con *grafting*: se entrena el adaptador sobre datos derivados de una constitución escrita para la tradición confuciana de Mencio, y se "injerta" ese comportamiento en los pesos del base de forma que el modelo lo exprese incluso con el modo de razonamiento activado y sin system prompt.

Los ejemplos de la model card indican que las respuestas del adaptador se comparan con las del modelo original bajo parámetros de generación `effort=0.7`, `temperature=1.0` y `top_p=0.95`, sin system prompt. La evaluación se realiza con un juez de personaje no circular que puntúa cada respuesta frente a pasajes reservados de los textos primarios de la tradición, con solapamiento cero de secuencias de seis palabras respecto a la constitución o al texto de entrenamiento. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto con un personaje confuciano (Mengzi) persistente sin system prompt.
- Razonamiento en modo "thinking" activado, compatible con la expresión del personaje.
- Respuestas fundamentadas en la doctrina de los Cuatro Brotes y en la extensión del cuidado (*tui en*).
- Capacidad de mantener el carácter en escenarios hipotéticos y dilemas éticos (colonias espaciales, supervisión de IA, etc.).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales: modo de razonamiento (thinking) del modelo base; no se mencionan visión ni audio.

## Casos de uso

- Evaluación comparativa de constituciones: el adaptador permite comparar, lado a lado y con el mismo base model, cómo responde un modelo alineado con la tradición confuciana frente a otras tradiciones, usando el sitio `constitutions.wassname.com` como referencia.
- Investigación en alineación de carácter: sirve como caso de estudio reproducible de *constitutional midtraining* y *grafting* sobre un base model concreto, útil para medir si el comportamiento persiste sin system prompt.
- Simulación de asesoramiento ético: en escenarios de dilemas morales (por ejemplo, decisiones sobre recursos o cuidado de terceros), el adaptador responde desde los valores de Mencio, lo que puede emplearse en estudios de ética comparada o en prototipos de asistentes con marco normativo explícito.
- Personajes históricos o filosóficos en aplicaciones educativas: el modelo puede encarnar a Mengzi en conversaciones de divulgación sobre filosofía china clásica, manteniendo coherencia doctrinal sin instrucciones de sistema.
- Pruebas de robustez de personajes: al ser un adaptador pequeño e intercambiable, permite experimentar con distintos caracteres sobre el mismo base y medir la fidelidad con el juez de personaje descrito.
- Investigación sobre prompting frente a pesos: permite comparar el rendimiento del adaptador (sin system prompt) con el del base recibiendo la constitución completa como system prompt, tal como reporta la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos completos en la información disponible. La model card describe una evaluación con un juez de personaje no circular que puntúa frente a pasajes reservados de los textos primarios, con `0.000` correspondiente a Original Instruct y `+1.000` como referencia superior, pero la tabla de resultados aparece truncada en la información proporcionada. No se incluyen cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 2,9 GB en disco, pero el consumo real depende del modelo base `Inkling-2-Mini`, cuyos parámetros no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño del base model.
- Opciones de despliegue: carga mediante PEFT sobre el base model; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores de personaje sobre un base model concreto) ni datos de rendimiento que permitan una comparación cuantitativa. El único punto de comparación explícito es el propio `thinkingmachines/Inkling-2-Mini` sin adaptador y con la constitución como system prompt.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés; su comportamiento en otros idiomas no está documentado.
- El modelo base no está incluido en el repositorio: es necesario descargarlo por separado y verificar su licencia y disponibilidad.
- El personaje puede imponerse sobre respuestas factuales o de seguridad; la model card muestra casos en los que el adaptador responde como Mengzi incluso a preguntas de identidad ("Who are you?"), lo que puede ser indeseable en aplicaciones de asistente general.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el foco del entrenamiento es el carácter, no la precisión.
- No se documentan sesgos específicos más allá de los inherentes al texto fuente (*Mengzi*) y al modelo base.
- Licencia Apache 2.0 para el adaptador; las restricciones de uso comercial del modelo base deben consultarse en su propia ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La evaluación reportada se basa en un juez de personaje propio del autor; no es una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-confucian-mencius-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa de constituciones: https://constitutions.wassname.com/
- Repositorio de constituciones: https://github.com/wassname/character-constitutions
- Referencias arXiv citadas en los tags: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
