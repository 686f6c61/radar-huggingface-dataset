# nuspy/Swift-Qwen4-35B-A3B-NVFP4-Basalt

## Resumen

Swift-Qwen4-35B-A3B-NVFP4-Basalt es un empaquetado en formato Basalt (version 2 del formato, extension `.basalt`) de los pesos del modelo Swift-Qwen4-35B-A3B de UkisAI, un derivado de Qwen4-35B-A3B de Alibaba Qwen orientado a razonamiento eficiente. El modelo base tiene 35.000 millones de parametros totales con 3.000 millones activos por token, lo que lo situa en la categoria de modelos MoE de gran tamano pero coste de inferencia reducido. El repositorio no modifica los pesos: solo cambia su almacenamiento, cuantizando los expertos enrutados a NVFP4 e incorporando un drafter de decodificacion especulativa.

El pack esta disenado para ejecutarse en GPU NVIDIA Blackwell (serie RTX 50), con los expertos enrutados residiendo en RAM y copias en la VRAM de la tarjeta segun capacidad disponible. Incluye ademas la torre de vision del checkpoint original, la capa MTP y el drafter DFlash 2 de RadixArk para decodificacion especulativa. El archivo ocupa 34.266.827.482 bytes (31,9 GiB).

Su relevancia actual radica en que permite ejecutar un modelo de razonamiento de 35B parametros con cuantizacion de 4 bits de punto flotante (NVFP4) y decodificacion especulativa en hardware de consumo de gama alta, con una reduccion medida de tokens generados frente al modelo base en tareas de razonamiento y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B; incluye torre de vision, capa MTP y drafter DFlash 2 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), IQ4_NL (tabla n-gram por capa), int8 (proyecciones densas y cabeza de salida), FP8 (hyper-connections) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato Basalt version 2); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos por token. Swift-Qwen4-35B-A3B es un derivado de UkisAI orientado a "efficient-thinking", es decir, a reducir el numero de tokens de razonamiento generados manteniendo la precision. La arquitectura incluye una torre de vision (capacidad multimodal) y una capa MTP (multi-token prediction).

El pack Basalt aplica la receta de cuantizacion del pack Qwen4-35B-A3B de Basalt, omitiendo el primer paso (estadisticas de uso de expertos, no recopiladas para este modelo). Los expertos enrutados se almacenan en NVFP4 sin calibracion frente al uso de expertos; las proyecciones densas y la cabeza de salida en filas int8; las hyper-connections en filas FP8; y una tabla n-gram IQ4_NL por capa de embedding. Se anade como seccion propia el drafter de bloques DFlash 2 de RadixArk (Apache-2.0) para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento en multiples niveles de esfuerzo (`reasoning_effort`, con `max` equivalente al `xhigh` del modelo original).
- Generacion de codigo y resolucion de problemas matematicos (verificados en la comparativa con tareas de aritmetica y funciones Python).
- Capacidad multimodal mediante la torre de vision incluida en el checkpoint.
- Decodificacion especulativa mediante el drafter DFlash 2 integrado.
- Multi-token prediction (capa MTP) para acelerar la generacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico y aritmetico de precision: el modelo reduce el numero de tokens generados frente al base en tareas aritmeticas (755 frente a 2.498 tokens en un conteo de enteros; 7.095 frente a 21.292 en un producto de 18 digitos), lo que lo hace adecuado para pipelines donde el coste por token de razonamiento es critico.
- Generacion y correccion de codigo en produccion: verificado en tareas de fusion de intervalos, cache LRU y correccion de una funcion Fibonacci; puede integrarse en pipelines de revision de codigo donde la eficiencia en tokens importa.
- Despliegue en estaciones de trabajo con RTX 5090: el pack esta disenado para GPU Blackwell con expertos en RAM, permitiendo ejecutar un MoE de 35B en hardware de consumo de gama alta.
- Servicio compatible con OpenAI: el servidor de Basalt expone una API compatible con OpenAI, lo que permite integrarlo en aplicaciones existentes sin cambios de cliente.
- Aceleracion de inferencia mediante decodificacion especulativa: el drafter DFlash 2 reduce el tiempo de generacion (13 s frente a 16 s en la comparativa de seis tareas), util en entornos de baja latencia.
- Procesamiento multimodal: la torre de vision incluida permite tareas de comprension de imagen, aunque no se detallan capacidades concretas en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se midieron perplejidad ni divergencia KL frente al modelo BF16, y que las puntuaciones de la model card de UkisAI corresponden al modelo BF16, no a este pack.

La unica comparativa disponible es una prueba de seis tareas con respuesta verificable automaticamente, una ejecucion por tarea, en RTX 5090 a 600 W, `reasoning_effort` max, temperatura 0.6, top-p 0.95, semilla 7:

| Modelo | Tareas correctas | Tokens generados | Segundos |
|---|---|---|---|
| Qwen4-35B-A3B (base) | 6 de 6 | 27.529 | 29 |
| Swift, sin drafter | 6 de 6 | 10.644 | 16 |
| Swift, con drafter DFlash 2 (este archivo) | 6 de 6 | 10.644 | 13 |

Swift uso menos tokens que el base en cinco de las seis tareas; el base uso menos en la correccion de Fibonacci (559 frente a 778). Con y sin drafter los tokens generados fueron identicos.

## Requisitos de hardware

- GPU NVIDIA Blackwell (serie RTX 50) obligatoria; el autor indica RTX 5090 como referencia.
- El archivo `.basalt` ocupa 31,9 GiB (34.266.827.482 bytes); los expertos enrutados residen en RAM y la GPU mantiene copias segun capacidad disponible, por lo que se requiere RAM del sistema suficiente para alojar los expertos no residentes en VRAM.
- VRAM estimada para inferencia: no disponible de forma exacta; depende del numero de expertos que se mantengan en la tarjeta.
- No es compatible con GPU consumer no Blackwell (no RTX 4090, no A100/H100 segun la informacion disponible, ya que el formato NVFP4 y el motor Basalt requieren arquitectura Blackwell).
- Opciones de despliegue: `basalt serve Swift-Qwen4-35B-A3B-NVFP4.basalt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la comparativa de seis tareas, 13 segundos con drafter frente a 16 sin drafter y 29 del modelo base; no se proporcionan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-NVFP4-Basalt (este) | 35B totales / 3B activos | no disponible | 6/6 tareas, 10.644 tokens, 13 s | Apache-2.0 | Hugging Face, formato Basalt |
| Qwen4-35B-A3B (base, pack Basalt NVFP4) | 35B totales / 3B activos | no disponible | 6/6 tareas, 27.529 tokens, 29 s | Apache-2.0 | Hugging Face, formato Basalt |
| Swift-Qwen4-35B-A3B (BF16, UkisAI) | 35B totales / 3B activos | no disponible | puntuaciones de la model card de UkisAI (no aplicables a este pack) | Apache-2.0 | Hugging Face, BF16 |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El pack solo cambia el formato de almacenamiento de los pesos de UkisAI; no se ha medido perplejidad ni divergencia KL frente al modelo BF16, por lo que no hay garantia cuantitativa de fidelidad numerica mas alla de las seis tareas de prueba.
- Las seis tareas de la comparativa son una comprobacion de que la conversion no rompio el modelo, no una medida de calidad.
- Requiere GPU NVIDIA Blackwell (RTX 50) y un build de Basalt con soporte para la arquitectura `qwen4`; no es portable a otros motores de inferencia (no GGUF, no safetensors).
- Los expertos enrutados se cuantizaron a NVFP4 sin calibracion frente al uso de expertos, lo que puede introducir degradacion en tareas no cubiertas por la prueba.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B (Alibaba Qwen, Apache-2.0) y el drafter DFlash 2 es de RadixArk (Apache-2.0); conviene revisar las condiciones de cada componente.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es un pack recien publicado y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/nuspy/Swift-Qwen4-35B-A3B-NVFP4-Basalt
- Modelo base (UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original (Alibaba Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
