# vogel61/Qwen4-35B-A3B-oQ3.5h-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5h-mtp es una cuantizacion mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario vogel61 en Hugging Face. Se trata de una version comprimida del modelo original de Qwen, orientada a la inferencia eficiente en hardware Apple Silicon mediante la libreria MLX. La cuantizacion se ha realizado con la herramienta oQ (oMLX v0.8.5), que aplica precision mixta por tensor en lugar de un unico nivel de bits global.

El modelo conserva la arquitectura MoE (mixture of experts) del original, con capacidades de vision y lenguaje (pipeline image-text-to-text), e incorpora una cabeza MTP (multi-token prediction) que permite decodificacion especulativa. El checkpoint ocupa 31,7 GB en disco y contiene 28.485 millones de parametros logicos, aunque el nombre comercial del modelo base sugiere 35B totales y 3B activos; los pesos reales almacenados en safetensors suman 28,48B.

La relevancia de esta ficha radica en que documenta una cuantizacion de muy bajo peso efectivo (8,911 bits por peso en el checkpoint completo, o 18,917 bits excluyendo la tabla de embeddings N-gram) que busca hacer viable un modelo multimodal de gran tamano en equipos con memoria unificada limitada. No obstante, la ausencia de model card detallada, benchmarks y licencia explicita limita su evaluacion para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con vision y cabeza MTP, segun tags (qwen4_moe) |
| Parametros totales | 28.485.631.187 (dato real de safetensors); el nombre del modelo base indica 35B |
| Parametros activos | 3B (segun el sufijo A3B del modelo base; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3, 4, 5, 6 y 8 bits con grupos de 64 o 128; BF16; U32; N-gram affine 4-bit grupo 32; media efectiva 8,911 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE), tal como indica el tag qwen4_moe y el sufijo A3B del nombre. La cuantizacion preserva esta estructura y anade componentes especificos: una torre de vision (0,447B parametros logicos, 0,832 GiB) que habilita la entrada image-text-to-text, una cabeza MTP (0,859B parametros, 0,452 GiB) para prediccion multi-token, y una tabla de embeddings N-gram de 20,480B parametros logicos que representa el 71,9% del total y se almacena en affine 4-bit con grupo 32 (5,00 bits/peso efectivos).

La cuantizacion oQ distribuye la precision de forma no uniforme: el lenguaje ocupa 6,699B parametros logicos en 16,344 GiB, mientras que la tabla N-gram concentra el grueso del almacenamiento (11,921 GiB). Los tensores en U32 (3,842B parametros, 14,312 GiB) corresponden probablemente a escalas y offsets de cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no verificadas en la model card.
- Procesamiento de imagen y texto: el pipeline image-text-to-text y la torre de vision de 0,447B parametros confirman capacidad multimodal.
- Decodificacion especulativa: la cabeza MTP (multi-token prediction) permite acelerar la generacion prediciendo varios tokens por paso.
- Codigo y matematicas: presumibles por herencia del modelo base, sin datos que lo confirmen.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar un modelo multimodal de ~28B parametros en Macs con memoria unificada de 32 GB o mas, aprovechando la tabla N-gram comprimida para reducir el peso en disco.
- Prototipado multimodal en escritorio: la torre de vision integrada permite experimentar con tareas image-text-to-text (descripcion de imagenes, VQA) sin depender de servicios en la nube.
- Investigacion sobre cuantizacion: el desglose por tensor y nivel de bits sirve como caso de estudio para analizar el impacto de la precision mixta en modelos MoE con embeddings N-gram grandes.
- Generacion de texto asistida en local: la decodificacion especulativa via MTP puede mejorar el throughput en tareas de generacion larga sobre hardware Apple.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de calidad frente al checkpoint original BF16 en tareas de razonamiento y vision.
- Despliegue en entornos con memoria limitada: al ocupar 31,7 GB en disco y ~29,5 GiB en memoria, cabe en estaciones de trabajo con 36-48 GB de RAM unificada, evitando GPUs dedicadas de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~29,5 GiB para cargar el checkpoint completo en memoria (31,7 GB en disco).
- Hardware objetivo: Apple Silicon con memoria unificada de 32 GB o superior (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max); la libreria MLX no esta pensada para GPUs NVIDIA.
- GPU dedicadas: no aplicable de forma nativa; requeriria conversion a otro formato (no incluida en el repo).
- Cabe en consumer GPU: no de forma directa; el formato MLX esta orientado a memoria unificada de Apple.
- Opciones de despliegue: MLX (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5h-mtp (este) | 28,48B (3B activos, segun nombre base) | no disponible | no disponible | safetensors MLX | Cuantizacion mixta oQ, vision, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | safetensors | Modelo original sin cuantizar |
| Otras cuantizaciones MLX de Qwen4 | no disponible | no disponible | no disponible | MLX | No se dispone de datos comparativos |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion mixta a 8,911 bits/peso efectivos (y 3,5 bits en algunos tensores) puede degradar la calidad respecto al modelo BF16 original, especialmente en tareas de razonamiento complejo y vision.
- La tabla N-gram de 20,48B parametros concentra el 71,9% del modelo; su cuantizacion a 4 bits con grupo 32 puede afectar al rendimiento en tareas dependientes de ese componente.
- No se publica licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen/Qwen4-35B-A3B.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El modelo tiene 0 descargas y 0 likes, sin validacion de la comunidad; su calidad no esta contrastada.
- El formato MLX limita el despliegue a hardware Apple; no es directamente portable a GPUs NVIDIA sin conversion.
- No se dispone de benchmarks que permitan verificar la fidelidad respecto al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vogel61/Qwen4-35B-A3B-oQ3.5h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
