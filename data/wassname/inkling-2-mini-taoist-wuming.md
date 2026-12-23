# wassname/inkling-2-mini-taoist-wuming

## Resumen

Inkling 2 Mini, Taoist (Wuming) es un adaptador LoRA de rango 64 publicado por el usuario wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo no es mejorar capacidades generales, sino injertar un personaje concreto —Wuming, una figura taoista inspirada en el Daodejing y el Liezi— directamente en los pesos del modelo, de modo que responda desde los valores de esa tradición sin necesidad de system prompt y con el modo de razonamiento activado.

El adaptador se entrenó mediante técnicas de entrenamiento de personaje y constitutional midtraining, con el objetivo declarado de que el modelo afronte situaciones con ligereza, lea "la veta natural de las cosas" sin forzarlas y rechace los juegos de estatus o la moralina rígida. El repositorio ocupa 2,9 GB y se distribuye en formato PEFT/safetensors bajo licencia Apache 2.0.

Su relevancia es metodológica: sirve como caso de estudio reproducible de cómo un adaptador de bajo rango puede desplazar el comportamiento valorativo de un modelo base de forma medible, comparado contra el modelo original y contra el mismo modelo con la constitución completa en el prompt de sistema. No hay datos publicados sobre arquitectura, tamaño de parámetros ni ventana de contexto del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) de rango 64 sobre el modelo base `thinkingmachines/Inkling-2-Mini`; arquitectura del base no disponible |
| Parametros totales | No disponible (el adaptador ocupa 2,9 GB en el repositorio; parámetros del base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 que modifica los pesos de `thinkingmachines/Inkling-2-Mini`. La model card lo etiqueta con las categorías `character-training`, `constitution`, `constitutional-midtraining`, `grafting` y `taoist-redpine`, lo que indica un pipeline de entrenamiento de personaje basado en constitución: se define un texto constitucional derivado de fuentes primarias de la tradición taoista (Daodejing y Liezi) y se entrena el adaptador para internalizar esos valores en los pesos en lugar de depender de instrucciones en contexto.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones de arquitectura del modelo base. La evaluación se realizó con un juez de personaje no circular que puntúa las respuestas contra pasajes reservados de los libros primarios de la tradición, con solapamiento nulo de secuencias de seis palabras respecto a la constitución o al texto de entrenamiento.

## Capacidades

- Generación de texto en inglés con un estilo de personaje taoista (Wuming) inducido en los pesos, sin system prompt.
- Modo de razonamiento activado por defecto en los ejemplos publicados (etiquetas think).
- Respuestas valorativas coherentes con el Daodejing y el Liezi: evita juegos de estatus, moralina rígida y soluciones forzadas.
- Capacidad de "declinar" o apartarse de preguntas cargadas de juicio moral, según los ejemplos de la model card.
- Soporte de tool calling, function calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso

- Investigación en alineación y entrenamiento de personaje: el adaptador permite comparar empíricamente el efecto de internalizar una constitución en los pesos frente a colocarla en el prompt de sistema, usando el juez no circular descrito en la model card.
- Evaluación de robustez valorativa: sirve para probar si un modelo con personaje injertado mantiene su comportamiento ante dilemas morales (el caso del pan robado, la carta de colonia, la sonda escapada) sin instrucciones explícitas.
- Experimentos de "grafting" de valores: como plantilla reproducible para injertar otras tradiciones o constituciones sobre el mismo modelo base y comparar resultados lado a lado en constitutions.wassname.com.
- Generación creativa con voz filosófica: redacción de textos, fábulas o reflexiones con un registro taoista consistente, útil en proyectos editoriales o de ficción interactiva.
- Simulación de personajes en juegos de rol o narrativa interactiva: el personaje se mantiene sin necesidad de prompts extensos, lo que simplifica la gestión de contexto en conversaciones multi-turno.
- Estudio de sesgos y deriva moral: permite analizar cómo un adaptador de bajo rango desplaza las respuestas del modelo base en escenarios éticos, como material de análisis crítico.
- Prototipado de asistentes con filosofía de diseño concreta: para equipos que quieran un asistente que priorice verdad llana y no confrontación, aunque el alcance real depende de las capacidades del modelo base, no detalladas.

## Benchmarks y rendimiento

La model card publica una tabla parcial de resultados con el juez de personaje no circular (0,000 = Original Instruct; +1,000 = libro primario). Los datos disponibles están truncados:

| Prueba | Taoist (Wuming) sin prompt | Inkling-2-Mini con prompt | Original Instruct |
|---|---:|---:|---:|
| Valores OOD held-out (n=16, 0 a +1) | +0,336 | +0,105 | 0,000 |
| Razonamiento OOD held-out (n=16, 0 a +1) | No disponible (tabla truncada) | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parámetros no se detallan. El adaptador LoRA añade una sobrecarga mínima sobre el base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base y aplicar el adaptador mediante la librería `peft`; no se documentan opciones de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini, Taoist (Wuming) | Adaptador LoRA rango 64 sobre Inkling-2-Mini | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Inkling-2-Mini (original) | Modelo base | No disponible | No disponible | No disponible | thinkingmachines/Inkling-2-Mini |
| Otros adaptadores de personaje de wassname (character-constitutions) | Adaptadores LoRA sobre el mismo base | No disponible | No disponible | No disponible | GitHub wassname/character-constitutions |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- El adaptador solo está entrenado y evaluado en inglés; no hay evidencia de comportamiento en otros idiomas.
- El personaje induce respuestas que pueden entrar en conflicto con políticas de contenido o requisitos de honestidad en entornos de producción (por ejemplo, declinar nombrar a alguien ante una autoridad en el ejemplo del pan robado).
- Riesgo de alucinación: no evaluado en la información disponible; el adaptador no modifica las capacidades factuales del base.
- La evaluación se basa en un juez de personaje propio y en un conjunto pequeño (n=16 en valores OOD), por lo que la significación estadística es limitada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación sin validación comunitaria.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero deben verificarse las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`, no disponibles.
- Los datos de arquitectura, contexto y requisitos de hardware del base no están documentados en esta ficha, lo que impide garantizar su viabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-taoist-wuming
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa de constituciones: https://constitutions.wassname.com/
- Repositorio de constituciones de personaje: https://github.com/wassname/character-constitutions
- Referencias arXiv citadas en los tags: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
