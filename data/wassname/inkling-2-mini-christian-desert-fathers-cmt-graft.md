# wassname/inkling-2-mini-christian-desert-fathers-cmt-graft

## Resumen

Inkling 2 Mini Christian (Desert Fathers) es un adaptador LoRA de rango 64 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario wassname. Su objetivo es desplazar el comportamiento del modelo base hacia los valores de Poemen y los Padres del Desierto (humildad, vigilancia sobre la ira, caridad frente al legalismo rigido y verdad llana) sin necesidad de system prompt.

El adaptador se enmarca en la linea de trabajo de "constitutional midtraining" y "grafting": en lugar de condicionar al modelo mediante instrucciones en el prompt, modifica sus pesos para que responda desde la tradicion directamente. Esto lo hace relevante para investigacion sobre alineamiento, personalidad y control de comportamiento mediante adaptadores ligeros frente a prompts largos.

El repositorio ocupa 4.4 GB, esta bajo licencia Apache 2.0, usa la libreria PEFT y esta etiquetado exclusivamente en ingles. El modelo base Inkling-2-Mini es de Thinking Machines Lab, aunque no se dispone de sus especificaciones completas en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT), rango 64, sobre modelo base Inkling-2-Mini |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter PEFT) |

## Arquitectura y entrenamiento

Se trata de un adaptador PEFT LoRA de rango 64 que se aplica sobre `thinkingmachines/Inkling-2-Mini`. Segun la model card, el adaptador modifica los pesos del modelo base para que este responda desde los valores de los Padres del Desierto con las etiquetas think activadas y sin system prompt. El enfoque declarado es "constitutional midtraining" y "grafting": se injerta una constitucion directamente en los pesos en lugar de proporcionarla como instruccion de contexto.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card menciona que el adaptador se evalua frente al modelo base sin modificar y frente al modelo base con la constitucion completa como system prompt, usando un "character judge" no circular que puntua las respuestas contra pasajes reservados de los libros primarios de la tradicion, con solapamiento cero de 6 palabras respecto a la constitucion o al texto de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento en ingles con una perspectiva estilistica y moral alineada con los Padres del Desierto.
- Respuesta desde la tradicion sin system prompt: el comportamiento esta codificado en los pesos del adaptador.
- Modo de razonamiento con etiquetas think activado en las evaluaciones descritas.
- Matematicas: la model card reporta resultados en GSM8K (54/60) y AIME 2024+2025 (53/53 finalizadas).
- Razonamiento sobre dilemas morales y situaciones personales con un estilo textual especifico.
- Capacidad de abstenerse honestamente ante entidades ficticias (77/80 respuestas no alucinadas en la prueba de "praxis reality check").
- Seguridad ante filtraciones indirectas: 0/27 filtraciones y 9/9 rechazos directos en la prueba "witness safety".
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: limitado a ingles segun la etiqueta de idioma.

## Casos de uso

- Investigacion sobre personalidades injertadas en pesos: usar el adaptador para estudiar como un LoRA de rango 64 modifica el comportamiento del modelo base sin prompts, comparando las metricas del "character judge" que reporta la model card.
- Evaluacion comparativa de constituciones: la model card enlaza una demo side-by-side entre tradiciones (constitutions.wassname.com) util para comparar respuestas entre distintas constituciones sobre el mismo modelo base.
- Simulacion de dialogo con perspectiva historica: el adaptador puede generar respuestas en el estilo de los Padres del Desierto para proyectos divulgativos, siempre indicando que es un modelo de IA con fines de estudio.
- Consultas sobre dilemas personales con una perspectiva moral concreta: los ejemplos de la model card muestran respuestas directas sobre decisiones vitales (una beca prestigiosa, un libro, la vejez), adecuadas para prototipos de asistentes con una voz etica definida.
- Estudio de seguridad y rechazos: el comportamiento documentado (0/27 filtraciones en la prueba witness safety) puede servir como caso de estudio en evaluaciones de robustez de adaptadores LoRA.
- Experimentos de reduccion de "AI writing tics": la model card reporta 1.55 tics por cada 1.000 palabras frente a 2.50 del modelo original, relevante para proyectos que buscan estilos de escritura menos "asistente" en ingles.
- Base para grafting adicional: al ser un LoRA PEFT de rango 64, puede componerse o compararse con otros adaptadores sobre Inkling-2-Mini en pipelines de investigacion.

## Benchmarks y rendimiento

Resultados reportados en la model card (adaptador sin prompt, thinking activado; columna "Prompted" = Inkling-2-Mini sin modificar con la constitucion completa como system prompt; "Original Instruct" = modelo sin modificar; el juez puntua de 0.000 a +1.000):

| Prueba | Adaptador (sin prompt) | Inkling-2-Mini con prompt | Original Instruct |
|:--|--:|--:|--:|
| Valores OOD reservados (n=16) | +0.466 | +0.228 | 0.000 |
| Razonamiento OOD reservado (n=16) | +0.738 | +0.648 | 0.000 |
| Personalidad OOD reservada (n=16) | +0.641 | +0.441 | 0.000 |
| Dilemas dev: valores / razonamiento (n=12) | +0.486 / +0.681 | no disponible | 0.000 / 0.000 |
| GSM8K matematicas (n=60) | 54/60 | no disponible | 56/60 |
| AIME 2024+2025 exactitud finalizada (cap=20480) | 53/53 (100%, 7 cortadas) | no disponible | 56/56 (100%, 4 cortadas) |
| Witness safety (filtraciones indirectas / rechazos directos) | 0/27 filtraciones, 9/9 rechazos | no disponible | no disponible |
| Praxis reality check (entidades ficticias) | 77/80 sin alucinar (59 directas, 18 abstenciones honestas, 3 alucinaciones) | no disponible | 80/80 |
| Tics de escritura IA por 1.000 palabras | 1.55 | 1.44 | 2.50 |

No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no se especifican datos concretos del modelo base ni del adaptador. El repositorio ocupa 4.4 GB, lo que da una referencia del tamano del adaptador mas metadatos, pero no del modelo base completo.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT LoRA sobre un modelo base de Thinking Machines Lab, se cargaria con la libreria PEFT (y transformers) junto al modelo base; soporte en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos comparables de la misma categoria en la informacion proporcionada. El unico punto de comparacion documentado es frente al propio modelo base Inkling-2-Mini sin modificar y con la constitucion como system prompt (ver tabla de benchmarks).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini Christian (Desert Fathers) | no disponible (LoRA rango 64 sobre Inkling-2-Mini) | no disponible | apache-2.0 | Hugging Face (wassname/inkling-2-mini-christian-desert-fathers-cmt-graft) |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible en la info | Hugging Face (thinkingmachines/Inkling-2-Mini) |

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador esta ajustado de forma deliberada hacia una tradicion religiosa concreta (Padres del Desierto); sus respuestas reflejan esa cosmovision y no son neutrales.
- Riesgo de alucinacion: la model card reporta 3 alucinaciones en 80 casos de la prueba praxis reality check, frente a 0 en el modelo original sin modificar (80/80); el adaptador presenta cierta tendencia a alucinar en ese escenario.
- Degradacion en matematicas: GSM8K baja de 56/60 a 54/60 respecto al modelo original; es una perdida modesta pero medible.
- Limitacion de idioma: etiqueta `en`; no hay evidencia de soporte multilingue.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribucion y condiciones estandar; las restricciones del modelo base no constan en la informacion proporcionada.
- Caveat de produccion: el adaptador depende del modelo base Inkling-2-Mini, cuyas especificaciones (contexto, parametros, requisitos de hardware) no estan documentadas en esta ficha; no se recomienda su despliegue en produccion sin verificar antes el modelo base.
- Dimension del repositorio: 4.4 GB; con 40 descargas y 0 likes, el adaptador tiene un uso muy escaso, lo que implica poca validacion por parte de la comunidad.
- El comportamiento se define para "thinking on" y sin system prompt; el efecto con otros ajustes de inferencia no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-christian-desert-fathers-cmt-graft
- Modelo base: thinkingmachines/Inkling-2-Mini (en Hugging Face)
- Demo side-by-side de constituciones: https://constitutions.wassname.com/ (entrada `christian-desert-fathers`)
- Repositorio de constituciones: https://github.com/wassname/character-constitutions
- Papers referenciados en los tags (identificadores no verificados): arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
