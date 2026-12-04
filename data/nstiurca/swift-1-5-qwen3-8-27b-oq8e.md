# nstiurca/Swift-1.5-Qwen3.8-27b-oQ8e

## Resumen

Swift-1.5-Qwen3.8-27b-oQ8e es una cuantizacion de precision mixta del modelo Qwen3.8-27b, publicada por el usuario nstiurca en Hugging Face. El checkpoint se ha generado con oQ (oMLX v0.8.4), una herramienta de cuantizacion de precision mixta orientada al ecosistema MLX de Apple, y esta pensado para ejecutarse sobre Apple Silicon mediante la libreria MLX. El modelo base pertenece a la familia Qwen3.5, segun los tags del repositorio, e incorpora un modulo de vision ademas del modelo de lenguaje.

El checkpoint completo ocupa 27.357 millones de parametros logicos almacenados en 29.5 GB, con un promedio efectivo de 8.627 bits por peso. La mayor parte de los pesos (98,306 %) se almacena en formato affine de 8 bits con grupo de 64, mientras que un 1,694 % se mantiene en BF16, presumiblemente capas sensibles a la cuantizacion. Esta mezcla busca conservar calidad en las capas criticas sin disparar el tamano del checkpoint.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de cuantizacion de un modelo multimodal de ~27B para hardware de consumo Apple; por otro, la informacion publicada por el autor es muy limitada (sin model card descriptiva, sin benchmarks, sin licencia declarada), lo que obliga a marcar numerosos campos como "no disponible" y a tratar el modelo con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags; detalles no disponibles) |
| Parametros totales | 27.356.728.560 (27,357B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: affine 8-bit grupo 64 (98,306 % de los pesos) + BF16 (1,694 %); promedio efectivo 8,627 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx; compatible con MLX, no GGUF) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.8-27b mas alla de los tags del repositorio (`qwen3_5`), que apuntan a la familia Qwen3.5. El desglose de almacenamiento del checkpoint indica dos componentes: un modelo de lenguaje de 26,896B parametros y un modulo de vision de 0,461B parametros, lo que confirma que se trata de un modelo multimodal con torre visual. No se especifican el tipo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada es la cuantizacion de precision mixta con oQ (oMLX v0.8.4). El autor indica que el checkpoint fue re-cuantizado el 2026-12-04 y recomienda volver a descargarlo si se tenia una copia anterior. La estrategia mantiene en BF16 un 1,694 % de los pesos (0,463B parametros, 0,863 GiB) y cuantiza el resto a 8 bits con grupo de 64, lo que sugiere que las capas preservadas en BF16 son las mas sensibles (posiblemente embeddings, cabezas de salida o capas del modulo de vision). No se detalla el criterio de seleccion de capas ni el proceso de calibracion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.5 (sin confirmacion explicita en la model card).
- Procesamiento de imagenes: el checkpoint incluye un modulo de vision de 0,461B parametros, por lo que se espera soporte de entrada visual, aunque no se documentan tareas concretas (VQA, OCR, captioning).
- Razonamiento y codigo: no disponible; no hay informacion que lo confirme ni que lo descarte.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint esta en formato MLX y ocupa 29,5 GB, por lo que encaja en equipos con 32 GB o 64 GB de memoria unificada. Es el caso de uso principal y el unico claramente soportado por el formato.
- Prototipado de aplicaciones multimodales en local: el modulo de vision permite experimentar con tareas imagen-texto sin depender de APIs externas, util para investigadores que quieran validar pipelines antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones: al ser una cuantizacion mixta 8-bit, sirve para medir la perdida de calidad frente al modelo original en tareas concretas del equipo, siempre que se disponga de un conjunto de evaluacion propio.
- Desarrollo de asistentes conversacionales offline: para escenarios con requisitos de privacidad donde los datos no pueden salir del dispositivo, el modelo puede ejecutarse integramente en local sobre MLX.
- Fines educativos y de investigacion: util para estudiar el impacto de la cuantizacion de precision mixta en modelos multimodales de ~27B, comparando capas en BF16 frente a 8-bit.
- Integracion en herramientas de escritorio para macOS: al usar MLX, puede embeberse en aplicaciones nativas de Apple Silicon que necesiten generacion de texto o descripcion de imagenes sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 29,5 GB en disco y 27,475 GiB de almacenamiento de tensores; en inferencia se necesita al menos esa cantidad mas el overhead de activaciones y cache KV, por lo que se recomienda un minimo de 32 GB de memoria unificada y, para contextos largos, 64 GB o mas.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (M1 Max, M2 Max, M3 Max, M4 Max, M2 Ultra, M3 Ultra). El formato MLX no esta pensado para GPUs NVIDIA o AMD.
- GPU de consumo: si, en Mac con chip de la familia M Max o Ultra. No cabe en equipos con 16 GB ni en la mayoria de GPUs NVIDIA de consumo por incompatibilidad de formato.
- Opciones de despliegue: MLX (libreria oficial) y oMLX; no hay pesos GGUF publicados, por lo que llama.cpp u Ollama no son aplicables directamente sin conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27b-oQ8e | 27,357B | no disponible | safetensors MLX (8-bit mixto) | no disponible | Cuantizacion de comunidad, sin benchmarks publicados |
| Qwen3.8-27b (modelo base) | 27B aprox. | no disponible | safetensors BF16 | no disponible | Referencia de calidad; requiere ~54 GB en BF16 |
| Otras cuantizaciones MLX 8-bit de modelos Qwen de ~27B | ~27B | no disponible | safetensors MLX | segun autor | Alternativas de comunidad con esquema de cuantizacion distinto |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas concretas.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad; no hay garantia sobre el comportamiento etico del modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- La licencia no esta declarada en el repositorio, lo que impide confirmar si se permite uso comercial. Antes de cualquier uso en produccion debe verificarse la licencia del modelo base Qwen3.8-27b en su repositorio original.
- La cuantizacion a 8 bits puede degradar tareas sensibles (matematicas, codigo, razonamiento de varios pasos) respecto al modelo en BF16; no se han publicado comparativas de calidad.
- El checkpoint esta ligado al ecosistema MLX y a Apple Silicon; no es portable directamente a CUDA, ROCm ni a motores como vLLM o TGI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un particular sin historial verificado; conviene auditar los pesos antes de confiar en ellos.
- No se especifican la longitud de contexto, los idiomas soportados ni el pipeline de la libreria, lo que limita la planificacion de despliegues.
- La fecha de creacion indicada (2026-12-04) es posterior a la fecha actual de muchas herramientas; verificar la integridad del repositorio y la coherencia de los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nstiurca/Swift-1.5-Qwen3.8-27b-oQ8e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen3.8-27b: no disponible (no se enlaza en la model card)
- Paper, blog o demo oficial: no disponible
