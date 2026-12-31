# trymirai/Muse-Glimmer-1.5-30B-S

## Resumen
Muse-Glimmer-1.5-30B-S es una cuantificacion de 2 bits del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por trymirai (Mirai Labs) bajo licencia Apache-2.0. El checkpoint reduce el peso del modelo de lenguaje a 8,71 GB (10,70 GB en total incluyendo el codificador de vision Glimmer 1.5 Vision-L en 8 bits RTN) para permitir inferencia local eficiente en Apple silicon mediante el runtime uzu.

La cuantificacion emplea trellis-coded quantization con estructura tail-biting (estilo QTIP) y rotaciones Hadamard aleatorias de bloques de 128x128 para reducir valores atipicos (outliers) en los pesos. Segun la model card, el checkpoint alcanza 0,0696 KL y un 91,8 % de acuerdo top-1 frente al modelo base en BF16, con un rendimiento en evaluaciones de agentes practicamente identico.

Es relevante ahora porque demuestra que un modelo de aproximadamente 30.000 millones de parametros puede ejecutarse en equipos de consumo con silicon de Apple manteniendo calidad cercana a la del modelo original, ademas de incluir un asistente de decodificacion especulativa cuantificado en 2 bits (speculator/).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Meta; el checkpoint redistribuye pesos en trellis QTIP-style) |
| Parametros totales | 4.917.118.096 segun metadatos del Hub (el nombre indica un modelo base de 30B; la cifra de metadatos corresponde al checkpoint cuantificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit y 8-bit (2 bits para el cuerpo del modelo de lenguaje, 4 bits para la cabeza de salida y los embeddings mas frecuentes, 2 bits con red D4 para el resto de embeddings, 8-bit RTN para el codificador de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, libreria uzu |

## Arquitectura y entrenamiento
No se proporciona informacion detallada de la arquitectura interna del modelo base en la informacion disponible; segun la model card, esta se describe en la ficha de meta-models/Muse-Glimmer-1.5-30B. El checkpoint incluye un codificador de vision Glimmer 1.5 Vision-L cuantificado en 8 bits RTN con una proyeccion de parche (patch projection) en BF16, lo que implica que el modelo base es multimodal (lenguaje y vision).

El metodo de cuantificacion es Mirai Small 2.0: cuantizacion post-entrenamiento de trellis con emparejamiento de estados inicial y final (tail-biting), asignacion de bits por grupos de capas guiada por KL medido, y rotaciones Hadamard aleatorias de 128x128 para reducir outliers. La cabeza de salida y los embeddings mas frecuentes se almacenan en enteros de 4 bits; el resto de embeddings usa una red D4 de 2 bits. Se aplico cuantizacion post-entrenamiento seguida de destilacion consciente de cuantizacion (quantization-aware distillation). No se detallan datos de entrenamiento (tokens, composicion, RLHF/DPO) en la informacion disponible.

## Capacidades
- Generacion de texto (pipeline text-generation).
- Capacidad de vision por imagen segun la inclusion del codificador Glimmer 1.5 Vision-L, sujeta a un runtime que soporte Glimmer 1.5 vision.
- Razonamiento agente y tareas multi-paso evaluadas en benchmarks de agente (Terminal-Bench 2.1 y DABstep).
- Decodificacion especulativa mediante un asistente DFlash2 cuantificado en 2 bits incluido en speculator/.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados).
- Thinking mode / etiquetas think: no mencionado.

## Casos de uso
- Inferencia local en Apple silicon: ejecutar un modelo de clase 30B en un Mac con 16 GB o 32 GB de memoria unificada usando el runtime uzu, con un checkpoint de 10,70 GB totales; encaja en equipos donde un BF16 de 30B (unos 60 GB) no cabe.
- Automatizacion de tareas de terminal y agentes: la model card reporta un 88 % en Terminal-Bench 2.1 (34 tareas), por lo que resulta adecuado para agentes que ejecutan comandos y resuelven problemas de shell sin necesidad de infraestructura en la nube.
- Analitica de datos asistida por agente: con un 98 % en DABstep (38 tareas), encaja en pipelines que interpretan preguntas sobre conjuntos de datos tabulares.
- Procesamiento multimodal local: al incluir el codificador de vision Glimmer 1.5 Vision-L, sirve para tareas de comprension imagen-texto en entornos locales sin API externa, siempre que el runtime soporte vision.
- Desarrollo y pruebas de pipelines de agentes: util como checkpoint de bajo coste para validar flujos de herramienta y planeacion antes de desplegar el modelo BF16 completo.
- Decodificacion especulativa en produccion local: el asistente DFlash2 de 2 bits incluido permite acelerar la generacion sin salir del dispositivo, manteniendo la calidad del modelo objetivo.
- Prototipado en portatiles con GPU de consumo: el tamano de 8,71 GB de pesos de lenguaje hace viable experimentar con un modelo de clase 30B en hardware consumer (el soporte concreto para CUDA no se detalla).

## Benchmarks y rendimiento

| Evaluacion | Muse-Glimmer-1.5-30B-S | Muse-Glimmer-1.5-30B (BF16) |
|---|---|---|
| KL (romakl, 20 conversaciones) | 0,0696 | 0 (referencia) |
| Acuerdo top-1 vs BF16 | 91,8 % | — |
| Terminal-Bench 2.1 (34 tareas, 3 ejecuciones) | 88 % | 87 % |
| DABstep (38 tareas, 3 ejecuciones) | 98 % | 98 % |
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |

Nota: las evaluaciones de KL y agente corresponden unicamente al modelo de lenguaje; el checkpoint total incluye el codificador de vision.

## Requisitos de hardware
- Memoria: 8,71 GB para pesos del modelo de lenguaje; 10,70 GB para el checkpoint completo (incluye vision).
- Hardware recomendado: Apple silicon con macOS 27 o posterior (los desarrolladores lo preparan para inferencia local en Apple silicon); no se especifican modelos concretos de chip ni versiones de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple silicon; no se detalla compatibilidad ni rendimiento en GPU CUDA de consumo.
- Opciones de despliegue: runtime uzu a traves de la CLI de Mirai (`mirai --model trymirai/Muse-Glimmer-1.5-30B-S`); no se mencionan vLLM, llama.cpp, Ollama u otras.
- Latencia y throughput: no disponibles (la decodificacion especulativa con el asistente DFlash2 esta disponible para acelerar la generacion, sin cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trymirai/Muse-Glimmer-1.5-30B-S | 30B (checkpoint de 4,9B segun metadatos del Hub) | no disponible | 2-bit / 8-bit, safetensors (uzu) | Apache-2.0 | Hugging Face, 363 descargas |
| meta-models/Muse-Glimmer-1.5-30B | 30B (nombre) | no disponible | BF16 | Apache-2.0 | Hugging Face (modelo base) |
| meta-models/Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | BF16 (asistente para decodificacion especulativa) | Apache-2.0 | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La cuantificacion introduce una divergencia medida de 0,0696 KL respecto al modelo BF16; el acuerdo top-1 es del 91,8 %, por lo que un 8,2 % de tokens predichos difieren del modelo base.
- Las capacidades de vision requieren un runtime que soporte Glimmer 1.5 vision; el checkpoint de vision esta en 8-bit RTN, no en 2 bits, y las evaluaciones publicadas no cubren la rama visual.
- El runtime es especifico de Apple silicon (uzu, macOS 27+); no se documenta soporte para GPU CUDA ni otro backend.
- Los idiomas soportados no estan listados, por lo que no se puede garantizar el rendimiento multilingue.
- La longitud de contexto no esta documentada en la informacion disponible.
- El modelo puede alucinar como cualquier modelo de lenguaje; no se publican evaluaciones especificas de sesgo o seguridad para este checkpoint cuantificado.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones completas se remiten al fichero LICENSE del modelo base en meta-models/Muse-Glimmer-1.5-30B.
- Los benchmarks de agente (Terminal-Bench 2.1 y DABstep) cuentan con 34 y 38 tareas respectivamente, una muestra pequena, y solo se ejecutaron tres veces por tarea.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-1.5-30B-S
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Ficha del modelo base (README): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/README.md
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Asistente DFlash2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Licencia del asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/blob/f8417c127ef82fd30337acd210ea2a89c9f9f65c/LICENSE
- Repositorio de uzu: https://github.com/trymirai/uzu
- Blog de cuantizacion de Mirai: https://trymirai.com/blog/quantization
