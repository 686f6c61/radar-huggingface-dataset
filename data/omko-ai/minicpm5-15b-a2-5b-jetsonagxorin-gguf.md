# omko-ai/MiniCPM5-15B-A2.5B-JetsonAGXOrin-GGUF

## Resumen

MiniCPM5-15B-A2.5B-JetsonAGXOrin-GGUF es un repositorio de despliegue optimizado por omko-ai para ejecutar el modelo MoE MiniCPM5-15B-A2.5B de OpenBMB en una NVIDIA Jetson AGX Orin de 32 GB. No contiene pesos propios: distribuye un wheel de `omko`, el codigo fuente parcheado de llama.cpp y un script que compila el runtime en la propia placa. El modelo base es un mixture-of-experts de 15.000 millones de parametros totales con 2.500 millones activos por token.

El objetivo del repositorio es acelerar la decodificacion en hardware embebido. Segun la model card, la build parcheada alcanza 84,1 tok/s frente a los 31,4 tok/s de llama.cpp estandar en la misma placa, un factor de aproximadamente 2,7 veces, sin degradar la fidelidad respecto al modelo original BF16 (90,2 % de coincidencia en el siguiente token y KLD medio de 0,087 sobre 123.446 tokens). Es relevante porque demuestra que un modelo MoE de 15B puede servirse a velocidad interactiva en un dispositivo de borde con 32 GB de memoria unificada.

El repositorio se publico el 15 de diciembre de 2026 y se actualizo el 17 de diciembre de 2026. La licencia del proyecto es OOML, mientras que el modelo base se distribuye bajo la licencia de OpenBMB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer; detalles internos no disponibles |
| Parametros totales | 15B |
| Parametros activos | 2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ2_S (fichero de 5,3 GB, 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | OOML (proyecto); licencia del modelo base no disponible |
| Formato de pesos | GGUF; el repositorio no incluye pesos, solo runtime y scripts |

## Arquitectura y entrenamiento

El modelo base, openbmb/MiniCPM5-15B-A2.5B, es un mixture-of-experts con 15B de parametros totales y 2,5B activos por token. La model card del repositorio no detalla la arquitectura interna (numero de capas, dimension de atencion, mecanismo de enrutamiento) ni los datos de entrenamiento, el numero de tokens vistos o si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta la longitud de contexto ni la composicion multilingue del dataset.

La innovacion tecnica del repositorio es el parche de llama.cpp: kernels CUDA especificos para la cuantizacion IQ2_S del fichero en la ruta de decodificacion de un token. El parche se distribuye como codigo fuente (`runtime/llama-server-source.tar.gz`, sha256 `80af8166ea2b6ff39370e70875fe0afc61b7892b80c3a3bcfcc7939b873d1a23`) y `omko` lo compila en la placa la primera vez que se arranca el modelo (aproximadamente una hora, build cacheada). El wheel `omko-0.6.7-py3-none-any.whl` tiene sha256 `da78c05160e05ef6173ba85f054f148c7d17975a6b0c29a323b4d60d7b3a6790`.

## Capacidades

- Generacion de texto autoregresiva en llama.cpp con backend CUDA.
- Razonamiento, codigo, matematicas y uso de herramientas: la evaluacion de calidad del repositorio usa 60 prompts de chat publico, programacion, tool-use, matematicas y conjuntos multilingues, lo que indica que el modelo base cubre esas categorias.
- Servidor con API compatible con OpenAI en `http://127.0.0.1:8080/v1`, apto para integrarse con agentes y aplicaciones existentes.
- Capacidades multilingues: no se detallan los idiomas soportados.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Inferencia de borde en robotica y drones: el modelo cabe en los 32 GB de memoria unificada de la Jetson AGX Orin con el fichero IQ2_S de 5,3 GB y decodifica a 84,1 tok/s, suficiente para bucles de decision en tiempo real con latencia subsegundo por token.
- Asistentes locales sin conexion: el servidor OpenAI-compatible permite conectar clientes existentes a un modelo de 15B que corre integramente en la placa, sin enviar datos a la nube.
- Automatizacion de codigo en entornos industriales: la evaluacion del repositorio incluye prompts de programacion y tool-use, de modo que el modelo puede generar parches o invocar funciones en pipelines locales de fabrica.
- Analisis de documentos y preguntas y respuestas sobre texto: el modelo base es de solo texto y el repositorio no documenta vision, por lo que se usa para resumen y extraccion sobre texto ya digitalizado.
- Prototipado de agentes multi-paso: el soporte de tool-use y la API OpenAI-compatible permiten encadenar llamadas a funciones locales (sensores, bases de datos, APIs internas) sin infraestructura adicional.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `omko bench` y metricas de fidelidad (same top token y KLD) que permiten medir el impacto de la cuantizacion IQ2_S frente al BF16 original en el propio hardware.

## Benchmarks y rendimiento

| Metrica | llama.cpp estandar | llama.cpp con parches de omko |
|---|---|---|
| Velocidad de generacion (tok/s) | 31,4 | 84,1 |
| Same top token | 90,2 % | 90,2 % |
| Mean KLD | 0,087 | 0,087 |

Condiciones de medida: Jetson AGX Orin 32 GB, Linux con JetPack 6.2, modo de potencia MAXN, un unico stream, dos prompts de 128 tokens greedy, peticiones en caliente, mismo fichero IQ2_S de 5,3 GB en ambas filas. La fidelidad se mide frente al modelo BF16 original sobre 123.446 tokens generados por el propio modelo original a partir de 60 prompts de chat, codigo, tool-use, matematicas y multilingue, sin usar esos prompts para construir las builds. El KLD se calcula sobre los 1.024 tokens mas probables del original y solo es comparable dentro de la misma columna.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero IQ2_S ocupa 5,3 GB; en la Jetson AGX Orin de 32 GB cabe con amplio margen para el contexto KV. El modelo BF16 original no cabe en la placa.
- GPU recomendada: NVIDIA Jetson AGX Orin 32 GB con JetPack 6 (CUDA 12.6 en `/usr/local/cuda`). Es el unico hardware validado en la model card.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de escritorio; los parches CUDA estan orientados a Jetson.
- Despliegue: `omko serve omko-ai/MiniCPM5-15B-A2.5B-JetsonAGXOrin-GGUF`, que compila llama.cpp b12969 con el parche y expone una API OpenAI-compatible en el puerto 8080. Requiere `cmake`, `g++`, `git` y acceso a red para descargar el codigo de llama.cpp una vez.
- Latencia y throughput: 84,1 tok/s de decodificacion en un stream (medido en MAXN). No se informa de latencia de prefill ni de throughput con batching.
- Herramientas de diagnostico: `omko doctor` comprueba dispositivo CUDA y memoria; `omko bench` mide la velocidad de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (base) | 15B | 2,5B | no disponible | no disponible | Hugging Face (openbmb) |
| omko-ai/MiniCPM5-15B-A2.5B-JetsonAGXOrin-GGUF | 15B | 2,5B | no disponible | OOML | Hugging Face (omko-ai) |
| omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF | 15B | 2,5B | no disponible | no disponible | Hugging Face (omko-ai) |

No se dispone de datos de modelos comparables de otros autores (parametros, contexto, rendimiento) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: hay que descargar el GGUF IQ2_S de 5,3 GB desde omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF, con la dependencia de red y de espacio que ello implica.
- La primera ejecucion compila llama.cpp desde fuente en la placa (aproximadamente una hora); no es un despliegue inmediato.
- La cuantizacion IQ2_S de 2 bits introduce deriva en las probabilidades: 9,8 % de tokens con siguiente token distinto al BF16 original y KLD medio de 0,087. Para tareas sensibles a la fidelidad conviene validar con `omko bench` y con prompts propios.
- Las metricas de velocidad y fidelidad solo estan verificadas en Jetson AGX Orin 32 GB con JetPack 6.2 y modo MAXN; en otros modos de potencia o con batching el rendimiento no esta documentado.
- No se documentan sesgos conocidos, riesgo de alucinacion, longitud de contexto ni idiomas soportados del modelo base.
- La licencia OOML del proyecto y la licencia del modelo base no estan detalladas en la informacion disponible; conviene revisar el archivo LICENSE antes de un uso comercial.
- El repositorio tiene 60 descargas y 0 likes en el momento de la consulta: es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-JetsonAGXOrin-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF con los pesos: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- llama.cpp: https://github.com/ggml-org/llama.cpp
