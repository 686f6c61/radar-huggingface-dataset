# poisonxa/PXA-Muse-Glimmer-1.5-30B-GGUF

## Resumen

PXA-Muse-Glimmer-1.5-30B-GGUF es una cuantizacion en formato PXQN (propietario de PXA Labs, publicado bajo el usuario poisonxa) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, un modelo de 27.854.794.240 parametros de pesos completos orientado a tareas image-text-to-text (entrada de imagen y texto, salida de texto). El repositorio ofrece tres variantes de cuantizacion disenadas para tarjetas graficas de 11-12 GB y 16-32 GB, mas un proyector visual (mmproj) en Q8_0 que debe colocarse junto al modelo para habilitar la lectura de imagenes.

El modelo base, Muse-Glimmer-1.5-30B, no es un modelo de mezcla de expertos: los 30.000 millones de pesos se activan en cada token, lo que lo hace mas lento que un MoE de tamano equivalente como Qwen4 35B-A3B. Incluye un modo de razonamiento previo a la respuesta (etiquetas think) que PXA trunca a 2.000 tokens para reservar espacio a la respuesta. El repositorio se publica bajo licencia Apache-2.0 y requiere el runtime PXA 6.0 o superior, ya que otras herramientas (llama.cpp, Ollama, vLLM) no abren archivos PXQN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); no MoE, todos los pesos activos por token |
| Parametros totales | 27.854.794.240 (metadatos Hub; el autor lo denomina 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens en una Tesla P100 con el archivo de 13,92 GB; 32.768 tokens con el archivo de 16,02 GB |
| Tipos de cuantizacion | PXQN (propietario de PXA): variantes de 11,96 GB, 13,92 GB y 16,02 GB; proyector visual mmproj en Q8_0 (2,06 GB) |
| Idiomas soportados | No disponible (el autor indica que se probaron ocho idiomas, sin listarlos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF con cuantizacion PXQN (requiere PXA 6.0 o superior) |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo base como un transformer multimodal denso de 27.854.794.240 parametros, con soporte de entrada de imagen y texto mediante un proyector visual separado (mmproj) distribuido en cuantizacion Q8_0. El autor senala explicitamente que el modelo no tiene expertos: todos los pesos participan en el calculo de cada token, lo que tiene implicaciones directas de latencia frente a arquitecturas MoE de tamano similar. El modelo incorpora un modo de pensamiento previo a la respuesta (etiquetas think) que el runtime PXA cierra automaticamente tras 2.000 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF, DPO u otras. La cuantizacion PXQN fue realizada por el equipo de PXA Labs: segun la model card, los pesos se convirtieron a PXQN sin modificar nada mas. El proyector visual procede del archivo Q8_0 de ggml-org/Muse-Glimmer-1.5-30B-GGUF, sin cambios.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Razonamiento previo a la respuesta mediante etiquetas think, con cierre automatico a 2.000 tokens en PXA.
- Comprension de imagenes: descripcion de imagenes y preguntas de seguimiento sobre la misma imagen (requiere el archivo mmproj Q8_0).
- Generacion de codigo y explicaciones tecnicas (el autor menciona pruebas con codigo, relatos y explicaciones).
- Soporte de tool calling y salida en JSON.
- Capacidad multilingue: se probaron ocho idiomas, aunque la lista concreta no esta disponible.
- Conversaciones concurrentes: el autor reporta pruebas con cuatro chats simultaneos.
- Contexto largo: probado con un texto de aproximadamente 19.000 tokens.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto a texto y mantener conversaciones multi-turno con hasta 65.536 tokens de contexto en el archivo de 13,92 GB sobre una P100, lo que permite hilos largos con historial completo.
- Descripcion y analisis de imagenes en entornos con GPU de gama antigua: con el archivo de 13,92 GB y el mmproj Q8_0 en una Tesla P100, el autor reporta una descripcion de imagen en 34 segundos y una pregunta de seguimiento en 19 segundos, viable para procesamiento por lotes no interactivo.
- Generacion de codigo asistida: el soporte de tool calling y JSON permite integrar el modelo en pipelines que invocan funciones o APIs, con la advertencia de que el runtime debe ser PXA 6.0 o superior.
- Agentes conversacionales con razonamiento: el modo think previo a la respuesta es adecuado para tareas de varios pasos donde se requiere planificacion antes de actuar, aunque el truncado a 2.000 tokens limita razonamientos muy extensos.
- Procesamiento de documentos largos: con 65.536 tokens de contexto en el archivo de 13,92 GB, el modelo puede resumir o responder preguntas sobre documentos extensos (probado con textos de unos 19.000 tokens).
- Despliegue en hardware legacy: las variantes de 11,96 GB y 13,92 GB estan pensadas para GTX 1080 Ti (11-12 GB) y Tesla P100/V100 (16 GB), lo que permite reutilizar GPUs de centros de datos o estaciones de trabajo antiguas.
- Servicio multiusuario ligero: el autor reporta pruebas con cuatro chats concurrentes en una P100 con el archivo de 13,92 GB, adecuado para prototipos o equipos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona metricas propias de fidelidad y velocidad frente al original en 8 bits:

| Archivo | Distancia al original (KL, menor es mejor) | Siguiente palabra igual al original | Escritura (tok/s, P100) | Lectura (tok/s, P100) |
|---|---|---|---|---|
| 11,96 GB | 0,098 | 88,5 % | 33,6 | 243 |
| 13,92 GB | 0,053 | 91,0 % | 29,7 | 248 |
| 16,02 GB | 0,019 | 94,6 % | 26,7 | 255 |

Las metricas de fidelidad se midieron sobre 20 textos escritos por personas; la velocidad con PXA 6.0.0 en Linux, sin decodificacion especulativa, promediando seis respuestas para escritura y un texto de unos 2.800 tokens para lectura.

## Requisitos de hardware

- VRAM estimada: 11,96 GB (GTX 1080 Ti, 11-12 GB), 13,92 GB (Tesla P100/V100 de 16 GB) y 16,02 GB (tarjetas de 16, 24 o 32 GB). El proyector visual mmproj Q8_0 anade 2,06 GB.
- GPU recomendadas: Tesla P100 16 GB, Tesla V100 16 GB, GTX 1080 Ti 11 GB; el archivo de 16,02 GB puede usar tarjetas de 24-32 GB.
- Memoria de sistema: aproximadamente 5 GB de RAM de PC con el archivo de 13,92 GB en una P100.
- Opciones de despliegue: exclusivamente el runtime PXA 6.0 o superior (github.com/poisonxa16/pxa). Otras herramientas como llama.cpp, Ollama, vLLM o TGI no abren archivos PXQN.
- Latencia y throughput: 26,7-33,6 tokens/s en escritura y 243-255 tokens/s en lectura sobre una Tesla P100 16 GB. En imagen, 34 segundos para describir una imagen y 19 segundos para una pregunta de seguimiento con el archivo de 13,92 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de sus cuantizaciones que permitan una comparacion cuantitativa con alternativas. La unica referencia comparativa en la informacion disponible es la del propio autor, que senala que, al ser un modelo denso, es mas lento que un MoE de tamano similar como Qwen4 35B-A3B. No se dispone de datos de parametros, contexto, rendimiento ni licencia de ese modelo en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| PXA-Muse-Glimmer-1.5-30B-GGUF | 27,85 B (denso) | 32.768-65.536 tokens | Apache-2.0 | PXQN, solo PXA 6.0+ |
| Muse-Glimmer-1.5-30B (base) | 30 B (denso) | No disponible | Apache-2.0 | Safetensors (original) |
| Qwen4 35B-A3B (mencionado por el autor) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia total del runtime PXA: los archivos PXQN no se abren con llama.cpp, Ollama, vLLM ni otras herramientas estandar; el modelo queda ligado al ecosistema PXA.
- Version minima obligatoria: PXA 5.1.0 y anteriores no reconocen este modelo; es necesario PXA 6.0 o superior.
- Formato propietario: PXQN es un formato de cuantizacion no estandar, lo que limita la portabilidad y la verificacion independiente de los pesos.
- Sin datos de entrenamiento ni evaluacion independiente: no hay informacion sobre composicion del dataset, alineamiento (RLHF/DPO) ni benchmarks publicos, lo que dificulta evaluar sesgos y fiabilidad.
- Razonamiento truncado: el cierre automatico del bloque think a 2.000 tokens puede cortar cadenas de razonamiento largas.
- Modelo denso: al activar todos los pesos por token, la latencia es mayor que la de MoE de tamano equivalente, lo que limita el uso interactivo en GPU de gama antigua.
- Idiomas no listados: aunque se probaron ocho idiomas, no se especifica cuales ni su calidad relativa, por lo que no se puede garantizar cobertura multilingue concreta.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual del modelo base; en tareas de vision y contexto largo conviene validar las salidas.
- Licencia: Apache-2.0 permite uso comercial, pero el proyector visual y el modelo base deben cumplir tambien sus respectivas condiciones Apache-2.0 (ver LICENSE y NOTICE del repositorio).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/poisonxa/PXA-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Proyector visual (origen): https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Runtime PXA: https://github.com/poisonxa16/pxa
