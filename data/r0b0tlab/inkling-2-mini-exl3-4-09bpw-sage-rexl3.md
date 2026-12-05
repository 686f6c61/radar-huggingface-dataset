# r0b0tlab/Inkling-2-Mini-EXL3-4.09bpw-SAGE-REXL3

## Resumen

Inkling-2-Mini-EXL3-4.09bpw-SAGE-REXL3 es una cuantizacion EXL3 del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario r0b0tlab. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) y mecanismo de loop, disenado para tareas de imagen-a-texto y conversacion. Esta version comprime el checkpoint original hasta 4,09 bits por peso de media, reduciendo el espacio en disco de 20,16 GB (formato original NVFP4/FP8) a 15,41 GB, y de 53,92 GB si se compara con una representacion completa en BF16.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion reproducible sobre hardware consumer de gama alta (una unica NVIDIA DGX Spark con GB10), con una perdida de calidad medida y acotada: un incremento de perplejidad de solo +0,49 % en el conjunto de evaluacion completo y de +0,39 % en texto plano. Ademas, incluye un sidecar de decodificacion especulativa (draft) que acelera la generacion entre un 30 % y un 110 % segun la categoria de prompt.

El modelo cuenta con 7.383.446.656 parametros totales segun los safetensors, aunque la model card menciona 26,15 B de pesos cuantizados (la discrepancia se explica porque los pesos empaquetados en FP4 se cuentan como dos pesos cada byte empaquetado). El contexto soportado alcanza los 262.144 tokens en el servidor REXL3 de referencia. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con loop-transformer (mezcla de expertos y controladores de bucle) |
| Parametros totales | 7.383.446.656 (segun safetensors); 26,15 B de pesos cuantizados segun model card |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (ventana configurada en REXL3) |
| Tipos de cuantizacion | EXL3 a 4,09 bpw (expertos enrutados a 4 bits, atencion a 6 bits, cabeza de salida a 6 bits) |
| Idiomas soportados | no disponible (la evaluacion incluye wiki en ingles, chino y multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (15 shards, 38.367 tensores, 14,77 GB de bytes de tensor) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos (MoE) combinada con un mecanismo de loop-transformer, en el que controladores de bucle gestionan la reutilizacion de bloques. La cuantizacion EXL3 preserva intactos los embeddings, la torre de vision, el router, las normas, los controladores de bucle y el sidecar del drafter (mtp.safetensors). Solo se cuantizan los expertos enrutados (4 bits), la atencion (6 bits) y la cabeza de salida (6 bits), con una media global de 4,09 bits por peso sobre 9.361 grupos cuantizados.

El proceso de calibracion consistio en una unica pasada sobre 128 filas (129.575 tokens de 8 tipos de texto), con una codificacion a anchos fijos, y se completo en aproximadamente 2,5 horas en una DGX Spark. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de este paquete es la inclusion del sidecar de decodificacion especulativa DFlash2, que produce salidas identicas byte a byte a las de la generacion sin draft.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imagen-a-texto (pipeline image-text-to-text) mediante torre de vision preservada en el checkpoint.
- Razonamiento matematico y logico, con modo de razonamiento configurable (reasoning effort low en las pruebas).
- Generacion de codigo y salida estructurada.
- Soporte de herramientas (tools) y function calling, segun la evaluacion por tipos de texto.
- Capacidades multilingues parciales: la evaluacion incluye wiki en ingles, chino y multilingue.
- Decodificacion especulativa mediante drafter sidecar, con aceleracion de generacion.
- Modo de razonamiento con tokens de pensamiento (etiquetas think) integrados en la salida.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo gracias a su ventana de 262.144 tokens, y la cuantizacion a 4,09 bpw permite desplegarlo en una unica GPU de gama alta con latencia de 13-20 ms por token.
- Generacion de codigo en produccion: soporta salida estructurada y tool calling, por lo que puede integrarse en pipelines de CI/CD para autocompletar, revisar o transformar codigo, con una velocidad de 70 tok/s con decodificacion especulativa activada.
- Procesamiento de documentos largos: con 64K tokens de entrada procesados a 2.200-2.300 tok/s de prompt processing y TTFT de 29,7 s, es adecuado para resumir o extraer informacion de informes extensos.
- Razonamiento matematico y logico: el modo de razonamiento alcanza 107,7 tok/s con spec on, lo que lo hace viable para tutoria automatica o resolucion de problemas paso a paso.
- Asistente multimodal: al conservar la torre de vision, puede describir imagenes, responder preguntas sobre capturas o extraer texto de documentos escaneados.
- Despliegue en hardware unico: al ocupar 15,41 GB en disco y ejecutarse en una DGX Spark, es apto para entornos de borde o laboratorios con una sola GPU, sin necesidad de cluster.
- Generacion de contenido estructurado: la evaluacion muestra un cambio de perplejidad de solo +0,43 % en texto estructurado, por lo que es fiable para generar JSON, YAML o formularios.

## Benchmarks y rendimiento

Evaluacion de perdida (NLL, nats por token; menor es mejor) frente al modelo fuente en BF16:

| Filas | Tokens | NLL fuente | NLL pack | Cambio (IC 95 %) | Perplejidad fuente | Perplejidad pack | Cambio perplejidad |
|---|---:|---:|---:|---|---:|---:|---|
| 16 filas totales | 16.457 | 1,5811 | 1,5860 | +0,0049 (+0,0022 a +0,0078) | 4,860 | 4,884 | +0,49 % (+0,22 a +0,78) |
| 12 filas texto plano | 13.913 | 1,4729 | 1,4768 | +0,0039 (+0,0016 a +0,0062) | 4,362 | 4,379 | +0,39 % (+0,16 a +0,62) |

Desglose por tipo de texto:

| Tipo | Tokens | NLL fuente | NLL pack | Cambio | Cambio perplejidad | Top-1 fuente → pack |
|---|---:|---:|---:|---:|---:|---|
| Wiki ingles | 2.210 | 1,1864 | 1,1858 | −0,0006 | −0,06 % | 0,6910 → 0,6914 |
| Codigo | 2.654 | 0,7100 | 0,7108 | +0,0007 | +0,07 % | 0,8297 → 0,8286 |
| Herramientas | 1.778 | 1,8736 | 1,8766 | +0,0030 | +0,30 % | 0,7345 → 0,7362 |
| Estructurado | 1.994 | 1,8596 | 1,8639 | +0,0043 | +0,43 % | 0,5943 → 0,5943 |
| Libros | 2.142 | 1,9096 | 1,9142 | +0,0047 | +0,47 % | 0,5924 → 0,5934 |
| Wiki multilingue | 2.001 | 1,5371 | 1,5433 | +0,0062 | +0,62 % | 0,6447 → 0,6392 |
| Wiki chino | 2.912 | 1,7556 | 1,7632 | +0,0076 | +0,77 % | 0,5807 → 0,5814 |
| Chat | 766 | 2,8679 | 2,8948 | +0,0269 | +2,73 % | 0,6397 → 0,6371 |

Precision top-1 global: 0,6655 para el pack frente a 0,6660 del fuente. El pack tiene menor NLL en 4 de 16 filas; el mayor incremento por fila es +0,0325 (una fila de chat) y la mayor disminucion es −0,0030. Cambio absoluto medio por fila: 0,0071 nats (0,0040 a 0,0110).

Rendimiento de servicio (una peticion a la vez, DGX Spark, REXL3, 1 slot, ventana 262.144, sin cache de prefijo):

| Categoria de prompt | Tokens prompt | TTFT | TPOT spec off → on | Velocidad spec off → on | Tiempo total spec off → on |
|---|---:|---:|---|---|---|
| Prosa | 532-538 | 0,39 s | 20,5 → 14,7 ms | 48,7 → 68,0 tok/s | 5,62 → 4,13 s |
| Chat | 47-534 | 0,31 s | 19,8 → 13,4 ms | 50,6 → 74,4 tok/s | 4,77 → 3,33 s |
| Codigo | 46-532 | 0,33 s | 20,0 → 14,3 ms | 50,1 → 70,1 tok/s | 5,42 → 3,97 s |
| Salida estructurada | 51-536 | 0,33 s | 20,1 → 13,4 ms | 49,9 → 74,7 tok/s | 5,44 → 3,75 s |
| Razonamiento (matematicas, logica) | 51-78 | 0,20 s | 19,8 → 9,3 ms | 50,5 → 107,7 tok/s | 5,25 → 2,57 s |
| Documento largo 32K | 33.594 | 14,6 s | 25,5 → 16,9 ms | 39,2 → 59,2 tok/s | 21,01 → 19,02 s |
| Documento largo 64K | 65.054 | 29,7 s | 30,6 → 19,5 ms | 32,6 → 51,2 tok/s | 37,69 → 34,54 s |

Prompt processing: 2.200-2.300 tok/s en documentos largos. Peticiones greedy, reasoning effort low, hasta 256 tokens de salida, media sobre 4 prompts (3 en 64K).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,41 GB de pesos en disco; en ejecucion se necesita margen adicional para cache KV y activaciones, aunque la model card no especifica el pico exacto de VRAM.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el hardware de referencia validado; por tamano, cualquier GPU con 24 GB o mas de VRAM deberia poder alojar los pesos.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas (por ejemplo RTX 4090 o RTX 3090), aunque no se han publicado pruebas en estas.
- Opciones de despliegue: REXL3 (servidor de referencia con soporte de decodificacion especulativa y prefix cache); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: TTFT de 0,20-0,39 s en prompts cortos y 14,6-29,7 s en documentos de 32K-64K; velocidad de generacion de 48,7-107,7 tok/s segun categoria y uso de spec decoding; TPOT de 9,3-30,6 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-EXL3-4.09bpw (este) | 7,38 B (26,15 B pesos cuantizados) | 262.144 | Apache 2.0 | Hugging Face, 138 descargas | Cuantizacion EXL3, 15,41 GB, con drafter sidecar |
| thinkingmachines/Inkling-2-Mini (fuente) | 26,15 B pesos (NVFP4/FP8) | no disponible | Apache 2.0 | Hugging Face | 20,16 GB en formato original; referencia de calidad |
| Inkling-2-Mini-DFlash2-EXL3-4.00bpw-SAGE-REXL3 | no disponible | no disponible | Apache 2.0 | Hugging Face | Drafter sidecar complementario para decodificacion especulativa |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: +0,49 % de perplejidad global y +2,73 % en chat, el tipo de texto mas afectado; con solo 766 tokens de chat, la cifra es indicativa.
- El pack tiene menor NLL que el fuente solo en 4 de 16 filas de evaluacion; el resto empeora ligeramente.
- La evaluacion por tipo de texto usa solo 2 filas por categoria, por lo que las cifras por tipo no son concluyentes.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas especificas del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el rendimiento en produccion.
- El despliegue validado es exclusivamente REXL3 en DGX Spark; no se han publicado pruebas en otros motores de inferencia.
- El contexto de 262.144 tokens se configura en el servidor, pero no se documenta la ventana nativa del modelo base ni su comportamiento mas alla de 64K.
- La decodificacion especulativa requiere el drafter sidecar DFlash2, que es un artefacto separado y debe descargarse aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/r0b0tlab/Inkling-2-Mini-EXL3-4.09bpw-SAGE-REXL3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/r0b0tlab/Inkling-2-Mini-DFlash2-EXL3-4.00bpw-SAGE-REXL3
