# sijirama/Qwen4-35B-A3B-Mixed-GGUF

## Resumen

Qwen4-35B-A3B-Mixed-GGUF es una cuantizacion GGUF de precision mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario sijirama. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen, con 56.376.690.560 parametros totales segun el dato real de safetensors y 3.000 millones de parametros activos por token (la designacion A3B del nombre). Esta version empaqueta los pesos en un unico fichero GGUF de 32.745.782.752 bytes (aproximadamente 30,50 GiB) pensado para inferencia con llama.cpp.

El problema que resuelve esta publicacion es el de reducir el coste de memoria del modelo sin degradar de forma apreciable la calidad de las salidas. Para ello el autor aplica una mezcla de cuantizaciones: la mayoria de los expertos enrutados en Q4_K, seis tensores de up-projection seleccionados en Q3_K calibrado, las matrices del spine en Q8_0, los embeddings y la cabeza de salida en Q6_K y la tabla n-gram/Engram completa en Q4_0. No hay poda de expertos ni de filas de la tabla n-gram.

La relevancia practica de esta ficha es doble. Por un lado, documenta una tecnica de cuantizacion mixta con validacion empirica frente al modelo BF16 y a otras dos cuantizaciones publicas (Unsloth y Bartowski). Por otro, demuestra que con offloading de expertos a CPU el modelo puede ejecutarse con un pico de VRAM de tan solo 2,87 GiB, lo que abre la puerta a equipos con GPU modestas y 32 GB de RAM. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE), segun la designacion A3B del modelo base |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | 3.000 millones por token (segun la designacion A3B del nombre; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible (los benchmarks se hicieron con -c 4096, pero no se confirma el maximo del modelo) |
| Tipos de cuantizacion | GGUF de precision mixta: Q4_K (expertos), Q3_K (6 tensores up-projection), Q8_0 (spine), Q6_K (embeddings y cabeza), Q4_0 (tabla n-gram/Engram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 32.745.782.752 bytes, ~30,50 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 56.376.690.560 parametros totales y una activacion de aproximadamente 3.000 millones de parametros por token. Esta publicacion no entrena ni ajusta el modelo: es una cuantizacion post-entrenamiento que toma los pesos del modelo base en la revision 849378c8db0d4537b7c6731738147378729d8920 y los recomprime en precision mixta. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

La innovacion tecnica de esta publicacion esta en la asignacion de precision por tipo de tensor. Los expertos enrutados, que son la mayor parte del peso, van en Q4_K; seis tensores de up-projection concretos (capas 0, 1, 6, 36, 37 y 39) se bajan a Q3_K calibrado, un cambio que segun el autor ahorro 214 MB respecto a la version v6 manteniendo la calidad medida. Las matrices del spine se mantienen en Q8_0, los embeddings y la cabeza de salida en Q6_K, y la tabla n-gram/Engram completa en Q4_0. El autor indica que cambios mas agresivos en expertos y Engram fallaron sus comprobaciones y se descartaron. No se aplico poda de expertos ni de filas de la tabla n-gram.

## Capacidades

- Generacion de texto conversacional: la model card etiqueta el modelo como conversational y text-generation.
- Razonamiento matematico: las pruebas de validacion incluyen problemas de GSM8K resueltos correctamente (seis de seis en el conjunto fresco).
- Generacion de codigo: las pruebas incluyen problemas de HumanEval verificados con tests unitarios (seis de seis en el conjunto fresco).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no documenta los idiomas soportados.
- Capacidades especiales (vision, audio, modo thinking): no disponible. El modelo se declara text-only.
- Despliegue con offloading de expertos a CPU: capacidad operativa destacable, con 41,0 tok/s en el host de prueba y 2,87 GiB de VRAM pico.

## Casos de uso

- Inferencia en equipos con GPU de gama consumer: gracias al offloading de expertos a CPU, el modelo puede ejecutarse con un pico de VRAM de 2,87 GiB (o 2,74 GiB en el caso de la RTX 3070 de 8 GB), lo que permite desplegarlo en portatiles con 32 GB de RAM, 8 GB de VRAM y SSD rapido. Es adecuado porque el autor valido este escenario con comprobaciones de humo y problemas matematicos.
- Asistente conversacional local: el modelo es text-only y conversational, y con llama-server se puede levantar un endpoint compatible con la API de OpenAI (tag endpoints_compatible) para integrarlo en aplicaciones de chat sin depender de la nube.
- Generacion de codigo en pipelines de desarrollo: dado que supero las pruebas de HumanEval del autor con tests unitarios, puede usarse para autocompletado o generacion de funciones en entornos con recursos limitados, siempre con revision humana.
- Razonamiento matematico asistido: los problemas de GSM8K resueltos en la validacion sugieren utilidad para tutoria o resolucion de problemas paso a paso, aunque el tamano de la muestra es pequeno.
- Prototipado e investigacion de tecnicas de cuantizacion: la ficha detalla la asignacion de precision por tensor y las metricas KLD, lo que la convierte en una referencia util para quien investigue cuantizacion mixta en modelos MoE.
- Despliegue en servidores con CPU potente y GPU modesta: el resultado de 41,0 tok/s con expertos en CPU en un EPYC 7663 con ocho hilos sugiere que un servidor con buena RAM y ancho de banda puede servir el modelo con una GPU pequena dedicada a las capas no-expertas.
- Evaluacion comparativa de cuantizaciones: al incluir comparaciones con Unsloth UD-IQ4_XS y Bartowski IQ4_XS con la misma build de llama.cpp y el mismo hardware, sirve como caso de estudio para elegir una cuantizacion segun el equilibrio entre tamano, KLD y velocidad.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor. Las pruebas se hicieron en una A40 con la misma build de llama.cpp y ocho hilos de CPU. La velocidad se mide en tokens generados por segundo con un benchmark corto de tres repeticiones (128 tokens de prompt y 128 generados).

| Modelo | Tamano | KLD a BF16 (menor mejor) | GPU tok/s | CPU-expert tok/s |
|---|---:|---:|---:|---:|
| Este modelo (v7) | 32,75 GB | 0,08451 | 83,1 | 41,0 |
| Unsloth UD-IQ4_XS | 32,04 GB | 0,09547 | 86,0 | 36,6 |
| Bartowski IQ4_XS | 32,23 GB | 0,09431 | 86,8 | 35,3 |

Los tres modelos pasaron 12 de 12 comprobaciones frescas: seis problemas de matematicas GSM8K y seis de codigo HumanEval verificados con tests unitarios. El modelo de esta ficha tambien paso una criba previa de 16 comprobaciones de generacion.

Memoria medida (pico muestreado de VRAM en el dispositivo):

| Modo | VRAM pico |
|---|---:|
| Expertos en GPU | 19,39 GiB |
| Expertos en CPU | 2,87 GiB |

Prueba adicional en hardware fisico: RTX 3070 de 8 GB con limite de 24 GB de RAM de host, expertos en CPU y almacenamiento NVMe. Alcanzo 40,6 tok/s con 2,74 GiB de VRAM pico; el pico de RAM en las comprobaciones matematicas muestreadas llego a unos 21,2 GB, incluyendo paginas de fichero mapeadas.

El autor advierte que el KLD cubre 2.174 posiciones en 24 casos cortos de texto, codigo y matematicas, y que las 12 comprobaciones frescas son una muestra pequena, no puntuaciones completas de GSM8K o HumanEval. Los resultados no demuestran que esta cuantizacion supere a las demas de forma general.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,39 GiB con todos los expertos en GPU; 2,87 GiB con expertos en CPU (solo memoria de GPU, no memoria total).
- RAM y almacenamiento: el fichero ocupa 32.745.782.752 bytes (~30,50 GiB); con expertos en CPU se necesita ademas RAM de sistema. En la prueba con RTX 3070 el pico de RAM muestreado fue de unos 21,2 GB.
- GPU recomendadas: A40 (hardware de las pruebas), RTX 3070 de 8 GB (validada con offloading). No hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, con offloading de expertos a CPU; el autor sugiere un portatil con 32 GB de RAM, 8 GB de VRAM y SSD rapido como combinacion interesante, aunque advierte que la prueba se hizo en un EPYC 7663 de servidor, no en una CPU de portatil.
- Opciones de despliegue: llama.cpp (build probada con el commit 489b7443e8611f256bef3bdd0d3344ec4510060d). Comando con GPU: `llama-server -m Qwen4-35B-A3B-Mixed.gguf -ngl 99 --fit off -c 4096 -np 1 -t 8`. Con expertos en CPU: anadir `--cpu-moe`. No hay datos sobre vLLM, Ollama o TGI.
- Latencia y throughput: 83,1 tok/s en GPU (A40) y 41,0 tok/s con expertos en CPU (EPYC 7663, ocho hilos); 40,6 tok/s en la RTX 3070 con offloading. Medidos en benchmarks cortos de 128+128 tokens.
- Limitaciones de hardware: el autor indica que el contexto largo no se valido y que el uso de memoria puede crecer con contextos mas largos. El ancho de banda de memoria, el almacenamiento y la refrigeracion afectan al rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD a BF16 | GPU tok/s | CPU-expert tok/s | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| Este modelo (v7) | 56.376.690.560 totales, ~3B activos | no disponible | 0,08451 | 83,1 | 41,0 | Apache 2.0 | Hugging Face (sijirama) |
| Unsloth UD-IQ4_XS | mismo modelo base | no disponible | 0,09547 | 86,0 | 36,6 | Apache 2.0 (heredada del base) | Hugging Face (unsloth) |
| Bartowski IQ4_XS | mismo modelo base | no disponible | 0,09431 | 86,8 | 35,3 | Apache 2.0 (heredada del base) | Hugging Face (bartowski) |

Las tres alternativas son cuantizaciones del mismo modelo base Qwen/Qwen4-35B-A3B, por lo que comparten parametros, arquitectura y licencia. La diferencia esta en el esquema de cuantizacion, el tamano del fichero, la fidelidad al BF16 medida por KLD y la velocidad. No se dispone de comparaciones con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada. La validacion se limita a 12 comprobaciones frescas y un KLD sobre 24 casos cortos, insuficiente para caracterizar el comportamiento en produccion.
- Limitaciones de contexto: el autor no valido el uso con contexto largo y advierte que la memoria puede crecer con contextos mayores. Los benchmarks usan -c 4096.
- Limitaciones de idioma: no se documentan los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B y las condiciones de sus pesos originales.
- Caveats de produccion: las metricas de velocidad y VRAM provienen de benchmarks cortos de tres repeticiones y no garantizan el rendimiento en otros hosts; el resultado de 40,6 tok/s es especifico del host probado (EPYC 7663), no una promesa para portatiles. La build de llama.cpp esta fijada a un commit concreto y puede requerir compilacion especifica para la CPU del host. No se aplico poda de expertos ni de la tabla n-gram, por lo que el fichero es algo mayor y mas lento en GPU que las alternativas IQ4_XS.
- Madurez de la publicacion: 0 descargas y 0 likes en el momento de la ficha, creada el 2026-12-06; es una publicacion reciente y con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sijirama/Qwen4-35B-A3B-Mixed-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revision 849378c8db0d4537b7c6731738147378729d8920)
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF (revision 85a51187d937d87d799be9a10fa30732ee31432c)
- Cuantizacion de Bartowski: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF (revision beca70cfdea28322e3ed11e224848936fb0ccfc6)
- llama.cpp (build probada, commit 489b7443e8611f256bef3bdd0d3344ec4510060d): https://github.com/ggml-org/llama.cpp
- SHA-256 del fichero GGUF: ddcabe7da801d9600f037e21b3e4302e0d90a7b768e3754538f92e3913d2d2c1
