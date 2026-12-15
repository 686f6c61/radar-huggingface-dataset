# STRML/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw es una cuantizacion del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario STRML y disenada especificamente para el motor de inferencia sushi, nativo para Apple Silicon. El objetivo es ajustar el modelo completo, incluyendo expertos enrutados, trunk, lm_head, torre de vision y tablas Engram, para que quepa residente en un Mac de 256 GB de memoria unificada.

La cuantizacion utiliza el formato STQ (Sushi Tensor Quantization) con distintos esquemas por componente: codewords bidimensionales pair1 a 2,72 bits de media para los expertos enrutados, spec1 a 5 bits para el trunk y 6 bits para lm_head, y afin de 4 bits para los embeddings. El modelo conserva la arquitectura MoE del original, soporta contexto de hasta 1.048.576 tokens, incluye capacidad de vision (pipeline image-text-to-text) y decodificacion especulativa DSpark con tres etapas.

Es relevante porque demuestra una via practica para ejecutar modelos MoE de gran tamano en hardware de consumo de gama alta (Mac con 256 GB), algo que normalmente requiere GPUs de centro de datos. El repositorio ocupa 400,1 GB en disco, de los cuales 183,5 GiB son pesos y 189,1 GiB corresponden a tablas Engram que se transmiten desde SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v41), transformer con expertos enrutados, torre de vision y decodificacion especulativa DSpark |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | STQ pair1 (2,72 bits de media, grupos de 3,5/3/2,5 bits por capa) en expertos enrutados; STQ spec1 a 5 bits en trunk; STQ spec1 a 6 bits en lm_head; afin de 4 bits en embeddings; FP8 E4M3 con escalas E8M0 en tablas Engram; bf16 en torre de vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato propietario STQ para el motor sushi) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia DeepSeek V4.1 con 40 capas y 384 expertos enrutados por capa, segun la tabla de componentes de la model card. La cuantizacion se calibro sobre 906.240 tokens del corpus 6pCorpus-1m utilizando capturas de Hessian en orden layer-major, lo que permite asignar precision por capa y por componente de forma adaptativa.

La innovacion principal de esta publicacion es el esquema STQ, que emplea codewords bidimensionales (pair1-w16-v1) con orden de tiles pair-major para los expertos, y codewords spec1 (spec1-w15) para el trunk y lm_head. Ademas, se incluye la decodificacion especulativa DSpark con tres etapas: los expertos de etapa usan STQ pair1 a 2,5 bits y el trunk de etapa STQ spec1 a 5 bits. Las tablas Engram se mantienen en los pesos originales FP8 E4M3 con escalas E8M0 y se transmiten en streaming desde SSD, lo que explica que casi la mitad del repositorio (189,1 GiB) sean tablas Engram. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (pipeline conversational).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision incluida en bf16.
- Razonamiento y generacion de codigo, heredados del modelo base DeepSeek V4.1.
- Contexto extendido de hasta 1.048.576 tokens, adecuado para tareas de recuperacion y analisis de documentos largos.
- Decodificacion especulativa DSpark con tres etapas para acelerar la generacion.
- Soporte de arquitectura MoE con 40 capas x 384 expertos enrutados.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac de 256 GB: el modelo esta dimensionado para residir completamente en memoria unificada de un Mac con 256 GB, permitiendo ejecutar un MoE de gran tamano sin GPU dedicada.
- Analisis de documentos largos: con 1.048.576 tokens de contexto, se puede procesar libros completos, bases de codigo o expedientes extensos en una sola pasada.
- Asistentes conversacionales multimodales: la torre de vision en bf16 permite responder preguntas sobre imagenes dentro de conversaciones multi-turno.
- Generacion de codigo asistida: el modelo base DeepSeek V4.1 esta orientado a tareas de programacion, y la cuantizacion preserva el trunk a 5 bits y lm_head a 6 bits para mantener calidad en la salida.
- Prototipado e investigacion en Apple Silicon: el motor sushi y el formato STQ permiten experimentar con cuantizacion agresiva (2,72 bits de media) en hardware de consumo.
- Despliegue con decodificacion especulativa: las tres etapas DSpark incluidas reducen la latencia en generacion autoregresiva, util en aplicaciones interactivas.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia para comparar STQ frente a otras tecnicas en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: disenado para un Mac con 256 GB de memoria unificada; el modelo debe residir completamente en memoria.
- Almacenamiento: 400,1 GB en disco (372,6 GiB), de los cuales 183,5 GiB son pesos y 189,1 GiB son tablas Engram que se transmiten desde SSD.
- GPU: exclusivamente Apple Silicon con macOS 26.2 o posterior; no es compatible con GPUs NVIDIA ni con otros motores.
- Motor de inferencia: solo sushi (https://github.com/beamivalice/sushi); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | no disponible | 1.048.576 | MIT | Hugging Face, solo motor sushi en Apple Silicon |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | Hugging Face |
| Otras cuantizaciones del modelo base | no disponible | no disponible | MIT | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusivo para Apple Silicon con macOS 26.2 o posterior y el motor sushi; no funciona en GPUs NVIDIA ni en otros frameworks.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de pesos.
- La cuantizacion a 2,72 bits de media en expertos enrutados puede degradar la calidad frente al modelo base en tareas sensibles.
- Las tablas Engram se transmiten desde SSD, lo que puede introducir latencia dependiente del almacenamiento.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- La licencia MIT permite uso comercial, pero la dependencia del motor sushi y de macOS limita el despliegue en produccion a entornos Apple.
- No se han publicado benchmarks que validen el rendimiento tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/STRML/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve: https://github.com/ddalcu/mlx-serve
