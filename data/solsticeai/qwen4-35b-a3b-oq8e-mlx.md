# SolsticeAI/Qwen4-35B-A3B-oQ8e-MLX

## Resumen

Qwen4-35B-A3B-oQ8e-MLX es una cuantizacion mixta de 8 bits del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo de Qwen (Alibaba) y cuantizado por SolsticeAI. Se distribuye en formato MLX, pensado para ejecucion eficiente en hardware Apple Silicon, aunque el proceso de cuantizacion se realizo en Linux sobre GPU NVIDIA mediante el backend CUDA de MLX. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidades de vision y texto (pipeline image-text-to-text).

La relevancia de esta ficha radica en que ofrece una version cuantizada de un modelo MoE multimodal de gran tamano (56.823.261.843 parametros totales segun los safetensors) manteniendo la cabeza MTP (multi-token prediction), lo que permite decodificacion especulativa y reduce la latencia en inferencia. El repo ocupa 62,1 GB distribuidos en 13 shards y 3.260 tensores.

La cuantizacion oQ8e emplea una politica de precision mixta basada en la sensibilidad medida por capa, con refit de escalas por minimos cuadrados ponderados y refinamiento de codigo tipo Hessiano. El resultado es un artefacto de 8 bits orientado a entornos MLX con soporte de Qwen4 en el runtime (por ejemplo, oMLX). La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica A3B, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits, precision mixta oQ con imatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, 62,05 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con capacidad multimodal (texto e imagen), etiquetado como qwen4_moe en el repo. La cuantizacion conserva la cabeza MTP (multi-token prediction), lo que habilita decodificacion especulativa en el runtime. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

El proceso de cuantizacion oQ8e asigna bits por capa segun la sensibilidad medida, aplica redondeo ponderado por imatrix, refit de escalas por minimos cuadrados ponderados y refinamiento de codigo tipo Hessiano. La tabla n-gram se cuantiza con su propia politica (minimo 4 bits). La calibracion uso 128 muestras de 512 tokens (adaptativo hasta 1024) sobre los pesos BF16 reales, con imatrix en streaming. El paso de refine, que en oMLX solo existe como kernel Metal, se porto a `mx.fast.cuda_kernel` y se verifico byte a byte contra una implementacion de referencia. El informe de imatrix esta en `oq_imatrix_report.json`.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Comprension de imagenes (pipeline image-text-to-text) mediante el stack mlx-vlm.
- Decodificacion especulativa gracias a la cabeza MTP conservada.
- Capacidades de codigo y matematicas propias del modelo base (no verificadas en esta cuantizacion).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a en y zh segun los metadatos.

## Casos de uso

- Inferencia local en Apple Silicon: cargar el repo con `mlx_vlm.load` u oMLX para ejecutar un MoE multimodal de gran tamano en un Mac con memoria unificada suficiente, aprovechando el formato MLX nativo.
- Analisis de imagenes con descripcion textual: usar el pipeline image-text-to-text para generar descripciones, responder preguntas sobre imagenes o extraer informacion de capturas y documentos escaneados.
- Prototipado de asistentes bilingues en y zh: el modelo cubre ambos idiomas, adecuado para demos de atencion al cliente o interfaces conversacionales en esos mercados.
- Evaluacion de cuantizaciones: sirve como referencia para comparar calidad y velocidad frente a otros niveles oQ del mismo repo multi-quant (SolsticeAI/Qwen4-35B-A3B-MLX).
- Despliegue en entornos con runtime oMLX: util para pipelines que ya usan oMLX y necesitan un checkpoint de 8 bits con la cabeza MTP intacta para decodificacion especulativa.
- Investigacion sobre precision mixta: el repo incluye scripts, logs y el informe imatrix en `reproduce/`, lo que permite reproducir el build y estudiar la asignacion de bits por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de calidad de generacion para esta cuantizacion; solo se realizo una comprobacion de completitud (CHECK_OK) y un smoke test (France → Paris; snippet de Fibonacci correcto).

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 62,05 GB; se necesita memoria unificada o VRAM superior a esa cifra para cargar el modelo completo en 8 bits.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente para MLX; el build se realizo en GPU NVIDIA con backend CUDA de MLX, pero el destino principal es Apple.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni en configuraciones de 48 GB; requiere equipos de gama alta o Mac con memoria unificada amplia.
- Opciones de despliegue: oMLX y mlx-vlm (carga directa desde el repo raiz); tambien hay variantes GGUF para llama.cpp en SolsticeAI/Qwen4-35B-A3B-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-MLX (este) | 56.823.261.843 | no disponible | apache-2.0 | safetensors MLX 8 bits | Cuantizacion oQ8e con MTP conservado |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | apache-2.0 | safetensors BF16 | Modelo original sin cuantizar |
| SolsticeAI/Qwen4-35B-A3B-GGUF | no disponible | no disponible | apache-2.0 | GGUF | Variante para llama.cpp |
| SolsticeAI/Qwen4-35B-A3B-MLX (multi-quant) | no disponible | no disponible | apache-2.0 | safetensors MLX | Repo con todos los niveles oQ |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se han verificado completitud y un smoke test; no hay evaluacion de calidad de generacion para esta cuantizacion, por lo que la degradacion frente al BF16 es desconocida.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion de 8 bits puede introducir perdida de precision en tareas sensibles (matematicas, codigo, vision detallada) no medida en este repo.
- Requiere `trust remote code` porque el codigo del tokenizer de Qwen4 se incluye en el repo; auditar antes de usar en produccion.
- Necesita un runtime con soporte de Qwen4 (oMLX); otros cargadores MLX pueden no interpretar correctamente la cabeza MTP o el tokenizer.
- Riesgo de alucinacion inherente al modelo base, no caracterizado en esta variante.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias (oMLX, MLX).
- El proceso de build se realizo con una version concreta de oMLX (commit 4fb81c92) y un port a CUDA no oficial; la reproducibilidad depende de esas versiones.

## Enlaces

- Repo Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-oQ8e-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Variante GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- oMLX (GitHub): https://github.com/jundot/omlx
- GitHub Solstice-Labs: https://github.com/Solstice-Labs
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- Sitio web: https://solsticeai.ml
