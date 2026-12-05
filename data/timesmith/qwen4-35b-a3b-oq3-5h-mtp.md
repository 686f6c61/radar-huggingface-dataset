# timesmith/Qwen4-35B-A3B-oQ3.5h-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5h-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) publicado por el equipo Qwen de Alibaba. Esta version concreta la ha producido el usuario timesmith mediante la herramienta oQ (oMLX v0.8.5), que aplica precision mixta por tensor segun su sensibilidad. El checkpoint resultante ocupa 31,7 GB y esta pensado para ejecutarse en Apple Silicon a traves de MLX.

El modelo conserva la estructura original: un tronco de lenguaje de unos 6,7 mil millones de parametros logicos, una tabla de embeddings N-gram de 20,48 mil millones de parametros, un modulo de vision de 0,447 mil millones y una cabeza MTP (multi-token prediction) de 0,859 mil millones. En total suman 28.485 millones de parametros logicos, con un promedio efectivo de 8,911 bits por peso en el checkpoint completo y 18,917 bits por peso si se excluye la tabla N-gram.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion mixta poco habitual (asignacion de 3 a 8 bits por tensor mas una tabla N-gram a 4 bits), y por otro advierte de que se trata de un artefacto sin descargas, sin licencia declarada y sin model card completa, por lo que su uso en produccion exige verificacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y modulo de vision |
| Parametros totales | 28.485 millones (logicos); 6.699 millones en el tronco de lenguaje |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3/4/5/6/8 bits, BF16, U32, N-gram affine 4 bits (grupo 32); promedio 8,911 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors con libreria MLX |
| Tamano del repositorio | 31,7 GB (29,549 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con un tronco de lenguaje de 6,699 mil millones de parametros y una tabla de embeddings N-gram de 20,48 mil millones de parametros, que representa el 71,9 % del total de pesos logicos. Incorpora ademas un modulo de vision de 0,447 mil millones de parametros, lo que sugiere capacidades multimodales, y una cabeza MTP de 0,859 mil millones orientada a decodificacion especulativa o prediccion multi-token.

La cuantizacion aplicada por oQ distribuye la precision de forma no uniforme: el 2,096 % de los pesos logicos queda en affine 3 bits, el 4,326 % en 4 bits, el 0,948 % en 5 bits, el 3,232 % en 6 bits, el 2,25 % en 8 bits, el 1,76 % en BF16 y el 13,488 % en U32 (probablemente escalas y metadatos). La tabla N-gram se almacena en affine 4 bits con grupo 32. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el tronco de lenguaje de 6,7 mil millones de parametros soporta tareas generativas generales.
- Procesamiento de vision: el modulo de vision de 0,447 mil millones de parametros apunta a entrada de imagenes, aunque no se detalla su funcionamiento.
- Prediccion multi-token: la cabeza MTP de 0,859 mil millones puede acelerar la decodificacion mediante especulacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 31,7 GB permiten ejecutar el modelo en equipos con memoria unificada de 48 GB o superior, util para prototipado sin GPU dedicada.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve para estudiar el impacto de asignar 3 a 8 bits por tensor en la calidad final frente a cuantizaciones uniformes.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir ganancias de throughput en generacion autoregresiva.
- Experimentacion multimodal: el modulo de vision posibilita pruebas de descripcion de imagenes o respuesta a preguntas visuales, siempre que se valide su calidad.
- Generacion de texto asistida en local: para tareas de redaccion o resumen en entornos sin conexion, con la advertencia de que la calidad tras cuantizacion agresiva no esta documentada.
- Banco de pruebas de herramientas de cuantizacion: util para comparar oQ frente a otras tecnicas (GPTQ, AWQ, GGUF) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 32 GB para cargar el checkpoint completo; recomendable 48 GB o mas para margen de contexto y cache KV.
- GPU recomendadas: Apple Silicon con memoria unificada (M2 Ultra, M3 Max, M4 Max); no es compatible de forma nativa con CUDA sin conversion.
- Cabe en GPU de consumo: si, en equipos Apple con 48 GB o mas; en GPU NVIDIA consumer (RTX 4090, 24 GB) no cabe sin cuantizacion adicional o conversion de formato.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm para inferencia; no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5h-mtp | 28,485 B (logicos) | no disponible | no disponible | safetensors MLX | Hugging Face |
| Qwen4-35B-A3B (original) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras cuantizaciones oQ del mismo base | no disponible | no disponible | no disponible | safetensors MLX | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue.
- El checkpoint tiene 0 descargas y 0 likes, sin validacion comunitaria; la calidad de la cuantizacion no esta contrastada.
- La cuantizacion a 3 bits en parte de los pesos puede degradar tareas sensibles (matematicas, codigo, razonamiento largo).
- No hay informacion sobre sesgos, alucinacion ni idiomas soportados.
- El formato MLX limita el despliegue a ecosistema Apple; no hay pesos GGUF ni compatibilidad con CUDA.
- El modulo de vision y la cabeza MTP no estan documentados en cuanto a su uso o calidad.
- La fecha de creacion (2026-12-05) y la ausencia de pipeline o model card completa obligan a tratar el artefacto como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/timesmith/Qwen4-35B-A3B-oQ3.5h-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
