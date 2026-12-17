# SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw

## Resumen

Swift-Qwen4-35B-A3B-EXL3-4.17bpw es una cuantizacion EXL3 realizada por SharkQuant sobre el checkpoint de ajuste fino Swift-Qwen4-35B-A3B de UkisAI, que a su vez deriva del modelo base Qwen4-35B-A3B. La cuantizacion se genero directamente desde los pesos BF16 con ExLlamaV3 y emplea una asignacion mixta de precision: expertos enrutados en 4 bits, backbone de atencion y expertos compartidos en 8 bits, y cabeza del modelo de lenguaje en 5 bits, con una media de 4,16868 bits por peso en el decodificador.

El modelo es de arquitectura MoE (mixture of experts) con capacidad de vision, tool calling y decodificacion especulativa, orientado a despliegue en hardware Intel Arc (Battlemage B70) mediante el servidor xe-serve. Su relevancia radica en que demuestra que un modelo MoE de 35B con vision puede servirse en una unica GPU de consumo profesional de 32 GB a velocidades superiores a 200 tokens/s con un cliente y casi 671 tokens/s agregados con 16 clientes, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 35B nominales (10.090.264.192 parametros en metadatos del Hub) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura) |
| Longitud de contexto | 524.288 tokens en pool compartido (configuracion de servido con 16 slots) |
| Tipos de cuantizacion | EXL3 4,17 bpw (expertos enrutados 4 bits, atencion y expertos compartidos 8 bits, cabeza LM 5 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de un modelo mucho mayor. El checkpoint Swift de UkisAI es un ajuste fino del base; SharkQuant realizo unicamente la conversion a EXL3 desde BF16 sin entrenamiento adicional, por lo que las capacidades del modelo son las del ajuste fino original.

La cuantizacion EXL3 aplica precision mixta por tipo de capa: 4 bits para los expertos enrutados (la mayor parte de los parametros), 8 bits para las capas de atencion y los expertos compartidos, y 5 bits para la cabeza de salida. La model card menciona soporte de decodificacion especulativa mediante borradores como Glimpse v1 y DBlaze-FT, con drafting adaptativo de hasta siete tokens, 16 slots, KV en INT8 y un pool de contexto compartido de 524.288 tokens. Tambien se documenta el uso de una tabla PLE externa almacenada en ZFS, con una reduccion de lecturas fisicas de NVMe de 57,97 GiB a 359,8 MiB (unas 165 veces menos bytes leidos) en las pruebas del autor.

## Capacidades

- Generacion de texto conversacional y multimodal (pipeline image-text-to-text).
- Razonamiento y modo thinking, desactivable en las peticiones de servido.
- Tool calling y function calling, validado con 136/136 comprobaciones de herramientas simuladas en dos turnos por build.
- Soporte de agentes y razonamiento multi-paso (benchmark agentico propio del autor).
- Capacidades de vision por entrada de imagen y texto.
- Decodificacion especulativa con borradores externos (Glimpse v1, DBlaze-FT).
- Servido concurrente con batching y pool de contexto compartido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un pool de contexto compartido de 524.288 tokens entre 16 slots, lo que permite mantener historiales largos sin reiniciar la sesion y atender a varios usuarios en paralelo en una sola GPU de 32 GB.
- Generacion de codigo en produccion: soporta tool calling y function calling, por lo que puede integrarse en pipelines de CI/CD como agente que invoca herramientas de compilacion, tests o despliegue, con modo thinking desactivable para reducir latencia en tareas rutinarias.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, permite extraer informacion de capturas, diagramas o formularios y responder preguntas sobre ellos en el mismo flujo conversacional.
- Asistentes agenticos multi-paso: el benchmark agentico del autor (275,6 tok/s en Swift EXL3 4.17) y el soporte de tool calling lo hacen adecuado para agentes que encadenan varias llamadas a herramientas por peticion.
- Servido de alto rendimiento en hardware Intel Arc: con 211,5 tok/s por cliente y 670,7 tok/s agregados en 16 clientes sobre una Arc Pro B70, es una opcion para equipos que despliegan inferencia en GPU Intel en lugar de NVIDIA.
- Evaluacion y prototipado de cuantizaciones: al ser una cuantizacion EXL3 de 4,17 bpw con comparativas publicadas frente a XeBit4.9 y EXL3 6.08, sirve como referencia para decidir el equilibrio entre precision y velocidad en despliegues MoE.
- Procesamiento por lotes con contexto largo: el pool compartido de 524.288 tokens y el batching permiten procesar lotes de documentos o conversaciones en una sola instancia.

## Benchmarks y rendimiento

Rendimiento de servido en una Intel Arc Pro B70 de 32 GB (16 slots, KV INT8, pool de 524.288 tokens, 1.024 tokens por cliente, incluye prefill):

| Clientes | v0.15.0 combinado (tok/s) | RC4 combinado (tok/s) | v0.15.0 mediana por stream (tok/s) | v0.15.0 board J/token |
|---:|---:|---:|---:|---:|
| 1 | 211,5 | 222,0 | 211,7 | 1,074 |
| 2 | 243,1 | 244,0 | 130,7 | 1,036 |
| 4 | 404,5 | 402,8 | 111,2 | 0,637 |
| 8 | 534,5 | 540,5 | 69,7 | 0,482 |
| 9 | 496,1 | 496,5 | 55,4 | 0,517 |
| 12 | 581,2 | 580,7 | 48,7 | 0,453 |
| 16 | 670,7 | 669,8 | 42,2 | 0,396 |

Comparativa de velocidad de decodificacion con una peticion (workload de ocho categorias, DBlaze-FT adaptativo, tras prefill):

| Checkpoint | Mixto (tok/s) | Agentico (tok/s) | Short checks | Board J/token |
|---|---:|---:|---:|---:|
| Qwen4 base · EXL3 4.17 | 292,8 | 262,0 | 33/34 | 1,062 |
| Swift · XeBit4.9 | 306,7 | 290,7 | 34/34 | 0,938 |
| Swift · EXL3 6.08 | 254,7 | 243,0 | 33/34 | 1,262 |
| Swift · EXL3 4.17 (esta release) | 295,6 | 275,6 | 34/34 | 1,059 |

Otras metricas publicadas: 164 lotes cronometrados con 831.488 tokens de salida, cero errores de peticion y cero tokens de prompt en cache; 136/136 comprobaciones de herramientas simuladas en dos turnos; coincidencia 16/16 en hash de texto visible y recuento de tokens entre builds con caches activas. En pruebas de 256 tokens, un cliente alcanzo 177,0 tok/s en v0.15.0 y 163,9 tok/s en RC4. No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 41,1 GB, pero el checkpoint esta disenado para caber en una GPU de 32 GB con 16 slots, KV INT8 y pool de contexto compartido; la tabla PLE externa puede residir en almacenamiento ZFS, lo que reduce la huella en VRAM.
- GPU recomendadas: Intel Arc Pro B70 de 32 GB (Battlemage), hardware para el que se publicaron los benchmarks; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Arc Pro B70 de 32 GB; no hay datos para GPUs consumer de 24 GB o menos.
- Opciones de despliegue: xe-serve (servidor del ecosistema ExLlamaV3 para Intel Arc), libreria exllamav3; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: 211,5 tok/s con un cliente y 670,7 tok/s agregados con 16 clientes en una B70; mediana de 42,2 tok/s por stream a 16 clientes; 1,059 J/token en el workload mixto.
- Almacenamiento: se recomienda un dataset ZFS dedicado de 4 KiB sin compresion para la tabla PLE externa, con reduccion documentada de lecturas NVMe de 57,97 GiB a 359,8 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B EXL3 4.17 (este) | 35B MoE (A3B) | 524.288 tokens (pool de 16 slots) | 295,6 tok/s mixto, 275,6 tok/s agentico en B70 | Apache 2.0 | Hugging Face, libreria exllamav3 |
| Swift-Qwen4-35B-A3B XeBit4.9 | 35B MoE (A3B) | no disponible | 306,7 tok/s mixto, 290,7 tok/s agentico en B70 | Apache 2.0 (heredada) | Hugging Face |
| Swift-Qwen4-35B-A3B EXL3 6.08 | 35B MoE (A3B) | no disponible | 254,7 tok/s mixto, 243,0 tok/s agentico en B70 | Apache 2.0 (heredada) | Hugging Face |
| Qwen4-35B-A3B base EXL3 4.17 | 35B MoE (A3B) | no disponible | 292,8 tok/s mixto, 262,0 tok/s agentico en B70 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 4,17 bpw introduce perdida de precision frente al BF16 original; el autor indica explicitamente que los benchmarks son de servido y no una comparacion de precision con Swift BF16.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que no se puede evaluar la degradacion de exactitud frente al modelo base.
- Los datos de rendimiento provienen de una unica GPU Intel Arc Pro B70 y de builds concretos de xe-serve; no hay mediciones en NVIDIA ni en otras configuraciones.
- Existe una diferencia documentada entre builds: una comprobacion greedy inicial coincidio solo en 3/16 respuestas cuando los presupuestos de cache del host diferian, y la causa de esa diferencia de arranque sigue abierta.
- El rendimiento con decodificacion especulativa cae bruscamente al superar ocho slots: los borradores aceptados aportaron el 43,6% de la salida con 8 clientes, el 0,6% con 9 y el 0,28% con 16, de modo que la mayor parte del throughput a 16 clientes proviene de batching ordinario.
- El modelo hereda los sesgos y el riesgo de alucinacion del ajuste fino Swift y del base Qwen4; no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Los idiomas soportados no estan disponibles en la informacion proporcionada, por lo que no se puede garantizar el rendimiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base y del ajuste fino Swift de UkisAI antes de desplegar en produccion.
- El despliegue depende del ecosistema exllamav3 y xe-serve, con soporte limitado fuera de hardware Intel Arc; la disponibilidad de herramientas de terceros es reducida (94 descargas y 2 likes en el Hub en el momento de la consulta).
- La tabla PLE externa requiere almacenamiento adicional y una configuracion especifica de ZFS para evitar lecturas excesivas de NVMe.

## Enlaces

- Hugging Face: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ajuste fino Swift de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Borrador Glimpse v1: https://huggingface.co/SergiioB/Glimpse-Qwen4-35B-A3B/tree/8b259dd604d7c5141ac29b0c4c860921f85565d6
- xe-serve (repositorio): https://github.com/SergiioB/xe-serve
- Guia de hardware de xe-serve v0.15.0: https://github.com/SergiioB/xe-serve/blob/v0.15.0/docs/HARDWARE-SETUP-GUIDE.md
- Resultado previo de servido (issue #163): https://github.com/SergiioB/xe-serve/issues/163
- Prueba de almacenamiento ZFS para PLE (issue #93): https://github.com/SergiioB/xe-serve/issues/93
- Pull request #138 de xe-serve: https://github.com/SergiioB/xe-serve/pull/138
