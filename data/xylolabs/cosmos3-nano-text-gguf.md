# Xylolabs/Cosmos3-Nano-Text-GGUF

## Resumen
Cosmos3-Nano-Text-GGUF es una cuantizacion en formato GGUF del modelo de lenguaje extraido de nvidia/Cosmos3-Nano, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un modelo multimodal de NVIDIA construido a partir de Qwen3-VL-8B, y esta version concreta aisla la torre de texto, la convierte a GGUF y la cuantiza en cinco variantes con y sin matriz de importancia. Con 8.190.735.360 parametros, el modelo encaja en GPUs de consumo y estaciones de trabajo, manteniendo el tokenizador y la plantilla de chat originales.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Cosmos 3 en hardware modesto, con contextos declarados de hasta 256K tokens en GPUs de gama alta y 64K en una RTX 4090 o 3090. La model card incluye datos medidos de divergencia KL y coincidencia top-1 frente a BF16, asi como velocidades reales en Apple Silicon, lo que facilita evaluar el coste de la cuantizacion antes de desplegar.

El modelo esta pensado para generacion de texto conversacional en ingles y coreano, con soporte de llama.cpp y compatibilidad con endpoints. Su licencia OpenMDW-1.1 y la presencia de la licencia Apache 2.0 de Qwen en el repositorio son relevantes para equipos que necesiten evaluar restricciones de uso comercial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto extraida de un modelo multimodal basado en Qwen3-VL-8B); detalles completos no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens segun hardware; 64K en RTX 4090/3090; 128K en 48 GB; 256K en H100, H200, B200, B300, DGX Spark y Mac Studio con 128 GB o mas |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, IQ4_XS, IQ4_XS-imat |
| Idiomas soportados | en, ko |
| Licencia | openmdw-1.1 (incluye Apache License 2.0 de Qwen en APACHE_LICENSE) |
| Formato de pesos | GGUF (un archivo por cuantizacion) |

## Arquitectura y entrenamiento
La model card indica que el modelo base es nvidia/Cosmos3-Nano y que este repositorio contiene la torre de texto extraida, convertida a GGUF y cuantizada. El modelo original parte de Qwen3-VL-8B, por lo que la arquitectura subyacente es un transformer de la familia Qwen3-VL en su componente de lenguaje. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: se ofrecen cinco variantes, una de ellas generada con matriz de importancia (IQ4_XS-imat), y se publican metricas de fidelidad frente a BF16 en ingles y coreano. La model card tambien incluye una tabla de asignacion de contexto por hardware y mediciones de velocidad con llama-bench, lo que aporta trazabilidad sobre el rendimiento real de cada cuantizacion.

## Capacidades
- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y respuesta multi-turno gracias a la plantilla de chat original incluida en cada archivo GGUF.
- Contexto largo de hasta 256K tokens en hardware de gama alta, segun la tabla de la model card.
- Ejecucion en llama.cpp con soporte CUDA, Metal y CPU.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de plantilla Jinja mediante el flag --jinja en llama-cli y llama-server.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling o agentes para esta version de texto; la torre extraida es solo de lenguaje.

## Casos de uso
- Asistente conversacional en coreano e ingles: el modelo puede mantener dialogos multi-turno con contexto largo, adecuado para soporte en ambos idiomas gracias a su ventana de hasta 256K tokens en hardware de gama alta.
- Procesamiento de documentos largos: con 128K o 256K tokens de contexto en GPUs de 48 GB o mas, permite resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Despliegue en estaciones de trabajo con una sola GPU: la cuantizacion Q8_0 de 8,71 GB cabe en una RTX 4090 o 3090 de 24 GB con contexto de 64K, lo que facilita prototipos locales sin infraestructura en la nube.
- Inferencia en Apple Silicon: las mediciones de la model card muestran 89,96 tok/s de generacion en un MacBook Pro M5 Max con IQ4_XS, lo que permite usar el modelo en portatiles para tareas interactivas.
- Servicio de generacion de texto en produccion con llama-server: al ser compatible con endpoints y con llama.cpp, se puede exponer como API interna para aplicaciones de chat o generacion por lotes.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 permiten a un equipo decidir entre IQ4_XS-imat (4,56 GB, 92,26% top-1) y Q8_0 (8,71 GB, 97,84% top-1) segun su presupuesto de memoria y tolerancia a la perdida de fidelidad.
- Investigacion en entornos con recursos limitados: un Mac mini M4 de 32 GB alcanza 21,79 tok/s con IQ4_XS, suficiente para experimentos de generacion y evaluacion sin GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo incluye metricas de fidelidad de cuantizacion y velocidad de inferencia.

| Cuantizacion | Tamano | KL media vs BF16 | Coincidencia top-1 vs BF16 |
|---|---|---|---|
| Q8_0 | 8,71 GB | 0,0013 | 97,84% |
| Q6_K | 6,73 GB | 0,0044 | 96,10% |
| Q5_K_M | 5,85 GB | 0,0090 | 94,79% |
| IQ4_XS | 4,59 GB | 0,0386 | 90,27% |
| IQ4_XS-imat | 4,56 GB | 0,0222 | 92,26% |

Velocidades medidas con llama-bench (IQ4_XS):

| Hardware | Procesamiento de prompt (pp512) | Generacion (tg128) | Contexto |
|---|---|---|---|
| Mac mini M4, 32 GB | 230,23 tok/s | 21,79 tok/s | depth 0 |
| Mac mini M4, 32 GB | 188,17 tok/s | 19,00 tok/s | depth 4096 |
| MacBook Pro M5 Max, 128 GB | 2906,01 tok/s | 89,96 tok/s | depth 0 |
| MacBook Pro M5 Max, 128 GB | 1762,28 tok/s | 79,58 tok/s | depth 4096 |

## Requisitos de hardware
- VRAM estimada: entre 4,56 GB (IQ4_XS-imat) y 8,71 GB (Q8_0) para los pesos; el contexto adicional consume memoria segun la longitud configurada.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) con Q8_0 y 64K de contexto; RTX 5090 (32 GB) con Q8_0 y 64K; RTX 6000 Ada o 2 x 24 GB (48 GB) con Q8_0 y 128K; H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con Q8_0 y 256K.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090 con la cuantizacion Q8_0 y contexto de 64K.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) en CUDA, Metal o CPU; se requiere el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: medidos en Apple Silicon con IQ4_XS; 21,79 tok/s de generacion en Mac mini M4 y 89,96 tok/s en MacBook Pro M5 Max a depth 0. No hay mediciones publicadas para GPUs NVIDIA en la informacion disponible.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB) soportan Q8_0 con 256K de contexto.

## Comparativa con modelos similares
No se dispone de datos de benchmarks del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-GGUF | 8,19B | hasta 256K segun hardware | openmdw-1.1 | GGUF |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | no disponible en la informacion | safetensors (original) |
| Qwen3-VL-8B (origen de la torre de texto) | ~8B | no disponible | Apache 2.0 | safetensors |

No se han identificado en la informacion disponible otras cuantizaciones GGUF comparables del mismo modelo base ni modelos de la misma categoria con datos de rendimiento publicados.

## Limitaciones y advertencias
- Solo soporta ingles y coreano de forma declarada; el rendimiento en castellano no esta documentado.
- La cuantizacion IQ4_XS pierde aproximadamente un 9,7% de coincidencia top-1 frente a BF16, y Q5_K_M un 5,2%; para tareas sensibles a la fidelidad conviene usar Q8_0 o Q6_K.
- No se documentan capacidades de vision, tool calling ni agentes en esta version de texto; el modelo base es multimodal, pero aqui solo se distribuye la torre de lenguaje.
- El contexto maximo depende del hardware y de la memoria disponible; configurar 256K en una GPU de 24 GB no es viable segun la tabla del autor.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; el repositorio incluye ademas la Apache License 2.0 de Qwen, lo que puede implicar obligaciones combinadas.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Requiere una version concreta de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior); versiones anteriores pueden no cargar correctamente el modelo.
- El modelo tiene solo 1 like y 9570 descargas en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Licencia en el repositorio: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF/blob/main/LICENSE
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico de Cosmos 3: enlazado desde la model card original de nvidia/Cosmos3-Nano (no se proporciona URL directa en la informacion disponible)
