# tngtech/Inkling-2-Mini-NVFP4-GGUF

## Resumen

Inkling-2-Mini-NVFP4-GGUF es una conversión al formato GGUF del modelo thinkingmachines/Inkling-2-Mini, publicada por tngtech. Se trata de un modelo de lenguaje multimodal (texto e imagen) con arquitectura de mezcla de expertos (MoE) y un núcleo recurrente ("looped core") en el que las capas 6 a 17 se ejecutan tres veces por token. El modelo cuenta con 26.070.390.272 parámetros totales, 128 expertos enrutados (8 activos por token) y una ventana de contexto nativa de 1.048.576 tokens.

La particularidad de esta conversión es que preserva los pesos de los expertos en NVFP4 de forma bit-exacta, sin dequantizar ni recuantizar, y los ejecuta sobre la ruta nativa de tensor cores FP4 de las GPU Blackwell (sm_120) de llama.cpp. El resto de tensores se almacenan en Q8_0, BF16 o F32 según su función, lo que da como resultado un archivo de 17,63 GB más un proyector visual BF16 de 642 MB.

El modelo resulta relevante porque demuestra que es posible ejecutar un MoE multimodal de 26.000 millones de parámetros con contexto de hasta 600.000 tokens en una única GPU de consumo de 32 GB (RTX 5090), manteniendo la calidad del checkpoint original y alcanzando velocidades de decodificación de unos 109 tok/s. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Inkling2LoopForConditionalGeneration` (`inkling2_loop` en llama.cpp); mezcla de expertos con nucleo recurrente |
| Parametros totales | 26.070.390.272 |
| Parametros activos | 8 de 128 expertos enrutados por token (sin experto compartido); cifra exacta de parametros activos no disponible |
| Longitud de contexto | 1.048.576 nativa; 600.000 tokens probados con KV q8_0 en RTX 5090 (32 GB) |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), Q8_0 (expertos capas 20-23, atencion, embeddings, unembedding, attn_rel), F32 (controladores de bucle), BF16 (normas, convoluciones, router, clips, attention sink) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (744 tensores); incluye `mmproj-Inkling-2-Mini-BF16.gguf` para vision y `Inkling-2-Mini-DSpark-Q8_0.gguf` para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer MoE con 24 capas: 20 de atencion de ventana deslizante y 4 de atencion completa. El nucleo recurrente lo forman las capas 6 a 17, que se ejecutan tres veces por token. Cuenta con 128 expertos enrutados de los que se activan 8 por token, sin experto compartido, con tamano oculto de 2.304 y FFN de experto de 1.152. El vocabulario es de 200.058 tokens. La torre de vision tiene 23 capas, tamano oculto 1.024 y parches de 20 pixeles, proyectados a las 2.304 dimensiones del modelo de lenguaje.

Los pesos originales se distribuyen en NVFP4 (expertos de capas 0-19, formato E2M1 con escalas de bloque E4M3 y escala por experto) y MXFP8 (expertos de capas 20-23, E4M3 con UE8M0 cada 32). La conversion de tngtech mantiene los 40 tensores NVFP4 bit-exactos (20.400 millones de valores de 4 bits, escalas de bloque y escalas por experto verificados contra el checkpoint original) y convierte los MXFP8 a Q8_0 con un error RMS relativo del 0,55 %, ya que ggml no dispone de tipo MXFP8. Las proyecciones de atencion y la puerta de atencion se almacenan en Q8_0 porque se ejecutan tres veces por token en el bucle, reduciendo los bytes leidos por token. El tensor `attn_rel` se guarda en Q8_0 por velocidad: en BF16 costaba entre un 10 y un 20 % de throughput de decodificacion en CUDA. Los controladores del bucle se mantienen en F32 (ensanchamiento exacto del BF16 original). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes mediante el proyector visual incluido (pipeline image-text-to-text).
- Capacidad de mezcla de expertos con 8 expertos activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano.
- Contexto muy largo: hasta 1.048.576 tokens nativos, con 600.000 tokens verificados en una GPU de 32 GB.
- Decodificacion especulativa opcional mediante el drafter DSpark incluido (mejora del 15 % en RTX 5090 de escritorio con n_max 1).
- Soporte de etiquetas think segun la model card del modelo base (no confirmado en la informacion disponible de esta conversion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 600.000 tokens de contexto en una RTX 5090, lo que permite introducir manuales tecnicos completos con figuras y diagramas y formular preguntas sobre ellos en una sola pasada.
- Asistencia sobre capturas y diagramas: gracias al proyector visual BF16, se puede usar para describir interfaces, interpretar graficos o extraer informacion de imagenes tecnicas dentro de un flujo conversacional.
- Despliegue local en estacion de trabajo: con 17,63 GB en disco y cabida en una GPU de 32 GB, es adecuado para entornos de desarrollo donde no se permite enviar datos a la nube, manteniendo velocidades de unos 109 tok/s.
- Prototipado de agentes con contexto largo: la ventana de 1M tokens permite mantener historiales de conversacion y resultados de herramientas extensos sin truncamiento, util en pipelines de agentes multi-paso.
- Generacion asistida en terminal o IDE: el modelo se puede servir con llama.cpp y consumir desde herramientas de linea de comandos o editores, aprovechando la decodificacion especulativa para reducir latencia en respuestas cortas.
- Experimentacion con cuantizacion FP4 en Blackwell: sirve como referencia para evaluar el rendimiento de la ruta nativa FP4 de llama.cpp en sm_120 frente a conversiones Q4_K tradicionales, con pesos de expertos bit-exactos.
- Investigacion en arquitecturas recurrentes: el nucleo con tres pasadas por token sobre las capas 6-17 lo convierte en un banco de pruebas para estudiar el efecto del bucle en calidad y coste.

## Benchmarks y rendimiento

La model card reporta comparaciones cualitativas y de divergencia, no una tabla numerica de benchmarks estandar. Los datos disponibles son:

| Metrica | Resultado |
|---|---|
| IFBench, MMLU-Pro, terminal-bench 2.0 | Dentro del ruido entre ejecuciones respecto al original servido de forma nativa |
| Divergencia KL (acuerdo en el siguiente token mas probable) | 94-96 % frente al 95,5-96 % de autoacuerdo del original, en KV f16, q8_0 y q4_0 |
| Throughput de decodificacion (RTX 5090 escritorio, temperatura 1) | ~109 tok/s |
| Throughput con drafter DSpark (n_max 1) | ~125 tok/s (+15 %) |
| Throughput (RTX 5090 Laptop, 105 W) | ~75 tok/s (el drafter lo ralentiza) |
| Throughput (DGX Spark) | ~44 tok/s (el drafter lo ralentiza) |
| Contexto probado | 600.000 tokens con KV q8_0 en RTX 5090 (32 GB) |

No se han publicado resultados numericos de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo del modelo ocupa 17,63 GB y el proyector visual 0,64 GB; con KV q8_0 cabe en 32 GB con contexto de hasta 600.000 tokens.
- GPU recomendadas: RTX 5090 (32 GB) para la ruta nativa FP4 (sm_120); DGX Spark funciona con rendimiento inferior (~44 tok/s).
- Cabe en GPU de consumo: si, en RTX 5090 de escritorio y portatil; la ruta FP4 requiere arquitectura Blackwell para aprovechar los tensor cores FP4.
- Opciones de despliegue: llama.cpp con soporte de `--mmproj` para vision; compatible con endpoints segun los tags del repositorio.
- Latencia y throughput: ~109 tok/s en RTX 5090 de escritorio, ~125 tok/s con el drafter DSpark; ~75 tok/s en RTX 5090 Laptop a 105 W; ~44 tok/s en DGX Spark.
- Decodificacion especulativa: el drafter DSpark Q8_0 mejora el rendimiento en escritorio pero lo empeora en portatil y DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| tngtech/Inkling-2-Mini-NVFP4-GGUF | 26,07 B totales (MoE, 8/128 activos) | 1.048.576 | Apache 2.0 | Conversion GGUF con expertos NVFP4 bit-exactos; vision incluida |
| thinkingmachines/Inkling-2-Mini | 26,07 B totales (MoE) | 1.048.576 | Apache 2.0 | Checkpoint original en NVFP4/MXFP8; requiere pila de inferencia del autor |
| unsloth/Inkling-2-Mini-UD-Q4_K_XL | 26,07 B totales (MoE) | 1.048.576 | Apache 2.0 | Conversion GGUF alternativa; segun la model card, tensores byte-identicos a esta conversion |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La ruta FP4 nativa requiere GPU Blackwell (sm_120); en hardware anterior el rendimiento puede degradarse o no aprovechar los pesos NVFP4.
- El drafter de decodificacion especulativa ralentiza la inferencia en RTX 5090 Laptop y DGX Spark, por lo que debe desactivarse en esos entornos.
- El modelo base puede generar alucinaciones; no se han publicado evaluaciones especificas de factualidad en esta conversion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de vision.
- El contexto maximo probado (600.000 tokens) es inferior al nativo (1.048.576); superar el probado en 32 GB requeriria cuantizaciones KV mas agresivas o mas VRAM.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tngtech/Inkling-2-Mini-NVFP4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversion alternativa de unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
