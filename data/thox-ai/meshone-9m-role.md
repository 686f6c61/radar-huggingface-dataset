# Thox-ai/MeshOne-9M-role

## Resumen

MeshOne-9M-role es un modelo de lenguaje de 8,9 millones de parámetros desarrollado por Thox-ai, concebido como la "voz de nodo" del dispositivo MeshOne de la familia THOX. Se trata de un fine-tune del modelo base ThoxMicro-1bit-9M, que emplea una arquitectura BitNet b1.58 con pesos ternarios (-1, 0, +1), lo que permite su despliegue en hardware de muy bajas prestaciones. El modelo se distribuye tanto en formato TERN1 (para el runtime propio del nodo MeshOne) como en GGUF Q8_0 para llama.cpp y Ollama.

El modelo no está pensado como un asistente general ni como un sistema de razonamiento: su función es dar una identidad y una voz consistente al nodo MeshOne cuando ningún ordenador THOX responde. Es capaz de identificarse, reconocer peticiones de acción por su tipo y declarar explícitamente que no puede ejecutarlas mientras está desconectado, además de rechazar preguntas sobre información que no puede conocer. Por diseño no almacena hechos corporativos ni funciona como modelo de respuesta a preguntas.

Su relevancia radica en su tamaño extremo (menos de 10 MB en cuantización Q8_0) y en su enfoque local-first para dispositivos edge, lo que lo convierte en un caso de estudio sobre los límites prácticos de los modelos ternarios ultrapequeños. La model card lo marca explícitamente como modelo de investigación publicado, validado en host contra dos runtimes TERN1 y como GGUF en Ollama, pero sin mediciones de rendimiento en el propio hardware MeshOne.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BitNet b1.58 (transformer con pesos ternarios) |
| Parametros totales | 8.917.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 (ThoxAir) / 32.768 (ThoxMini, ThoxClip, ThoxKey) |
| Tipos de cuantizacion | Q8_0 (GGUF, 10 MB); formato TERN1 nativo (4.420.028 B) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q8_0), TERN1 (artefacto de dispositivo) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer con pesos ternarios BitNet b1.58, en la que cada peso toma uno de tres valores (-1, 0, +1). Esta eleccion reduce drasticamente el coste de almacenamiento y de computo, y es la razon por la que el modelo completo cabe en unos pocos megabytes. El modelo base ThoxMicro-1bit-9M aporta los pesos ternarios preentrenados; sobre el se ha realizado un fine-tune especifico sobre un corpus de roles de MeshOne ("MeshOne role corpus") para dotar al nodo de una voz e identidad propias.

El GGUF se genero mediante un script (`tern1_to_gguf.py`) que dequantiza los tensores TERN1 (trit times scale) para producir el fichero Q8_0. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La plantilla de prompt es `<|user|>\n{prompt}\n<|thox|>\n`, con parada en el siguiente marcador `<|` y decodificacion greedy. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto conversacional breve y de baja latencia en ingles.
- Identificacion propia ("who are you") como voz del nodo MeshOne.
- Reconocimiento de peticiones de accion por su tipo y declaracion explicita de que no puede ejecutarlas mientras esta desconectado.
- Rechazo de preguntas sobre informacion que no puede conocer (no retiene hechos corporativos por diseno).
- No soporta tool calling ni function calling (la model card indica "tool calls not supported" y el modelo Ollama no declara la capacidad de herramientas).
- No soporta razonamiento matematico ni de sentido comun medible (0,0% en GSM8K, MATH L1-4 y ARC-Challenge).
- Multilingue: no disponible; solo ingles.

## Casos de uso

- Voz de identidad de dispositivo edge: el modelo responde a preguntas como "who are you" con una identidad consistente de nodo MeshOne, adecuado para dar personalidad a dispositivos THOX sin coste de almacenamiento apreciable (10 MB en Q8_0).
- Reconocimiento y declinacion de acciones offline: cuando el usuario pide una accion que el nodo no puede ejecutar, el modelo la clasifica por tipo y responde que no puede llevarla a cabo mientras esta desconectado, lo que evita falsas promesas en interfaces de voz.
- Filtro de cortesia en asistentes de bolsillo: al rechazar preguntas fuera de su conocimiento, sirve como capa de contencion en dispositivos con recursos minimos (ThoxAir con 4 GB, pico de 213 MB).
- Demostracion educativa de modelos ternarios: su tamano (8,9 M de parametros, 4,4 MB en TERN1) lo hace idoneo para ensenar el funcionamiento de BitNet b1.58 y de la cuantizacion Q8_0 en cursos y talleres.
- Prueba de concepto de despliegue local-first: integrado via Ollama (`ollama run Thox-ai/meshone-9m-role`) o mediante el runtime de referencia `thoxtern.c`, sirve para validar pipelines de inferencia en hardware embebido (Allwinner A733, RV1103).
- Nodo de reserva en arquitecturas mesh: actua como respuesta por defecto cuando ningun ordenador THOX de la malla esta disponible, manteniendo la conversacion con el usuario a nivel de identidad y estado.

## Benchmarks y rendimiento

Evaluacion estandar THOX, ejecutada el 2026-12-11 sobre el modelo Ollama publicado, 150 items por conjunto, ollama 0.40.13, sin modo thinking, semilla por item y prompt de sistema plano.

| Test | Base (ThoxMicro-1bit-9M) | MeshOne-9M-role |
|---|---|---|
| GSM8K accuracy | 0,0% | 0,0% |
| MATH L1-4 accuracy | 0,0% | 0,0% |
| ARC-Challenge accuracy | 0,0% | 0,0% |
| GSM8K median reply tokens | 57 | 25 |
| MATH median reply tokens | 46 | 25 |
| ARC median reply tokens | 32 | 28 |
| Tool calls (native / exact) | no soportado | no soportado |

La model card advierte que los conjuntos son pequenos (±4 puntos a 150 items, ±7 a 50) y medidos en un solo PC, por lo que las cifras cercanas deben tratarse como empates. El unico efecto medible del fine-tune es la reduccion de la longitud mediana de respuesta, no la precision.

## Requisitos de hardware

- VRAM/RAM estimada: 213 MB de pico en ThoxAir (4 GB, contexto 8.192) y 412 MB de pico en ThoxMini, ThoxClip y ThoxKey (12 GB u 8 GB, contexto 32.768), segun mediciones de la model card.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU y hardware embebido (Allwinner A733, XIAO ESP32-S3 Sense, RV1103). Cabe en cualquier GPU consumer, pero no se justifica su uso en ellas.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, aunque el objetivo es despliegue en dispositivo.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/meshone-9m-role`), llama.cpp (GGUF Q8_0), runtime de referencia TERN1 (`thoxtern.c` compilado con `gcc -O2`), e instalacion en nodo MeshOne via `python3 -m meshone_brain install-node-model`.
- Latencia y throughput: no medidos en la placa MeshOne segun la propia model card ("tokens-per-second and memory on that board are not yet measured").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MeshOne-9M-role | 8,9 M | 8.192-32.768 | apache-2.0 | GGUF, TERN1 | Fine-tune de rol, sin tool calling, 0% en benchmarks de razonamiento |
| ThoxMicro-1bit-9M (base) | 8,9 M | no disponible | no disponible | no disponible | Modelo base ternario; mismo 0% en benchmarks, respuestas mas largas |
| ThoxKey-9M-role | 8,9 M | no disponible | no disponible | no disponible | Otro fine-tune de rol de la misma familia THOX, con manifiesto schema 2 |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada; la comparativa se limita a la propia familia THOX.

## Limitaciones y advertencias

- Precision nula en razonamiento: 0,0% en GSM8K, MATH L1-4 y ARC-Challenge; no debe usarse para matematicas, logica ni respuesta a preguntas factuales.
- No soporta tool calling ni function calling; el modelo Ollama no declara la capacidad de herramientas.
- Solo ingles; no hay soporte multilingue documentado.
- No retiene hechos corporativos por diseno; no es un modelo de question-answering.
- Estado de investigacion: la model card lo marca como "PUBLISHED, RESEARCH MODEL"; el rendimiento en la placa MeshOne (tokens/s, memoria) no se ha medido.
- Riesgo de alucinacion: aunque el fine-tune ensena a rechazar preguntas que no puede conocer, no se documentan evaluaciones especificas de alucinacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia apache-2.0, permisiva para uso comercial, pero el modelo base y su procedencia deben verificarse por separado.
- Las cifras de benchmark provienen de un unico PC y conjuntos pequenos; no deben extrapolarse sin cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/MeshOne-9M-role
- Modelo base: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M
- Runtime de referencia TERN1: `ttracx/thoxmicro` (`runtime/tern1-linux/thoxtern.c`)
- Script de conversion a GGUF: `ttracx/meshone` (`training/node-voice/tern1_to_gguf.py`)
- Repositorio MeshOne: `ttracx/meshone`
- Paper de BitNet b1.58: no disponible en la informacion proporcionada
- Demo o blog: no disponible en la informacion proporcionada
