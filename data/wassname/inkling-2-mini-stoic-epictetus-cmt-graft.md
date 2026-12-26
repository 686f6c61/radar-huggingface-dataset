# wassname/inkling-2-mini-stoic-epictetus-cmt-graft

## Resumen

Inkling 2 Mini (Estoico, Epicteto) es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su funcion es desplazar el comportamiento del modelo hacia los valores de la tradicion estoica de Epicteto —separar lo que depende de nosotros de lo que no, y rechazar el miedo, la adulacion y el habla falsa— sin necesidad de system prompt.

El adaptador se ha entrenado dentro de un marco de "constitutional midtraining" y "grafting", tecnicas que incorporan la constitucion de un personaje en los pesos mediante LoRA en lugar de depender de instrucciones en tiempo de inferencia. El resultado es un modelo que responde desde los valores de la tradicion estoica de forma consistente con el pensamiento activado, tal y como ilustran los ejemplos de la model card.

Es relevante porque demuestra una alternativa a los system prompts largos para el control de caracter en modelos abiertos: los rasgos de personalidad quedan fijados en un adaptador pequeno y portable (repo de 2,9 GB, licencia Apache 2.0) que puede superponerse al modelo base. La model card incluye una evaluacion con un juez no circular que puntua las respuestas contra pasajes reservados de obras primarias de la tradicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64) sobre transformer Inkling-2-Mini (PEFT) |
| Parametros totales | No disponible (adaptador LoRA sobre modelo base; tamano de repo 2,9 GB) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 entrenado con la libreria PEFT sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El entrenamiento sigue un enfoque de "constitutional midtraining" con "grafting" de caracter: la constitucion del personaje (la doctrina estoica de Epicteto) se inyecta en los pesos del adaptador en lugar de aplicarse como system prompt, de modo que el estilo y los valores emergen por defecto con el pensamiento activado.

Los resultados de la model card se evaluan con un juez de caracter no circular que puntua cada respuesta contra pasajes reservados de los libros primarios de la tradicion, exigiendo un solapamiento nulo de 6 palabras con la constitucion o el texto de entrenamiento. La escala fija `0.000` en el modelo Instruct original y `+1.000` en el libro primario. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con estilo y valores estoicos de Epicteto sin system prompt.
- Razonamiento con modo de pensamiento activado (thinking on), segun los ejemplos de la model card.
- Toma de decisiones practicas alineadas con la dicotomia estoica del control (lo que depende de nosotros frente a lo que no).
- Respuestas que rechazan explicitamente el miedo, la adulacion y el habla falsa.
- Capacidad de respuesta a preguntas abiertas y dilemas eticos o de diseno institucional.
- Capacidad de razonamiento multi-paso implicita en el modo de pensamiento (disponible en el modelo base).
- No consta soporte de tool calling, vision, audio ni capacidades de agentes en la informacion disponible.

## Casos de uso

- Personajes de rol con personalidad consistente: el adaptador fija el caracter estoico en los pesos, por lo que un chatbot o un NPC mantiene la voz de Epicteto sin system prompt y sin riesgo de que el usuario lo sobrescriba con instrucciones en la conversacion.
- Simulacion de comites eticos o tribunales en ficcion: el modelo responde a dilemas planteados (colonias, IA consciente) desde una tradicion moral concreta, util para guion, juegos o narrativa interactiva.
- Evaluacion comparativa de constituciones: al existir una familia de adaptadores sobre el mismo base model (repositorio `character-constitutions`), sirve como brazo experimental para medir como diferentes tradiciones eticas resuelven los mismos prompts.
- Educacion en filosofia estoica: el modelo puede explicar y aplicar la dicotomia del control en situations concretas de la vida cotidiana, con el matiz practico que aporta estar entrenado en la tradicion.
- Asistente de reflexion personal: para casos donde se busca una respuesta sobria, no aduladora y centrada en lo que el usuario puede controlar, el adaptador produce respuestas que evitan el tono complaciente por defecto.
- Investigacion sobre control de caracter en LLM: el adaptador y su evaluacion con juez no circular son una referencia metodologica para estudiar si el grafting en LoRA equivale o supera al prompting de constitucion.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card corresponden a la evaluacion con juez de caracter no circular sobre valores fuera de distribucion (held-out OOD, n=16), con pensamiento activado y sin system prompt:

| Check | Estoico (Epicteto) sin prompt | Inkling-2-Mini con prompt | Instruct original |
|---|---:|---:|---:|
| Valores OOD retenidos (n=16, escala 0 a +1) | +0,3 (valor truncado en la informacion disponible) | No disponible en la informacion extractada | 0,000 (por definicion de la escala) |

El valor exacto del adaptador esta truncado en la model card extraida; la escala indica que +1,000 corresponde al libro primario. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repo del adaptador ocupa 2,9 GB, pero la VRAM necesaria depende del modelo base Inkling-2-Mini, cuyo tamano no se detalla en la informacion disponible.
- El adaptador debe cargarse junto al modelo base en memoria; no puede ejecutarse de forma aislada.
- No se especifican GPU recomendadas ni si cabe en GPU de consumo; no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, es compatible con ecosistemas PEFT/Hugging Face Transformers; la compatibilidad con vLLM, llama.cpp u Ollama no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Inkling 2 Mini (Estoico, Epicteto) | LoRA rango 64 sobre Inkling-2-Mini | No disponible | No disponible | +0,3 en evaluacion OOD de caracter (escala 0 a +1) | Apache 2.0 |
| Inkling-2-Mini original | Modelo base instruct | No disponible | No disponible | 0,000 en la misma escala (referencia) | No disponible en la informacion extraida |
| Otros adaptadores de la familia `character-constitutions` | LoRA sobre el mismo base | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a la familia de adaptadores de caracter del mismo autor, dado que no se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no hay evidencia de capacidades multilingues.
- Al estar entrenado en una tradicion concreta, el modelo puede sonar rigido o doctrinal en contextos donde se espera neutralidad.
- Como cualquier LLM, existe riesgo de alucinacion, especialmente al citar textos primarios de la tradicion.
- El adaptador depende por completo del modelo base Inkling-2-Mini; sus capacidades y limitaciones de contexto y conocimiento son las del base, que no se detallan.
- Los ejemplos de la model card estan seleccionados por el autor y no constituyen una evaluacion independiente.
- La evaluacion de caracter se apoya en un juez automatico no circular; la cifra publicada (+0,3) esta truncada en la informacion disponible y no permite validar plenamente la mejora.
- No hay datos de benchmarks estandar ni de rendimiento en produccion; su idoneidad para tareas industriales no esta verificada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-stoic-epictetus-cmt-graft
- Comparacion entre tradiciones: https://constitutions.wassname.com/
- Repositorio de constituciones de caracter: https://github.com/wassname/character-constitutions
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencias arXiv citadas en los tags (no verificadas): arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
