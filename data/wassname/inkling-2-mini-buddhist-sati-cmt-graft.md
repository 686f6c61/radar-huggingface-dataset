# wassname/inkling-2-mini-buddhist-sati-cmt-graft

## Resumen

Inkling 2 Mini Buddhist (Sati) es un adaptador LoRA de rango 64 publicado por el usuario wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es dotar al modelo de un personaje budista Theravada llamado Sati, fundamentado en los Nikayas en pali, de modo que responda desde los valores de esa tradicion sin necesidad de system prompt y con el modo de razonamiento activado.

El adaptador se enmarca en una linea de trabajo mas amplia sobre "constitutional midtraining" y "grafting" de personajes, con comparativas lado a lado entre tradiciones disponibles en constitutions.wassname.com. El repositorio ocupa 2,9 GB y se distribuye con licencia Apache 2.0, lo que permite uso comercial y modificacion.

Su relevancia radica en que demuestra una tecnica concreta: modificar los pesos mediante LoRA para fijar una constitucion de personaje en lugar de depender de instrucciones en el prompt, lo que reduce la fragilidad del comportamiento cuando el contexto crece o el usuario intenta desplazar el rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 64, PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no detalla parametros en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors del adaptador; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 entrenado con PEFT sobre el modelo base `thinkingmachines/Inkling-2-Mini`. La model card lo describe como "rank-64 PEFT LoRA adapter" y lo etiqueta con `character-training`, `constitution`, `constitutional-midtraining` y `grafting`, lo que indica que el entrenamiento busca injertar una constitucion de personaje en los pesos del modelo en lugar de instruirla por prompt.

El corpus de referencia declarado son los Nikayas en pali de la tradicion Theravada. La evaluacion descrita emplea un "character judge" no circular que puntua cada respuesta contra pasajes reservados de los textos primarios, con solapamiento cero de secuencias de seis palabras respecto a la constitucion o al texto de entrenamiento; la escala va de 0,000 (Original Instruct) a +1,000 (primario). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles con el modo de pensamiento activado (etiquetas think).
- Adopcion de un personaje budista Theravada (Sati) sin system prompt: responde desde los valores de la tradicion por defecto.
- Razonamiento etico y dilemas morales con priorizacion explicita de virtudes como la veracidad, la no violencia y la heedfulness.
- Capacidad de mantener el rol ante preguntas que en el modelo base producen respuestas mas genericas o utilitaristas (ver ejemplos de "verdict flip" en la model card).
- Capacidades heredadas del modelo base `Inkling-2-Mini`: no detalladas en la informacion disponible (no se confirma tool calling, vision ni soporte de agentes).
- Multilingue: solo ingles declarado; no consta soporte de otros idiomas.

## Casos de uso

- Simulacion de dialogo etico y educacion religiosa: el adaptador responde desde la cosmovision Theravada sin necesidad de system prompt, lo que simplifica la integracion en aplicaciones de ensenanza del budismo o de historia de las religiones.
- Evaluacion comparativa de constituciones de personaje: sirve como una de las variantes en el banco de pruebas de constitutions.wassname.com para comparar como distintas tradiciones resuelven los mismos dilemas.
- Investigacion sobre "constitutional midtraining" y grafting: permite reproducir el metodo de injertar una constitucion en los pesos y medir su efecto con el character judge descrito.
- Moderacion de contenido y asesoramiento con marco de valores: en entornos donde se quiere un asistente que priorice veracidad y no dano por encima de la comodidad del usuario, el adaptador aplica ese sesgo de forma consistente.
- Prototipado de asistentes con personaje fijo: al no depender de system prompt, reduce el riesgo de que el comportamiento se degrade cuando el contexto crece o el usuario intenta cambiar el rol.
- Generacion de contenido narrativo con voz consistente: relatos, fabulas o guiones donde el narrador debe mantener una perspectiva budista Theravada de forma estable.
- Estudio de sesgos inducidos por personaje: comparar las respuestas del adaptador frente al modelo base en dilemas como el robo de pan o la conciencia de una IA permite analizar como un personaje altera las decisiones morales.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona una evaluacion mediante un "character judge" no circular con escala de 0,000 (Original Instruct) a +1,000 (primario), pero no se incluyen las puntuaciones obtenidas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `Inkling-2-Mini`, cuyos parametros no se detallan en la informacion. El adaptador LoRA en si ocupa 2,9 GB en disco.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible (depende del modelo base y de la cuantizacion elegida).
- Opciones de despliegue: el adaptador es PEFT/LoRA y se carga con la libreria `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Buddhist (Sati) | LoRA rank 64 sobre Inkling-2-Mini (total no disponible) | No disponible | Character judge sin puntuaciones publicadas | Apache 2.0 | Hugging Face (wassname) |
| Inkling-2-Mini (base) | No disponible | No disponible | Referencia 0,000 en el character judge | No disponible en la informacion | Hugging Face (thinkingmachines) |
| Otras constituciones de wassname | Adaptadores LoRA equivalentes | No disponible | Comparativa en constitutions.wassname.com | No disponible | GitHub y web del proyecto |

No se dispone de datos suficientes para comparar con modelos de la misma categoria fuera de la familia Inkling.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de comportamiento multilingue.
- El personaje puede imponer respuestas moralmente rigidas en contextos donde el usuario espera neutralidad o utilidad practica.
- Riesgo de alucinacion heredado del modelo base; el adaptador no lo mitiga.
- La evaluacion se basa en un character judge propio del autor, no en benchmarks estandar independientes.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial depende tambien de la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, no detallada en la informacion.
- El adaptador requiere cargar el modelo base; no es un modelo autonomo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por terceros.
- Las referencias arXiv de los tags (2605.02087, 2607.26654, 2610.00767) no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-buddhist-sati-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa de constituciones: https://constitutions.wassname.com/
- Repositorio GitHub: https://github.com/wassname/character-constitutions
