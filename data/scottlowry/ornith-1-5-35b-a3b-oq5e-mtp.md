# scottlowry/Ornith-1.5-35B-A3B-oQ5e-mtp

## Resumen

Ornith-1.5-35B-A3B-oQ5e-mtp es una cuantizacion mixta de precision del modelo Ornith-1.5-35B-A3B, desarrollado por ornith-ai y publicado en Hugging Face. El checkpoint que nos ocupa lo ha generado scottlowry mediante la herramienta oQ (oMLX v0.7.4.dev1), una tecnica de cuantizacion mixta que asigna distintos anchos de bit por tensor segun su sensibilidad. El resultado es un checkpoint de 35.951.822.704 parametros almacenado en 24,418 GiB (26,2 GB de repositorio), con un promedio efectivo de 5,834 bits por peso.

El modelo base es un transformer de tipo MoE (mezcla de expertos) con 35B parametros totales y 3B activos por token, segun indica el sufijo A3B. La arquitectura declarada en los tags es qwen3_5_moe, lo que sugiere una variante de la familia Qwen3.5 MoE adaptada por ornith-ai. El checkpoint incluye componentes de vision (0,447B parametros) y una cabeza MTP (multi-token prediction) de 0,845B, lo que apunta a un modelo multimodal con decodificacion especulativa integrada.

La relevancia de esta ficha radica en que es una de las pocas cuantizaciones publicas de este modelo pensadas para el stack MLX de Apple Silicon: usa la libreria mlx, formato safetensors, y esta optimizada para ejecutarse en equipos con memoria unificada de gama alta (Mac Studio, MacBook Pro con M-series Max/Ultra). Para desarrolladores que quieran probar un MoE de 35B en local sin GPU NVIDIA, es una opcion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag: qwen3_5_moe), con vision encoder y cabeza MTP |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B (por el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 5-bit group 64 (91,8%), affine 6-bit group 64 (0,47%), affine 8-bit group 128 (0,36%), affine 8-bit group 64 (6,0%), BF16 (1,33%); promedio 5,834 bits/peso |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

Desglose de almacenamiento por componente:

| Componente | Parametros logicos | Almacenamiento |
|---|---|---|
| Language model | 34,661B | 23,024 GiB |
| Vision | 0,447B | 0,832 GiB |
| MTP head | 0,845B | 0,562 GiB |
| Total | 35,952B | 24,418 GiB |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. El tag qwen3_5_moe indica que la arquitectura deriva de la familia Qwen3.5 MoE, aunque no se dispone de detalles sobre el numero de expertos, el ratio de activacion ni la configuracion exacta de las capas. El checkpoint incluye un encoder de vision de 0,447B parametros, lo que confirma capacidades multimodales (image-text-to-text), y una cabeza MTP (multi-token prediction) de 0,845B parametros, utilizada habitualmente para decodificacion especulativa y para acelerar la generacion en inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o similar. La model card del checkpoint cuantizado no incluye estos datos y la del modelo base no se ha proporcionado. La innovacion tecnica destacable de esta publicacion es la cuantizacion mixta de oQ: asigna 5 bits a la mayoria de pesos (91,8%), sube a 8 bits en un 6% de los tensores (probablemente capas sensibles como embeddings, lm_head o normas) y mantiene en BF16 un 1,3% (0,478B parametros). Esta estrategia busca preservar calidad en capas criticas sin disparar el tamano del checkpoint.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM de 35B parametros con 3B activos, orientado a tareas de razonamiento general.
- Procesamiento de vision: incluye un encoder visual de 0,447B parametros, por lo que puede manejar entradas de imagen junto con texto (image-text-to-text).
- Decodificacion especulativa: la cabeza MTP integrada permite generar varios tokens por paso, acelerando la inferencia en MLX.
- Tool calling y function calling: no confirmado en la informacion disponible, aunque es habitual en modelos de la familia Qwen3.5; no se puede afirmar sin datos.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado para MLX y ocupa 24,4 GiB, por lo que encaja en Mac Studio con 32 GB o 64 GB de memoria unificada y en MacBook Pro M-series Max con 36 GB o mas. Es adecuado para prototipado y desarrollo sin depender de GPUs NVIDIA.
- Procesamiento de documentos con imagen y texto: gracias al encoder de vision, se puede usar para extraer informacion de capturas, formularios escaneados o graficos combinados con instrucciones textuales, en un pipeline local.
- Generacion asistida con decodificacion especulativa: la cabeza MTP permite acelerar la generacion en tareas de autocompletado o redaccion iterativa, reduciendo el coste por token en comparacion con decodificacion autoregresiva estandar.
- Razonamiento sobre contextos largos: si el modelo base soporta ventanas amplias (no confirmado), podria usarse para analisis de documentos extensos, resumen de informes o QA sobre bases documentales.
- Experimentacion con cuantizacion mixta: el checkpoint sirve como referencia para estudiar el impacto de la asignacion de bits por capa en calidad y velocidad, comparando con cuantizaciones uniformes de 4 o 5 bits.
- Educacion e investigacion: al ser un MoE de 35B con solo 3B activos, es util para estudiar el comportamiento de modelos dispersos en hardware de consumo y para reproducir experimentos de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 24,418 GiB de pesos; para inferencia con KV cache y overhead de MLX se recomienda al menos 32 GB de memoria unificada, y 48-64 GB para contextos largos.
- GPU recomendadas: Apple Silicon con memoria unificada (M1/M2/M3/M4 Max y Ultra). No es compatible de forma nativa con CUDA; requeriria conversion a otro formato.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas de memoria unificada. En GPUs NVIDIA consumer (RTX 4090 con 24 GB) no cabe directamente sin cuantizacion adicional o conversion, dado que el checkpoint ya ocupa 24,4 GiB y necesita margen para KV cache.
- Opciones de despliegue: MLX (libreria nativa del checkpoint), mlx-lm para generacion, y potencialmente conversion a GGUF para llama.cpp u Ollama si se desea portar a otros backends (no se proporciona script de conversion en la informacion).
- Latencia y throughput: no disponibles. La presencia de MTP sugiere mejoras en throughput frente a decodificacion estandar, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-oQ5e-mtp | 35,95B | 3B | no disponible | 5,834 bits/peso (mixta) | no disponible | Hugging Face (MLX) |
| Ornith-1.5-35B-A3B (base) | 35,95B | 3B | no disponible | BF16 original | no disponible | Hugging Face |
| Qwen3.5 MoE (familia de referencia) | no disponible | no disponible | no disponible | varias | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la informacion proporcionada. La comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- La cuantizacion a 5,834 bits/peso promedio introduce perdida de calidad respecto al modelo base en BF16; el impacto exacto no se ha medido en la informacion disponible.
- El checkpoint esta empaquetado exclusivamente para MLX; no es directamente usable en vLLM, TGI o llama.cpp sin conversion.
- La licencia no esta declarada en la model card, lo que impide confirmar si se permite uso comercial. Es imprescindible verificar la licencia del modelo base ornith-ai/Ornith-1.5-35B-A3B antes de cualquier despliegue en produccion.
- No se han publicado idiomas soportados ni evaluaciones multilingues.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base ni del checkpoint cuantizado.
- El checkpoint se re-cuantizo el 2026-11-11 con oMLX v0.7.4.dev1; versiones anteriores pueden tener diferencias. Se recomienda descargar la version actual.
- La cabeza MTP y el encoder de vision anaden complejidad al despliegue; no todos los runtimes MLX soportan estos componentes de forma nativa.
- El numero de descargas (134) y likes (0) es bajo, lo que sugiere poca validacion comunitaria del checkpoint.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/scottlowry/Ornith-1.5-35B-A3B-oQ5e-mtp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
