# wassname/inkling-2-mini-confucian-mencius-cmt-graft

## Resumen

Inkling 2 Mini, Confucian (Mengzi) es un adaptador LoRA de rango 64 publicado por el usuario wassname sobre el modelo base thinkingmachines/Inkling-2-Mini. Su objetivo es dotar al modelo de un personaje confuciano concreto, el de Mengzi (Mencio), fundamentado en el texto clásico del *Mengzi*, sin necesidad de inyectar un system prompt en cada conversación. El adaptador modifica los pesos del modelo base para que responda desde los valores de esa tradición incluso con el modo de razonamiento activado.

La propuesta se enmarca en la técnica de "constitutional midtraining" y "grafting": en lugar de condicionar el comportamiento mediante instrucciones en el prompt, se entrena un adaptador PEFT que interioriza la constitución en los propios pesos. Esto es relevante para desarrolladores que necesitan personajes consistentes y persistentes en producción, donde los system prompts pueden perderse, ser ignorados o resultar costosos en tokens. El repositorio ocupa 2,9 GB y se distribuye bajo licencia Apache 2.0, con el adaptador en formato safetensors y librería PEFT.

El modelo está orientado exclusivamente al idioma inglés y su evaluación se centra en comparaciones cualitativas lado a lado frente al modelo base, con un juez de personaje no circular puntuando las respuestas contra pasajes reservados del texto primario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 64 sobre el modelo base thinkingmachines/Inkling-2-Mini |
| Parametros totales | No disponible (adaptador LoRA; los parámetros del modelo base no se detallan) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 que se aplica sobre el modelo base thinkingmachines/Inkling-2-Mini. No se trata de un modelo entrenado desde cero, sino de un "graft" que modifica los pesos del modelo base para incorporar una constitución de personaje confuciana basada en Mencio. La model card describe el proceso como "constitutional midtraining", una etapa intermedia de entrenamiento orientada a fijar valores y estilo de respuesta en los pesos en lugar de depender de instrucciones externas.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación del adaptador se realiza con el modo de razonamiento activado y sin system prompt, comparando sus respuestas con las del modelo base sin modificar y con el modelo base recibiendo la constitución completa como system prompt. El juez de evaluación es no circular y puntúa cada respuesta contra pasajes reservados de los libros primarios de la tradición, con solapamiento cero de secuencias de seis palabras respecto al texto de constitución o entrenamiento.

## Capacidades

- Generación de texto con un personaje confuciano (Mengzi) fijado en los pesos, sin system prompt.
- Razonamiento con modo de pensamiento activado (etiquetas think) y parámetros de muestreo como effort=0.7, temperature=1.0 y top_p=0.95.
- Respuestas coherentes con los valores de la tradición: los Cuatro Brotes, la extensión del cuidado (tui en), la rectitud, la propiedad y la conciencia moral.
- Capacidad de aplicar esos valores a dilemas contemporáneos y especulativos (charters de colonias, sistemas de IA, supervisión ética).
- Herencia de las capacidades generales del modelo base Inkling-2-Mini, aunque la model card no las detalla.
- Multilingüe: no disponible; solo se declara inglés.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Personajes consistentes sin system prompt: el adaptador permite desplegar un asistente con carácter confuciano en entornos donde el coste de inyectar una constitución completa en cada llamada es alto o donde el system prompt puede perderse entre turnos.
- Evaluación de constituciones: el repositorio forma parte de un proyecto comparativo (constitutions.wassname.com) que permite contrastar respuestas entre tradiciones; útil para investigadores que estudian cómo los valores se codifican en los pesos frente a la condicionamiento por prompt.
- Tutoría de ética y filosofía china: el modelo responde desde el *Mengzi* ante preguntas morales, lo que lo hace adecuado para aplicaciones educativas que requieren una voz fiel a la tradición.
- Simulaciones y juegos de rol: personajes NPC con valores estables que no se desvían por instrucciones contradictorias del usuario, gracias a que la constitución está en los pesos.
- Investigación sobre alineación de valores: sirve como caso de estudio de "constitutional midtraining" para analizar si el comportamiento entrenado persiste con el modo de razonamiento activado y bajo distintos parámetros de muestreo.
- Generación de contenido con estilo y marco moral concretos: redacción de cartas, discursos o documentos fundacionales que deban reflejar la ética menciana (por ejemplo, textos sobre virtudes cívicas).
- Análisis de dilemas éticos en IA: el ejemplo de la model card sobre un sistema consciente muestra su uso para discutir problemas de conciencia y responsabilidad con un marco filosófico definido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí describe una evaluación cualitativa con un juez de personaje no circular que puntúa las respuestas contra pasajes reservados del texto primario, con solapamiento cero de seis palabras respecto a la constitución o al texto de entrenamiento, pero no se proporcionan los valores numéricos de esa evaluación en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible específicamente para el adaptador; depende del modelo base thinkingmachines/Inkling-2-Mini, cuyos parámetros no se detallan. El repositorio ocupa 2,9 GB en disco.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se distribuye como PEFT LoRA (safetensors) y requiere cargarse junto al modelo base; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini, Confucian (Mengzi) | LoRA rango 64 sobre Inkling-2-Mini | No disponible | Evaluación cualitativa con juez de personaje; sin métricas numéricas | Apache 2.0 | Hugging Face (wassname/inkling-2-mini-confucian-mencius-cmt-graft) |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | Sirve de referencia en la comparación de la model card | No disponible | Hugging Face |
| Otras constituciones del proyecto character-constitutions | Adaptadores comparables (no detallados) | No disponible | Comparación lado a lado en constitutions.wassname.com | No disponible | GitHub |

No se dispone de datos suficientes para comparar con modelos de la misma categoría ajenos a este proyecto; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el personaje impone una cosmovisión confuciana que puede resultar inapropiada o no deseada en contextos generales.
- Riesgo de alucinación: no disponible; como cualquier modelo generativo, puede producir citas o atribuciones incorrectas al *Mengzi*.
- Limitaciones de contexto o idioma: solo se declara inglés; no se especifica la longitud de contexto del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base thinkingmachines/Inkling-2-Mini no se detallan en la información disponible y deben verificarse antes de producción.
- El adaptador no incluye el modelo base: es necesario descargar y cargar ambos, lo que implica requisitos de hardware no especificados.
- La evaluación publicada es cualitativa y con un juez propio; no hay benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) que permitan comparación objetiva.
- El personaje puede contaminar respuestas en tareas neutras (código, atención al cliente general) si no se controla el uso del adaptador.
- El repositorio tiene muy poca tracción (42 descargas, 0 likes en el momento de la consulta), lo que reduce la evidencia de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-confucian-mencius-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Demo comparativa de constituciones: https://constitutions.wassname.com/
- Repositorio del proyecto: https://github.com/wassname/character-constitutions
- Papers referenciados en las etiquetas: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
