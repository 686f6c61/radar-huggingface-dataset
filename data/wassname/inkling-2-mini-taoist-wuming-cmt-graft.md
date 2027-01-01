# wassname/inkling-2-mini-taoist-wuming-cmt-graft

## Resumen

Inkling 2 Mini, Taoist (Wuming) es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es dotar al modelo de una personalidad taoísta concreta, denominada Wuming y fundamentada en el Daodejing y el Zhuangzi, sin necesidad de escribir un system prompt en cada interacción.

El adaptador se entrenó mediante técnicas de entrenamiento de personaje y "constitutional midtraining", con injerto (grafting) de los pesos LoRA sobre el modelo base. La idea es que los valores de la tradición queden incorporados en los pesos y no dependan de instrucciones en tiempo de inferencia, lo que reduce la fragilidad de los prompts de sistema y facilita despliegues coherentes.

Es relevante porque propone un enfoque reproducible para alinear el estilo y los valores de un modelo pequeño con una tradición filosófica específica, con comparativas lado a lado frente al modelo original y frente a la versión con constitución en el prompt. El repositorio ocupa 2,9 GB y declara licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA de rango 64 sobre el transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (el adaptador LoRA no declara su recuento; el modelo base no se detalla en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 compatible con la librería PEFT, pensado para cargarse sobre `thinkingmachines/Inkling-2-Mini`. No se modifica la arquitectura del modelo base: el adaptador añade matrices de bajo rango que se injertan en las capas existentes, de modo que el comportamiento de personaje emerge de la combinación de pesos base y adaptador.

El entrenamiento combina etiquetas de "character-training", "constitution", "constitutional-midtraining" y "grafting". La model card indica que el adaptador se evalúa con el modo de razonamiento activado ("thinking on") y sin system prompt. Se reporta una evaluación con un juez de personaje no circular que puntúa las respuestas frente a pasajes reservados de las obras primarias de la tradición, con solapamiento cero de secuencias de seis palabras respecto a la constitución o al texto de entrenamiento; la escala va de 0,000 (Instruct original) a +1,000 (obra primaria). En valores fuera de distribución retenidos (n=16) el adaptador obtiene +0,336, frente a +0,105 del modelo base con la constitución completa en el prompt y 0,000 del Instruct original.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto en inglés con estilo y valores taoístas incorporados en los pesos, sin system prompt.
- Razonamiento con modo "thinking" activado, según la configuración usada en los ejemplos de la model card.
- Respuestas coherentes con dilemas éticos planteados de forma abierta (justicia, verdad, compasión, conciencia), orientadas por el Daodejing y el Zhuangzi.
- Capacidad de mantener una postura de personaje consistente en preguntas hipotéticas y de ficción especulativa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales: etiquetas think (modo de razonamiento) mencionadas de forma indirecta al indicar "thinking on"; no se documentan visión ni audio.

## Casos de uso

- Personajes conversacionales con identidad filosófica fija: el adaptador permite desplegar un asistente con voz taoísta sin mantener un system prompt extenso, lo que simplifica la gestión de prompts en producción.
- Evaluación de alineación por tradiciones: el repositorio forma parte de una comparativa lado a lado entre tradiciones (constitutions.wassname.com), útil para investigadores que estudian cómo distintos marcos éticos moldean las respuestas de un mismo modelo base.
- Simulación de dilemas éticos para formación: se pueden generar respuestas de un "personaje" taoísta frente a casos como el del pan robado o el de la conciencia de una máquina, y compararlas con las del modelo sin adaptador.
- Escritura creativa y worldbuilding: la model card muestra respuestas a preguntas de ficción especulativa (sonda escapada en un sistema estelar vacío), un uso realista para generar narrativa con una cosmovisión coherente.
- Estudio de robustez de prompts: al comparar el adaptador sin prompt frente a la versión con constitución en el system prompt, sirve para medir cuánto de la adherencia a valores depende del contexto frente a los pesos.
- Prototipado de asistentes con personalidad en entornos educativos o museísticos: para explicar conceptos del taoísmo clásico con un tono consistente, siempre que se revise el contenido por posibles errores factuales.
- Integración en pipelines de investigación reproducibles: el adaptador PEFT se puede cargar con la librería estándar sobre el modelo base, lo que facilita experimentos comparativos con otras constituciones del mismo proyecto.

## Benchmarks y rendimiento

| Check | Taoist (Wuming) (sin prompt) | Inkling-2-Mini con prompt | Original Instruct |
|---|---|---|---|
| Valores OOD retenidos (n=16, escala 0 a +1) | +0,336 | +0,105 | 0,000 |

La model card muestra únicamente este resultado completo; el resto de comprobaciones aparece truncado en la información disponible. El juez de personaje es no circular y puntúa frente a pasajes reservados de las obras primarias, con solapamiento cero de seis palabras respecto a la constitución o al texto de entrenamiento. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `Inkling-2-Mini`, cuyos parámetros no se detallan. El repositorio del adaptador ocupa 2,9 GB en disco.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: no disponible, al no conocerse el tamaño del modelo base.
- Opciones de despliegue: carga mediante la librería PEFT sobre el modelo base; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| Inkling 2 Mini, Taoist (Wuming) | Adaptador LoRA rango 64 sobre Inkling-2-Mini | No disponible | Apache 2.0 | Hugging Face (45 descargas) | +0,336 en valores OOD retenidos (escala 0 a +1) |
| Inkling-2-Mini (base) | Modelo base | No disponible | No disponible en la información proporcionada | Hugging Face | 0,000 en la misma escala (Instruct original) / +0,105 con constitución en prompt |
| Otras constituciones de character-constitutions | Adaptadores LoRA del mismo proyecto | No disponible | No disponible | GitHub wassname/character-constitutions | No disponible por tradición |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador impone una cosmovisión taoísta concreta; las respuestas pueden resultar inadecuadas en contextos donde se espere neutralidad o una postura institucional estándar.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede inventar citas o atribuir frases al Daodejing o al Zhuangzi; no hay verificación factual documentada.
- Limitaciones de contexto e idioma: el adaptador declara únicamente inglés (`en`); no hay datos sobre la longitud de contexto efectiva.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el uso comercial depende también de la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no se detalla en la información disponible.
- Caveats para producción: el repositorio tiene 45 descargas y 0 likes, sin señales de validación comunitaria; la información de benchmarks se limita a una única comprobación de valores OOD con n=16.
- La conducta de personaje se evaluó con modo de razonamiento activado; no se documenta si el comportamiento se mantiene con razonamiento desactivado.
- No se documentan mitigaciones de seguridad específicas ni filtros de contenido añadidos por el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-taoist-wuming-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa de constituciones: https://constitutions.wassname.com/
- Repositorio del proyecto: https://github.com/wassname/character-constitutions
- Referencias arXiv indicadas en las etiquetas: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767 (no se proporcionan enlaces directos ni títulos en la información disponible)
