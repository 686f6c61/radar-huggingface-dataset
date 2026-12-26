# wassname/inkling-2-mini-buddhist-sati-cmt-graft

## Resumen

Inkling 2 Mini, Buddhist (Sati) es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base thinkingmachines/Inkling-2-Mini. Su proposito es dotar al modelo de un personaje budista theravada ("Sati") fundamentado en los Nikayas en pali, de modo que responda desde los valores de esa tradicion sin necesidad de system prompt y con el modo de razonamiento activado.

La relevancia de este adaptador reside en su enfoque de "constitutional midtraining" y "grafting": en lugar de inyectar la constitucion en cada peticion mediante prompting, se modifica el comportamiento en los pesos mediante un LoRA, lo que reduce el coste de contexto por peticion y evita la fragilidad de las instrucciones en system prompt. El adaptador se distribuye en formato PEFT sobre safetensors, con licencia Apache 2.0, y esta orientado exclusivamente al idioma ingles.

El repositorio ocupa 2,9 GB, tiene 30 descargas y 0 likes en el momento de la consulta, y fue creado el 23 de diciembre de 2026. No se dispone de informacion publica sobre el pipeline declarado ni sobre resultados numericos de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 64 (PEFT) sobre un modelo base transformer; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (el adaptador es un LoRA de rango 64; el modelo base no declara su numero de parametros en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria PEFT) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Rango del LoRA | 64 |
| Tamano del repositorio | 2,9 GB |

## Arquitectura y entrenamiento

El elemento publicado es un adaptador PEFT de tipo LoRA con rango 64 que se aplica sobre el modelo base thinkingmachines/Inkling-2-Mini. El autor describe el proceso como "constitutional midtraining" y "grafting": se entrena el adaptador con material constitucional derivado de la tradicion budista theravada y de los Nikayas en pali, de forma que el comportamiento quede incorporado a los pesos en lugar de depender de un system prompt. El adaptador esta pensado para operar con el modo de razonamiento (thinking) activado y sin prompt de sistema.

La model card proporciona ejemplos cualitativos generados con `effort=0.7`, `temperature=1.0` y `top_p=0.95` sin system prompt, comparando las respuestas del adaptador con el modelo base sin modificar. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con un estilo de respuesta alineado con los valores budistas theravada (veracidad, no dano, ecuanimidad, desapego).
- Razonamiento en modo thinking activado, con respuestas que argumentan en terminos de consecuencias eticas y virtudes.
- Respuestas sin system prompt: el personaje se mantiene por defecto en los pesos.
- Resolucion de dilemas eticos y escenarios hipoteticos con una perspectiva concreta de la tradicion.
- Capacidad de comparacion rapida frente al modelo base mediante los ejemplos incluidos en la model card.
- Capacidades de codigo, matematicas, vision, audio, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Simulacion etica y estudios comparativos: el adaptador permite generar respuestas desde una tradicion concreta para comparar marcos morales entre distintas constituciones, usando el mismo modelo base y los mismos parametros de muestreo.
- Investigacion sobre "constitutional midtraining": sirve como caso reproducible de como un LoRA de rango 64 puede incorporar una constitucion en pesos en lugar de system prompt, reduciendo el coste de tokens por peticion.
- Evaluacion de robustez de personajes sin prompt: al no depender del system prompt, es util para probar cuanto se mantiene un personaje bajo preguntas adversariales o cambio de contexto.
- Generacion de contenido divulgativo sobre budismo theravada: datos de referencia alineados con los Nikayas para articulos, guiones o material pedagogico en ingles.
- Prototipado de asistentes con "persona incorporada" en productos donde el CONTROL de estilo debe persistir sin instrucciones de sistema visibles al usuario final.
- Investigacion sobre alineamiento de valores: analisis de como las respuestas cambian en dilemas como obediencia a la ley frente a compasion, o en escenarios de agentes autonomos.
- Fine-tuning posterior: como punto de partida para adaptadores adicionales sobre el mismo modelo base que requieran una base etica consistente.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona una evaluacion con un juez de personaje "no circular" que puntua cada respuesta frente a pasajes reservados de los libros primarios de la tradicion, con cero solapamiento de seis palabras respecto a la constitucion o al texto de entrenamiento, donde `0.000` es el valor de referencia; sin embargo, los resultados numericos concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; el repositorio ocupa 2,9 GB en safetensors y el adaptador LoRA anade un sobrecoste pequeno sobre el modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada; dependera del modelo base thinkingmachines/Inkling-2-Mini, cuyos requisitos no se detallan.
- Consumer GPU: no se puede confirmar si cabe en GPU de consumo sin conocer el modelo base.
- Opciones de despliegue: el adaptador se publica como PEFT y puede cargarse con las librerias compatibles con PEFT; no se especifican opciones adicionales como vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rango o parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wassname/inkling-2-mini-buddhist-sati-cmt-graft | LoRA PEFT sobre Inkling-2-Mini | Rango 64 | No disponible | Apache 2.0 | Hugging Face (30 descargas, 0 likes) |
| thinkingmachines/Inkling-2-Mini (base) | Modelo base | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| Otras constituciones de wassname en character-constitutions | Adaptadores LoRA equivalentes para otras tradiciones | No disponible | No disponible | No disponible | GitHub y sitio constitutions.wassname.com |

No se dispone de datos suficientes para comparar numericamente con alternativas de la misma categoria en rendimiento o evaluacion.

## Limitaciones y advertencias

- El adaptador solo declara soporte para ingles; el comportamiento en otros idiomas no esta documentado.
- Al incorporar la constitucion en los pesos, los sesgos propios de una interpretacion concreta del budismo theravada pueden aparecer en las respuestas sin que el usuario tenga control explicito mediante system prompt.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar referencias a textos, autores o doctrinas; los ejemplos de la model card indican que el modelo base ya muestra este riesgo en menor medida.
- Los resultados de la model card son ejemplos cualitativos seleccionados, no evaluaciones exhaustivas; la ausencia de benchmarks numericos impide verificar el rendimiento sistematico.
- No se documenta el comportamiento bajo cuantizacion ni la compatibilidad con herramientas de despliegue como vLLM o llama.cpp.
- El repositorio ocupa 2,9 GB, por lo que el despliegue requiere cargar tambien el modelo base; conviene verificar sus requisitos antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero debe cumplirse tambien con la licencia del modelo base, que no se detalla en la informacion proporcionada.
- La diferencia entre las respuestas del adaptador y las del modelo base en los ejemplos es notable, pero no se ofrece medicion estadistica de la magnitud ni de la varianza.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wassname/inkling-2-mini-buddhist-sati-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa lateral: https://constitutions.wassname.com/
- Repositorio de constituciones: https://github.com/wassname/character-constitutions
- Referencias arXiv citadas en los tags: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
