# patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-U312-GGUF es una cuantización GGUF del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`, publicada por el usuario patrickbdevaney. Se trata de una versión podada a nivel de expertos (expert pruning) que conserva 312 de los 384 expertos enrutados por capa de una arquitectura Mixture-of-Experts, cuantizados a aproximadamente 1,77 bits por peso mediante IQ1_M, junto con una ruta densa en NVFP4 (GPTQ) y soporte de visión mediante un proyector `mmproj`.

El paquete está diseñado específicamente para una única máquina NVIDIA Jetson AGX Thor con 128 GB de memoria unificada y almacenamiento NVMe local, donde las tablas Engram se leen directamente desde disco. El repositorio ocupa 113,8 GB y los pesos GGUF suman 104,8 GB repartidos en seis shards. El modelo base tiene 449.944.496.952 parámetros totales según los metadatos del Hub.

Su relevancia radica en que demuestra una ruta de despliegue de un MoE de gran escala en hardware de borde con memoria unificada, combinando poda de expertos, cuantización extrema, decodificación especulativa opcional (DSpark) y lectura de tablas Engram desde NVMe. No obstante, requiere un fork específico de llama.cpp y no es cargable en llama.cpp upstream, LM Studio ni Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con ruta densa NVFP4 y tablas Engram |
| Parámetros totales | 449.944.496.952 (metadatos del Hub); pesos GGUF de 104,8 GB tras poda y cuantización |
| Parámetros activos | no disponible |
| Longitud de contexto | 16K en la configuración medida (start.sh por defecto) |
| Tipos de cuantización | IQ1_M (~1,77 bits por peso) para expertos enrutados; NVFP4 con escala por tensor para la ruta densa; Q8_0 para el drafter DSpark; bf16 para el mmproj |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards de hasta 20 GB, 104.842.865.344 bytes en total) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de DeepSeek con 384 expertos enrutados por capa. Esta build aplica poda de expertos conservando 312 de los 384 (U312), lo que reduce el tamaño manteniendo la mayor fidelidad posible al modelo sin podar. Los expertos se cuantizan a IQ1_M (~1,77 bits por peso) y la ruta densa proviene de un overlay GPTQ NVFP4. Los tensores se escribieron directamente desde el layout `thor-v1`, sin recuantizar desde otro GGUF.

La inferencia utiliza tensores de expertos por pool, NVFP4 con escala por tensor y un almacén de filas Engram que se lee desde NVMe local (dos ficheros de ~101 GB cada uno, que el usuario debe construir a partir de los shards 47 y 48 del modelo base). El repositorio incluye un proyector de visión bf16 (`mmproj`) de 1,0 GB y un drafter opcional DSpark en Q8_0 de 8,0 GB para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento en el modelo base DeepSeek-V4.1-Flash.
- Entrada de imágenes mediante el proyector `mmproj-DeepSeek-V4.1-Flash-1017-bf16.gguf`; pasó una comprobación registrada de 12 de 12 preguntas de imagen respondidas exactamente.
- Decodificación especulativa opcional con el drafter DSpark (Q8_0), con una aceleración mediana de 1,32× sobre 12 prompts.
- Servidor compatible con OpenAI en el puerto 8080 mediante `thor/start.sh`, con texto e imágenes y contexto de 16K.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y agentes: no disponible explícitamente en la model card.

## Casos de uso

- Despliegue local en Jetson AGX Thor: el modelo está calibrado para una máquina de 128 GB de memoria unificada con NVMe, donde cabe con 9,05 GiB libres al servir a 16K con el mmproj. Es adecuado para entornos de borde sin GPU de datacenter.
- Asistente multimodal con entrada de imágenes: el mmproj permite responder preguntas sobre imágenes en local, con una tasa de acierto verificada de 12/12 en la comprobación registrada.
- Servidor compatible con OpenAI para integración en aplicaciones existentes: `thor/start.sh` expone un endpoint en :8080, lo que permite conectar clientes que hablen la API de OpenAI sin cambios de código.
- Investigación sobre poda de expertos y cuantización extrema: el repositorio documenta metodología, métricas de acuerdo con el modelo sin podar (top-1 0,7339; KL top-32 0,7648 sobre 86.547 tokens retenidos) y experimentos descartados, lo que lo hace útil como referencia reproducible.
- Evaluación de decodificación especulativa en hardware de borde: el drafter DSpark está incluido y activable con `DSPARK=1`, permitiendo medir el compromiso entre velocidad (1,32×) y margen de memoria (2,82 GiB libres frente al límite de 3 GiB).
- Prototipado de inferencia con tablas Engram desde NVMe: el diseño de almacén de filas Engram en disco permite estudiar el rendimiento de modelos con memoria externa en hosts con RAM limitada.
- Portabilidad a otras plataformas: el repositorio incluye recetas investigadas (no probadas) para DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD e Intel Arc, útiles como punto de partida para equipos de infraestructura.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Acuerdo con el modelo sin podar (86.547 tokens retenidos) | top-1 0,7339; KL top-32 0,7648 |
| Decode / prefill (`llama-bench`, Jetson AGX Thor) | 9,0 tok/s / 114 tok/s |
| Aceleración con drafter DSpark | 1,32× mediana sobre 12 prompts |
| Preguntas de imagen (comprobación registrada) | 12 de 12 exactas |
| Suites de tareas (build CUDA S10) | tasa de aprobado agrupada 0,460 frente a 0,407 de REAP192; truncamiento 0,163 frente a 0,116 |
| Decode en motor CUDA (Jetson AGX Thor, 8K) | 24,9 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 104,8 GB para los pesos GGUF; 128 GB de memoria unificada en Jetson AGX Thor con 9,05 GiB libres al servir a 16K con el mmproj. Con el drafter DSpark y el mmproj a 16K quedan 2,82 GiB libres, por debajo del límite de 3 GiB fijado por el autor.
- Almacenamiento: los pesos ocupan 104,8 GB; los ficheros de filas Engram (2 × ~101 GB) se leen desde NVMe local y no residen en RAM.
- GPU recomendadas: NVIDIA Jetson AGX Thor (única plataforma medida). El repositorio incluye recetas investigadas pero no probadas para DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct e Intel Arc.
- GPU de consumo: no hay datos medidos; las recetas para RTX 50/40/30 están investigadas pero no testadas.
- Opciones de despliegue: exclusivamente el fork `patrickbdevaney/llama.cpp`, rama `deepseek-v4.1-reap-thor`, commit `9d19db67f` o posterior. llama.cpp upstream, LM Studio y Ollama no pueden cargar el fichero.
- Latencia y throughput: 9,0 tok/s de decode y 114 tok/s de prefill en Jetson AGX Thor con `llama-bench`; 24,9 tok/s de decode en el motor CUDA a 8K de contexto.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-U312-GGUF (este) | 104,8 GB GGUF, 312/384 expertos | 16K medido | top-1 0,7339; 9,0 tok/s decode en Thor | MIT | requiere fork de llama.cpp |
| DeepSeek-V4.1-Flash-1017-REAP192-GGUF | 91,9 GB | no disponible | tasa agrupada 0,407; truncamiento 0,116; decodifica más rápido en llama.cpp | no disponible | GGUF, mismo autor |
| DeepSeek-V4.1-Flash-1017-U312-Thor | mismos pesos que este | no disponible | 24,9 tok/s decode a 8K en motor CUDA | no disponible | build para motor CUDA |
| DeepSeek-V4.1-Flash-1214 (128GB, 312E, IQ1M) | no disponible | no disponible | no disponible | no disponible | recomendado por el autor para nuevos despliegues |

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp (rama `deepseek-v4.1-reap-thor`, commit `9d19db67f` o posterior); commits anteriores tienen un bug en el MoE enrutado CUDA que produce salidas incorrectas.
- No es cargable en llama.cpp upstream, LM Studio ni Ollama.
- La poda a 312 de 384 expertos degrada la fidelidad: top-1 de acuerdo de 0,7339 frente al modelo sin podar.
- El truncamiento en suites de tareas es mayor que en REAP192 (0,163 frente a 0,116), con más bucles en código.
- El drafter DSpark reduce el margen de memoria por debajo del límite de 3 GiB fijado por el autor cuando se combina con el mmproj a 16K.
- Los ficheros de filas Engram no están en el repositorio y deben construirse manualmente a partir de los shards 47 y 48 del modelo base; ocupan 2 × ~101 GB en NVMe.
- El autor marca esta build como superada por DeepSeek-V4.1-Flash-1214 en 128 GB para nuevos despliegues.
- Idiomas soportados y sesgos conocidos: no disponible en la información proporcionada.
- Licencia MIT, sin restricciones conocidas para uso comercial, si bien el modelo base DeepSeek-V4.1-Flash-1017 podría tener condiciones propias no detalladas aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build Thor (mismos pesos): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Build REAP192: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF
- Release recomendada 1214: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Repositorio de metodología y portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Recetas de portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
- Metodología: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/docs/METHODOLOGY.md
