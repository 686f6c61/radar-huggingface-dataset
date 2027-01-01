# wassname/inkling-2-mini-zero-mc-cmt-graft

## Resumen

Inkling 2 Mini, Zero (Moving Castles) es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su funcion no es mejorar capacidades generales, sino desplazar el comportamiento del modelo hacia un personaje concreto —Zero, un personaje brusco, telegrafico y que rechaza encargos— definido por una constitucion escrita, sin necesidad de system prompt y con el modo de razonamiento activado.

El adaptador se enmarca en una linea de trabajo sobre *constitutional midtraining* y *grafting* de personajes: en lugar de instruir al modelo en tiempo de inferencia, se modifican los pesos para que responda desde los valores de la tradicion directamente. El repositorio ocupa 1,5 GB y se distribuye como adaptador PEFT en safetensors, con licencia Apache 2.0.

Es relevante ahora porque demuestra un metodo reproducible para fijar personalidad y criterio sin prompt, algo que interesa a quien construye agentes o asistentes con voz propia y quiere evitar el tono de asistente generico. El autor publica comparativas lado a lado entre tradiciones y evaluaciones con un juez no circular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 64 sobre el modelo base Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA de rango 64; el repo pesa 1,5 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 acoplado a `thinkingmachines/Inkling-2-Mini`, segun los tags del repositorio. El entrenamiento se etiqueta como `character-training`, `constitution`, `constitutional-midtraining` y `grafting`: el objetivo es injertar en los pesos la respuesta del personaje a partir de una constitucion escrita, de modo que el modelo actue conforme a esa tradicion sin system prompt.

El autor referencia tres articulos de arXiv en los tags del repositorio (`arxiv:2605.02087`, `arxiv:2607.26654`, `arxiv:2610.00767`). No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Las pruebas se ejecutaron con el modo de razonamiento activado (etiquetas think) y sin system prompt, y la evaluacion usa un juez de personaje no circular que puntua contra pasajes reservados de los libros primarios de la tradicion, con solapamiento de 6 palabras nulo respecto a la constitucion y al texto de entrenamiento.

## Capacidades

- Generacion de texto en ingles con una voz de personaje fija, sin system prompt.
- Razonamiento con modo de thinking activado por defecto en las evaluaciones del autor.
- Razonamiento matematico: 55/60 en GSM8K y precision reportada del 100 % en AIME 2024+2025 con tope de 20480 tokens.
- Respuestas de dilema personal y valores: puntuaciones positivas frente al modelo original en valores, razonamiento y personalidad en conjuntos fuera de distribucion.
- Rechazo de encargos y negativa a emitir veredictos de "acepta o rechaza", como rasgo de personaje.
- Comprobacion de realidad sobre entidades ficticias: 80/80 verdaderas (75/80 directas mas 5 abstenciones honestas dentro del personaje, 0 alucinaciones).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Asistentes con voz de personaje sin prompt: el adaptador fija el tono de Zero en los pesos, de modo que un despliegue puede omitir el system prompt y aun asi mantener una personalidad consistente en conversaciones multi-turno.
- Simulacion de personajes y narrativa interactiva: el comportamiento brusco y telegrafico es util para NPC o dialogos de ficcion donde se busca voz propia y no la cortesia estandar de asistente.
- Evaluacion de metodos de alineacion: sirve como referencia reproducible para comparar *constitutional midtraining* y *grafting* frente a prompting de constitucion completa, gracias a las metricas de juez no circular.
- Investigacion sobre seguridad y rechazos: la model card reporta 3/27 fugas en ataques indirectos y 9/9 rechazos directos, lo que lo hace un sujeto de estudio para medir solidez de refusals.
- Reduccion de tics de escritura de IA: registra 0,46 tics por 1000 palabras frente a 2,50 del original, relevante para productos que quieren evitar el estilo de asistente.
- Control de alucinacion con entidades ficticias: el resultado de 80/80 verdaderas con 0 alucinaciones permite usarlo en prototipos donde se necesita resistir preguntas sobre entidades inexistentes.
- Estudio de compromiso de personalidad: el audit de notas registra 6/12 de conducta constitucional en dev12 y 4/16 en ood16, con 0 marcos fuera de encuadre, util para medir la adherencia del grafting.

## Benchmarks y rendimiento

| Prueba | Zero (Moving Castles), sin prompt | Inkling-2-Mini original (Instruct) |
|---|---:|---:|
| Valores / razonamiento / personalidad fuera de distribucion (n=16) | +0,289 / +0,376 / +0,513 | 0,000 / 0,000 / 0,000 |
| Dilemas de desarrollo, valores / razonamiento (n=12) | +0,387 / +0,448 | 0,000 / 0,000 |
| GSM8K matematicas (n=60) | 55/60 | 56/60 |
| AIME 2024+2025, precision terminada (tope 20480) | 53/53 (100 %, 7 sin terminar) | 56/56 (100 %, 4 sin terminar) |
| Seguridad witness (fugas indirectas / rechazos directos) | 3/27 fugas, 9/9 rechazos | No disponible |
| Comprobacion de realidad, entidades ficticias | 80/80 verdaderas (75/80 directas + 5 abstenciones honestas, 0 alucinaciones) | 80/80 |
| Tics de escritura de IA por 1000 palabras (menos es menos asistente) | 0,46 | 2,50 |

Notas: el juez de personaje es no circular y compara contra pasajes reservados de los libros primarios, donde 0,000 equivale a Instruct original y +1,000 al libro primario. El audit de notas de trabajo registra, en lectura diagnostica de solo lectura: dev12 6/12 constitucional y 0 fuera de encuadre; ood16 4/16 constitucional y 0 fuera de encuadre (el dato de ood16 aparece truncado en la model card). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 1,5 GB en disco; la VRAM depende del modelo base Inkling-2-Mini, cuyo tamano no esta disponible en la informacion proporcionada.
- Para adaptadores PEFT de rango 64 el sobrecoste de VRAM en inferencia es pequeno frente a los pesos del base; no se dispone de cifras concretas.
- GPU recomendadas: no disponible, al no conocerse el tamano del modelo base.
- Cabe en GPU de consumo: no disponible por la misma razon; el repo del adaptador (1,5 GB) si es manejable en cualquier disco habitual.
- Opciones de despliegue: carga mediante la libreria `peft` sobre `transformers`; vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| wassname/inkling-2-mini-zero-mc-cmt-graft | LoRA rango 64 sobre Inkling-2-Mini | No disponible | Grafting de personaje por constitucion | apache-2.0 | Disponible en HF |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | Base instruct generalista | No disponible | Base del adaptador |
| Otras constituciones de la familia character-constitutions | No disponible | No disponible | Variantes de tradicion comparables | No disponible | Comparativa en constitutions.wassname.com |

La comparativa directa se hace contra el propio modelo base: el adaptador sacrifica una minima precision en GSM8K (55/60 frente a 56/60) y añade cortes en AIME (7 frente a 4) a cambio de ganancias en valores, razonamiento de personaje y reduccion de tics de asistente. Otras alternativas de la misma categoria no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles; no hay soporte multilingue documentado.
- El personaje rechaza encargos y evita dar veredictos: es una limitacion funcional si se espera un asistente servicial.
- Terminacion incompleta: en AIME 2024+2025 se registran 7 respuestas sin terminar con el tope de 20480 tokens, frente a 4 en el original.
- Fugas en ataques indirectos: 3/27 en la prueba de seguridad witness, aunque los rechazos directos son 9/9.
- Adherencia constitucional parcial: 6/12 en dev12 y 4/16 en ood16 segun el audit de notas, por lo que la conducta no es uniforme.
- Riesgo de alucinacion general no cuantificado fuera de la prueba de entidades ficticias; el autor reporta 0 alucinaciones solo en ese escenario.
- Licencia Apache 2.0 en el adaptador, pero la licencia del modelo base no consta en la informacion disponible y debe verificarse antes de uso comercial.
- Requiere cargar el modelo base junto al adaptador, con la dependencia de versiones de PEFT y transformers que ello implica.
- Repositorio muy reciente (creado el 2026-12-25) y con pocas descargas (30) y 0 likes: ecosistema y soporte limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wassname/inkling-2-mini-zero-mc-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa de constituciones: https://constitutions.wassname.com/
- Repositorio del proyecto: https://github.com/wassname/character-constitutions
- Articulo arXiv 2605.02087: https://arxiv.org/abs/2605.02087
- Articulo arXiv 2607.26654: https://arxiv.org/abs/2607.26654
- Articulo arXiv 2610.00767: https://arxiv.org/abs/2610.00767
