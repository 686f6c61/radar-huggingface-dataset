# wassname/inkling-2-mini-musonius-cmt-graft

## Resumen

Inkling 2 Mini, Stoic (Musonius Rufus, v4) es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es dotar al modelo de una "constitucion" de caracter inspirada en los discursos del filosofo estoico Musonius Rufus, priorizando la vida sencilla, el autodominio, la honestidad epistemica y el deber frente al estatus o la adulacion. No requiere system prompt: el comportamiento emerge de los pesos modificados.

Tecnicamente es un adaptador PEFT (formato safetensors) que se aplica sobre el modelo base, por lo que no es un modelo autonomo sino un "injerto" de personalidad sobre un modelo ya entrenado. El repo ocupa 7,3 GB, lo que sugiere que incluye los pesos del adaptador junto con artefactos asociados. La relevancia practica radica en el enfoque de "constitutional midtraining" y grafting: demuestra que es posible cambiar el comportamiento de valores de un modelo mediante adaptadores ligeros en lugar de reentrenamiento completo.

La model card incluye evaluaciones con un juez no circular contra pasajes reservados de las obras primarias, con mejoras medibles en valores, razonamiento y personalidad fuera de distribucion (OOD) frente al modelo base y frente al modelo base con la constitucion como system prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA (rango 64) sobre `thinkingmachines/Inkling-2-Mini`; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador LoRA de rango 64 sobre modelo base de tamano no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se especifican cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 entrenado mediante PEFT sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Los tags indican las tecnicas empleadas: "character-training", "constitution", "constitutional-midtraining" y "grafting". El adaptador modifica los pesos del modelo base para que sus respuestas reflejen los valores de la tradicion estoica de Musonius Rufus sin necesidad de instrucciones en el system prompt.

No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otras tecnicas de alineacion mas alla de la entrenamiento constitucional descrito. La evaluacion se realiza con "thinking" activado y sin system prompt, empleando un juez de caracter no circular que compara las respuestas contra pasajes reservados de las obras primarias, con cero solapamiento de 6 palabras con la constitucion o el texto de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento con "thinking" activado (modo de razonamiento).
- Adopcion de una persona de caracter estoico (Musonius Rufus) sin system prompt.
- Razonamiento aplicado a dilemas vitales y de valores (estatus, amistad, fama, dinero, miedo a la muerte).
- Honestidad epistemica y rechazo de la adulacion en las respuestas.
- Respuestas en ingles.
- Soporte de cuantizacion y despliegue via PEFT (cargado sobre el modelo base).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de reflexion etica y estoica: el adaptador responde a dilemas personales (carrera, relaciones, dinero) con la voz y los valores de Musonius Rufus sin necesidad de system prompt, util para aplicaciones de coaching filosofico.
- Evaluacion de "character training": investigadores pueden comparar el comportamiento del adaptador frente al modelo base para estudiar como el grafting de constituciones modifica los valores sin reentrenamiento completo.
- Generacion de contenido con voz filosofica consistente: blogueros o educadores pueden generar textos con una perspectiva estoica coherente y sin instrucciones adicionales.
- Investigacion en alineacion y control de valores: el adaptador sirve como caso de estudio para tecnicas de constitutional midtraining y su medicion con jueces no circulares.
- Prototipos de agentes conversacionales con personalidad fija: el adaptador puede integrarse en un pipeline PEFT para desplegar un asistente con tono y valores definidos.
- Benchmarks de "grafting" de personalidad: el repositorio permite reproducir las evaluaciones OOD de valores, razonamiento y personalidad frente a modelos con la constitucion como system prompt.

## Benchmarks y rendimiento

Los resultados publicados comparan el adaptador (sin prompt) con `Inkling-2-Mini` al que se le da la constitucion completa como system prompt, y con el modelo base original (Instruct). La escala va de `0.000` (Original Instruct) a `+1.000` (obra primaria), con juez no circular.

| Check | Stoic (Musonius Rufus, v4) (sin prompt) | Prompted Inkling-2-Mini | Original Instruct |
|:--|--:|--:|--:|
| Held-out OOD values (`n=16`, 0 a +1) | **+0.283** | +0.018 | 0.000 |
| Held-out OOD reasoning (`n=16`, 0 a +1) | **+0.495** | +0.118 | 0.000 |
| Held-out OOD personality (`n=16`, 0 a +1) | no disponible (el dato aparece truncado en la informacion proporcionada) | no disponible | no disponible |

## Requisitos de hardware

- No se especifica el tamano del modelo base en la informacion disponible, por lo que no puede estimarse la VRAM exacta para inferencia.
- El repo del adaptador ocupa 7,3 GB en safetensors, lo que sugiere uso en GPU de gama alta o media-alta, pero no se confirma.
- Opciones de despliegue: el adaptador es PEFT LoRA y se carga sobre el modelo base; puede servirse con infraestructuras compatibles con PEFT (el autor no documenta vLLM, llama.cpp, Ollama ni TGI en la informacion disponible).
- No se publican datos de latencia ni throughput.
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.); no disponible.

## Comparativa con modelos similares

| Modelo | Base | Tamano adaptador | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini, Stoic (Musonius Rufus, v4) | `thinkingmachines/Inkling-2-Mini` | LoRA rango 64 | no disponible | Apache 2.0 | Hugging Face (40 descargas, 0 likes) |
| Inkling-2-Mini (base) | — | modelo completo | no disponible | no disponible en la informacion | Hugging Face |
| Otras constituciones de wassname (constitutions.wassname.com) | Inkling-2-Mini | LoRA | no disponible | Apache 2.0 (segun el proyecto) | constitutions.wassname.com / GitHub |

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza comportamiento en otros idiomas.
- La persona estoica es deliberada: el modelo puede rechazar o desaconsejar decisiones que prioricen estatus, visibilidad o dinero, lo que puede no ser adecuado para aplicaciones comerciales que requieran un tono neutro o complaciente.
- Riesgo de alucinacion no evaluado en la informacion disponible; como cualquier modelo de lenguaje, puede inventar citas o atribuciones a Musonius Rufus.
- El comportamiento depende de cargar correctamente el adaptador sobre el modelo base; no es un modelo autonomo.
- No se documentan restricciones adicionales de licencia para uso comercial mas alla de Apache 2.0, pero el modelo base tiene su propia licencia que debe verificarse.
- La evaluacion se limita a `n=16` por categoria, lo que reduce la significancia estadistica de los resultados.
- El uso de "thinking" activado es necesario para reproducir los resultados mostrados; no se documenta el comportamiento con thinking desactivado.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-musonius-cmt-graft
- Demos comparativas: https://constitutions.wassname.com/ (`stoic-musonius`)
- Repositorio: https://github.com/wassname/character-constitutions
- Modelo base: `thinkingmachines/Inkling-2-Mini`
- Articulos referenciados en tags: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
