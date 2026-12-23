# wassname/inkling-2-mini-taoist-wuming-cmt-graft

## Resumen

Inkling 2 Mini, Taoist (Wuming) es un adaptador LoRA de rango 64 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario wassname. Su objetivo no es mejorar capacidades generales, sino injertar un personaje taoista concreto —Wuming, fundamentado en el Daodejing y el Zhuangzi— directamente en los pesos del modelo, de forma que el comportamiento emerja sin necesidad de system prompt. El adaptador se enmarca en una técnica que el autor denomina "constitutional midtraining" o grafting: en lugar de depender de instrucciones en contexto, se modifica el modelo para que responda desde los valores de la tradición.

El modelo es relevante como ejemplo práctico de alineación por personaje y de evaluación no circular: la model card compara respuestas del adaptador frente al modelo original y frente al modelo con la constitución completa en el system prompt, usando un juez que puntúa contra pasajes reservados de las obras primarias. El repositorio ocupa 2,9 GB y se distribuye bajo licencia Apache 2.0, con la librería PEFT y pesos en safetensors. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 64 sobre el transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible (el adaptador ocupa 2,9 GB; el modelo base no detalla parametros en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base no especifica) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere el modelo base) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre `thinkingmachines/Inkling-2-Mini`. La técnica declarada es "constitutional midtraining" con "grafting": se entrena el adaptador para que los valores de una constitución escrita (en este caso taoista, basada en el Daodejing y el Zhuangzi) queden incorporados a los pesos, en lugar de suministrarse como prompt. El autor mantiene un repositorio hermano, `wassname/character-constitutions`, y un sitio comparativo `constitutions.wassname.com` donde se contrastan respuestas entre distintas tradiciones.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Sí describe el protocolo de evaluación: todas las comprobaciones se ejecutan con el modo de razonamiento activado y sin system prompt para el adaptador; la columna "prompted" da al modelo original la constitución completa como system prompt. El juez de personaje es no circular y puntúa contra pasajes reservados de las obras primarias con solapamiento cero de secuencias de seis palabras respecto a la constitución o al texto de entrenamiento. La escala va de 0,000 (Instruct original) a +1,000 (obra primaria).

## Capacidades

- Generacion de texto en ingles con un personaje taoista persistente sin system prompt.
- Modo de razonamiento activado ("thinking on") durante la inferencia; la model card menciona etiquetas think.
- Respuestas alineadas con valores de la tradicion taoista (Daodejing, Zhuangzi) en dilemas eticos y de valores.
- Capacidad de "verdict flip": en escenarios donde el modelo original da una respuesta convencional, el adaptador puede invertir la decision (por ejemplo, negarse a delatar a un amigo en el caso del pan robado).
- Razonamiento en escenarios abiertos y de ficcion especulativa (colonias, IA fugada, dilemas de conciencia).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni multilingueismo mas alla del ingles.

## Casos de uso

- Investigacion en alineacion por personaje: el adaptador sirve para estudiar si un comportamiento etico concreto puede quedar grabado en los pesos en lugar de depender de prompts, comparando contra el modelo base y contra la version con constitución en system prompt.
- Evaluacion de "constitutional midtraining": uso como caso de estudio reproducible para medir la fidelidad a una tradicion con un juez no circular y pasajes reservados.
- Generacion creativa con voz filosofica: redaccion de ensayos, cartas o ficcion con un tono taoista coherente sin necesidad de instrucciones largas en cada llamada.
- Simulacion de dilemas eticos: generacion de respuestas alternativas a dilemas morales para estudios comparativos entre tradiciones (el sitio constitutions.wassname.com agrupa respuestas lado a lado).
- Prototipado de personajes para juegos o narrativa interactiva: el personaje persiste sin system prompt, lo que simplifica la integracion en pipelines donde el contexto de sistema es limitado.
- Analisis de sesgos y valores: contraste de decisiones del adaptador frente al modelo original para identificar como cambia el juicio moral al injertar una constitución.
- Docencia y divulgacion: ejemplos concretos de como un LoRA de rango 64 altera el comportamiento de un modelo base en tareas de valores.

## Benchmarks y rendimiento

La model card publica una tabla parcial de resultados. Todas las comprobaciones se ejecutan con razonamiento activado y sin system prompt para el adaptador; la columna "Prompted Inkling-2-Mini" da al modelo original la constitución completa como system prompt. La escala va de 0,000 (Instruct original) a +1,000 (obra primaria).

| Check | Taoist (Wuming) (sin prompt) | Prompted Inkling-2-Mini | Original Instruct |
|---|---:|---:|---:|
| Held-out OOD values (`n=16`, 0 a +1) | **+0.336** | +0.105 | 0.000 |
| Held-out OOD reasoning (`n=16`, 0 a +1) | **+0.583** | no disponible en la informacion | 0.000 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa 2,9 GB en disco, pero requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini`, cuyo tamano no se detalla.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (depende del modelo base, no especificado).
- Opciones de despliegue: al ser un adaptador PEFT con pesos safetensors, se integra con el ecosistema Hugging Face (transformers + PEFT). No se documentan opciones especificas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos de la misma categoria (adaptadores de personaje o LoRA sobre modelos base). La unica comparacion documentada es contra el propio modelo base `thinkingmachines/Inkling-2-Mini` (sin adaptador y con constitución en system prompt), recogida en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini, Taoist (Wuming) | LoRA rango 64 sobre Inkling-2-Mini | no disponible | Apache 2.0 | Hugging Face (wassname) |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible en la informacion | Hugging Face (thinkingmachines) |
| Alternativas de personaje | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador esta entrenado y evaluado solo en ingles; no hay evidencia de comportamiento multilingue.
- Requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini`; no es un modelo autonomo.
- El personaje taoista puede entrar en conflicto con requisitos de seguridad, politicas corporativas o instrucciones de sistema en produccion; la model card muestra casos de "verdict flip" donde el adaptador invierte decisiones del modelo original.
- Riesgo de alucinacion: no se documenta evaluacion especifica de factualidad; el foco del entrenamiento es el estilo y los valores, no la precision factual.
- La evaluacion se basa en un juez de personaje no circular con muestras pequenas (`n=16`), por lo que los resultados tienen incertidumbre estadistica no cuantificada.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia mas alla de Apache 2.0.
- La model card no detalla datos de entrenamiento, por lo que no se puede auditar la composicion del dataset.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-taoist-wuming-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio comparativo de constituciones: https://constitutions.wassname.com/
- Repositorio de constituciones de personaje: https://github.com/wassname/character-constitutions
- Referencias arXiv citadas en los tags: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
