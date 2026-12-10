# primitive-ai/Qwen4-35B-A3B-NVFP4A16

## Resumen

Qwen4-35B-A3B-NVFP4A16 es una cuantizacion de Qwen4-35B-A3B, el modelo de mezcla de expertos (MoE) multimodal de Qwen, publicada por primitive-ai. El modelo base combina una arquitectura MoE con 56.800 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B), e incluye un codificador de vision que le permite procesar imagenes ademas de texto. Esta version reduce el peso en disco de 113,65 GB (BF16) a 46,87 GB manteniendo las activaciones en BF16 y cuantizando unicamente los pesos de los expertos enrutados a NVFP4.

La relevancia de esta ficha es practica: permite servir un modelo MoE multimodal de gran tamano en una sola GPU de 96 GB, como la RTX PRO 6000 Blackwell, con un rendimiento medido de 157,7 tok/s en un solo flujo y 1.004 tok/s a concurrencia 32. Frente a la release BF16, la deriva medida es de +20,49e-3 nats por token y la concordancia top-1 es del 94,5%, con puntuaciones de conocimiento y tool calling practicamente identicas.

La build esta pensada para vLLM mediante la imagen dedicada `vllm/vllm-openai:qwen4`, soporta decodificacion especulativa MTP, parser de razonamiento y parser de tool calls, y se distribuye bajo licencia Apache 2.0. Es una opcion adecuada para despliegues de produccion que necesiten contexto largo, vision y capacidades de agente en hardware de una sola tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con codificador de vision (qwen4_moe), capas de hyper-connections y capa MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | aproximadamente 3.000 millones por token (sufijo A3B del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio recomendada; el modelo base soporta ventanas mayores segun Qwen |
| Tipos de cuantizacion | NVFP4 W4A16 en los 256 expertos enrutados de cada una de las 40 capas; tabla n-gram en FP8; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (nvfp4), libreria vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas, cada una con 256 expertos enrutados mas expertos compartidos, routers, hyper-connections y una capa MTP (multi-token prediction) usada para decodificacion especulativa. Incluye ademas un codificador de vision que habilita la modalidad image-text-to-text. La tabla de embeddings n-gram de 20.000 millones de parametros se copia byte a byte desde la release FP8 de Qwen y se almacena en FP8.

Esta build concreta no reentrena el modelo: solo cuantiza los pesos de los expertos enrutados a NVFP4 (E2M1 con una escala E4M3 por cada 16 valores y una escala global FP32), mientras que atencion, expertos compartidos, routers, hyper-connections, capa MTP, embeddings, LM head y codificador de vision permanecen en BF16 e identicos a la release original. La actualizacion del 8 de diciembre de 2026 incorpora los pesos MTP revisados por Qwen el 7 de diciembre, que mejoran la velocidad de generacion sin alterar los pesos principales. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las fases de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking activable y separacion del razonamiento respecto a la respuesta final mediante parser dedicado.
- Procesamiento de imagenes junto a texto (pipeline image-text-to-text) gracias al codificador de vision.
- Tool calling y function calling nativos, con parser `qwen4` y soporte de auto tool choice en vLLM.
- Capacidades de agente: el modelo puede encadenar llamadas a herramientas y razonamiento multi-paso dentro de la misma conversacion.
- Decodificacion especulativa MTP con 3 tokens draft, que eleva la tasa de aceptacion media a 2,8-2,9 tokens por paso.
- Ventana de contexto larga de 32.768 tokens en la configuracion recomendada, con una pool KV que en una tarjeta de 96 GB admite 4.410.745 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 32.768 tokens y a su capacidad de razonamiento con thinking, manteniendo el hilo de la conversacion y abstiniendose cuando no dispone de informacion (puntuacion de abstain de 64,2 en la suite del autor).
- Agentes con herramientas en produccion: con tool calling nativo y parser dedicado en vLLM, puede integrarse en flujos donde el modelo decide que funcion invocar, interpreta el resultado y continua el razonamiento; la suite de tool calling medida por el autor da 84,0 puntos.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, formularios o diagramas y combinarla con texto en la misma peticion, util para digitalizacion de documentos y soporte interno.
- Generacion de codigo asistida: el modelo puede integrarse en pipelines de CI/CD o en asistentes de IDE mediante la API OpenAI-compatible de vLLM, con contexto suficiente para incluir varios ficheros y el historial de la tarea.
- Despliegue en una sola GPU para equipos pequenos: al ocupar 46,87 GB, cabe en una RTX PRO 6000 Blackwell de 96 GB y deja espacio para una pool KV amplia, lo que permite servir a concurrencia 32 con 1.004 tok/s sin infraestructura multi-GPU.
- Razonamiento con trazas auditables: el parser de razonamiento separa el bloque de pensamiento de la respuesta, lo que facilita registrar y auditar el proceso de decision en entornos regulados.
- Procesamiento por lotes de alto rendimiento: con 1.004 tok/s a concurrencia 32 y decodificacion especulativa MTP, es adecuado para tareas de generacion masiva como resumenes, clasificacion o extraccion estructurada.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX PRO 6000 Blackwell de 96 GB, con thinking activado, temperatura 0,6, top_p 0,95, top_k 20, presupuesto de 16.384 tokens y concurrencia 32. La suite de conocimiento tiene 1.170 items y la de tool calling 200 items; el throughput es 8K de entrada y 512 de salida, sin prefix cache.

| Build | Formato | Tamano | Deriva (e-3 nats/token) | Concordancia top-1 | Conocimiento | Tool calling | Abstain | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (release de Qwen) | BF16 | 113,65 GB | 0 (referencia) | 100% | 92,1 | 83,1 | 66,7 | 139,0 | 700 |
| NVFP4 (primitive-ai) | NVFP4 W4A4 expertos enrutados | 46,88 GB | +35,61 | 93,5% | 92,7 | 81,9 | 65,0 | 148,1 | 1.077 |
| Este repo | NVFP4 W4A16 expertos enrutados | 46,87 GB | +20,49 | 94,5% | 92,3 | 84,0 | 64,2 | 157,7 | 1.004 |
| Mixed NVFP4/FP8 (primitive-ai) | FP8 W8A8 en capas 10-29, NVFP4 W4A16 en el resto | 53,98 GB | +11,37 | 95,1% | 92,4 | 82,7 | 63,3 | 157,6 | 961 |

Con los pesos MTP actualizados del 7 de diciembre de 2026 y especulacion de 3 tokens draft, el autor reporta 295 tok/s en un solo flujo y 2.871 tok/s a concurrencia 32 para esta build, frente a 249 y 2.509 tok/s respectivamente antes de la actualizacion. La deriva y la concordancia se calculan sobre 400 trazas (142.894 tokens de completado) con un error estandar de 1,49 sobre las trazas.

## Requisitos de hardware

- VRAM estimada: 46,87 GB de pesos en disco; en servicio con vLLM se recomienda `--gpu-memory-utilization 0.92` sobre una GPU de 96 GB, lo que deja aproximadamente 42 GB para la pool KV en formato NVFP4.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB (configuracion medida por el autor). No se dispone de datos medidos para A100, H100 u otras tarjetas en la informacion proporcionada.
- GPU de consumo: no cabe en tarjetas de 24 GB ni de 48 GB con esta cuantizacion; requiere al menos 48 GB de VRAM libre solo para pesos, por lo que no es apta para RTX 4090 ni similares.
- Opciones de despliegue: imagen `vllm/vllm-openai:qwen4` con `--trust-remote-code`, `--max-model-len 32768`, `--max-num-seqs 64`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, parser `qwen4` de razonamiento y tool calls, y `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`.
- Nota de memoria: la imagen mantiene la tabla n-gram en memoria de host por defecto (unos 20,5 GB), lo que hay que tener en cuenta al dimensionar el servidor.
- Latencia y throughput: 157,7 tok/s en un solo flujo y 1.004 tok/s a concurrencia 32 sin MTP; con MTP y los pesos actualizados, 295 tok/s y 2.871 tok/s respectivamente, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (Qwen) | 56,8B totales, aprox. 3B activos | no disponible | BF16, 113,65 GB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 (primitive-ai) | 56,8B totales, aprox. 3B activos | 32.768 tokens en servicio | NVFP4 W4A4, 46,88 GB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-mixed-NVFP4-FP8 (primitive-ai) | 56,8B totales, aprox. 3B activos | 32.768 tokens en servicio | Mixto NVFP4/FP8, 53,98 GB | Apache 2.0 | Hugging Face |
| Este repo | 56,8B totales, aprox. 3B activos | 32.768 tokens en servicio | NVFP4 W4A16, 46,87 GB | Apache 2.0 | Hugging Face |

Frente a la build NVFP4 W4A4, esta version mejora la deriva (+20,49 frente a +35,61 e-3 nats por token), la concordancia top-1 (94,5% frente a 93,5%) y el tool calling (84,0 frente a 81,9), con un throughput ligeramente menor a concurrencia 32 (1.004 frente a 1.077 tok/s). Frente a la build mixta NVFP4/FP8, la deriva es peor (+20,49 frente a +11,37) pero el tamano es menor (46,87 frente a 53,98 GB) y el throughput a concurrencia 32 es mayor (1.004 frente a 961 tok/s). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Deriva respecto a BF16: +20,49e-3 nats por token con una concordancia top-1 del 94,5%, lo que implica que aproximadamente 1 de cada 20 tokens mas probables difiere de la release de referencia.
- Abstain inferior a la referencia: 64,2 frente a 66,7 en la suite del autor, lo que sugiere una ligera mayor tendencia a responder cuando el modelo deberia abstenerse.
- El tool calling medido por el autor tiene una variabilidad de hasta tres ejecuciones por build; las cifras de una sola ejecucion pueden diferir.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue sin evaluacion propia.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben evaluarse antes de uso en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; la puntuacion de abstain de 64,2 indica que el modelo no siempre reconoce sus limites.
- Requiere `--trust-remote-code` y la imagen de vLLM especifica `qwen4`; no es desplegable con llama.cpp ni Ollama en este formato.
- La tabla n-gram ocupa unos 20,5 GB de memoria de host por defecto en la imagen de vLLM, lo que hay que prever en el servidor.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y de los pesos derivados deben verificarse con Qwen antes de redistribuir.
- Si se descargo el repositorio antes del 8 de diciembre de 2026, es necesario volver a descargar `rest-001.safetensors` para obtener los pesos MTP actualizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Commit de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Build NVFP4 W4A4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- Build mixta NVFP4/FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Sitio del autor: https://primitive.com
