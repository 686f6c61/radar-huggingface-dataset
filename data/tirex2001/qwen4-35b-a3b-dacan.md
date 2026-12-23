# tirex2001/Qwen4-35B-A3B-DACAN

## Resumen
Qwen4-35B-A3B-DACAN es una cuantización de texto del modelo oficial Qwen/Qwen4-35B-A3B, publicada por el usuario tirex2001 y orientada a su motor de inferencia propio, DACAN. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 40 capas y 256 expertos enrutados por capa (top-8), cuyos expertos se almacenan en NVFP4 y cuyas proyecciones densas, embeddings y salida se cuantizan en Q8_0, con tensores sensibles preservados en BF16/F16/F32.

La relevancia de esta ficha radica en que no es un GGUF convencional: requiere un motor que soporte la arquitectura `qwen4exp`, el tokenizador `qwen4` (BPE con ignore_merges), expertos NVFP4 y sus escalas. El autor publica mediciones propias en dos RTX 2080 Ti de 22 GB (sm75) y en una sola tarjeta de 22 GB, con decodificación de 127,6–128,8 tok/s y prefill de 3.610–3.871 tok/s en el primer caso. El modelo base declara una longitud de contexto nativa de 1.048.576 tokens en metadatos, aunque el propio autor advierte que se trata de un dato de metadatos y no de una longitud medida ni de un volumen que quepa por sí solo en VRAM.

El paquete incluye además dos componentes separados: un proyector de visión (`mmproj/mmproj-Qwen4-35B-A3B-Q8_0.gguf`) que, junto al encoder `dacan-vision`, habilita entrada de imágenes, y una cabeza MTP (multi-token prediction) para decodificación especulativa, disponible en dos cuantizaciones (`mtp-q8-small/` y `mtp-q2/`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (40 capas × 256 expertos enrutados, top-8); arquitectura declarada `qwen4exp` en el motor DACAN |
| Parametros totales | 55.518.096.512 (metadatos del Hub) |
| Parametros activos | no disponible (top-8 de 256 expertos por capa; el autor no publica el cómputo activo exacto) |
| Longitud de contexto | 1.048.576 tokens según metadatos (no medido) |
| Tipos de cuantizacion | NVFP4 en expertos (gate/up/down, una escala FP32 por cada una de 30.720 matrices); Q8_0 en PLE, proyecciones densas, embeddings y salida; BF16/F16/F32 en tensores sensibles según `quant-types.json` |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF en dos shards (repo de 45,9 GB); PLE de 160.003.584 filas × 128 valores en Q8_0 (21.760.487.424 bytes), puede residir en RAM del sistema |

## Arquitectura y entrenamiento
El modelo es una cuantización del Qwen/Qwen4-35B-A3B oficial (revisión `849378c8db0d4537b7c6731738147378729d8920`), generada a partir de los pesos BF16 originales y no de un GGUF ya existente; el autor indica que las tarjetas gráficas no participan en la creación de los pesos. La estructura es MoE con 40 capas y 256 expertos enrutados por capa, activando top-8. Los expertos (gate, up, down) se almacenan en NVFP4 con una escala FP32 por matriz (30.720 matrices en total), mientras que la tabla PLE (160.003.584 filas × 128 valores) y las proyecciones densas, embeddings y salida usan Q8_0. Los tensores sensibles se mantienen en BF16/F16/F32 según el mapa de tipos incluido en el repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la model card del modelo original y no aparecen en la información proporcionada. Como innovaciones técnicas destacables del paquete de cuantización, el autor incluye una cabeza MTP (multi-token prediction) para decodificación especulativa que propone hasta dos tokens por adelantado y cuya aceptación medida fue del 81–100 % en la variante Q2_0 y del 71–77 % en la variante Q8_0, sin diferencia apreciable de velocidad entre ambas (111,5–123,6 tok/s frente a 117,7–124,3 tok/s). También se documenta la posibilidad de mantener la tabla PLE en RAM del sistema y de usar `--kv-resident` para contextos largos.

## Capacidades
- Generación de texto conversacional en inglés y ruso (pipeline `text-generation`, tag `conversational`).
- Razonamiento multi-paso con modo de pensamiento: la model card menciona etiquetas think y recomienda `reasoning_budget_tokens: 4096` cuando se combinan herramientas y razonamiento.
- Soporte de tool calling / function calling, aunque el formato nativo del modelo está descrito por el autor como defectuoso (`<tool_call>read_file>`, `17=browser_vision({"…"})`, `terminal<command>…`); el parser de DACAN con `tool_call_recovery` recupera cinco de esas formas a `tool_calls` normales.
- Capacidades de agente y razonamiento multi-paso, con la advertencia de que los bucles degeneran en razonamiento cuando hay herramientas adjuntas (32/32 fallos en un día de pruebas con thinking+tools).
- Capacidad de visión opcional: el modelo no ve imágenes por sí solo; requiere el encoder `dacan-vision` (incluido en el archivo del motor) y el proyector `mmproj/mmproj-Qwen4-35B-A3B-Q8_0.gguf` (Q8_0, 614.194.208 bytes).
- Decodificación especulativa mediante cabeza MTP separada (`mtp-q8-small/` o `mtp-q2/`) con vocabulario de borrador compartido `mtp-draft-vocab.bin`.
- Mitigación de fugas de escritura extranjera: el autor documenta la inserción ocasional de jeroglíficos en texto ruso y propone un ban de logits sobre tokens CJK (−100 al id), con 30/30 respuestas limpias en una medición de 30×120 tokens a costa de ~24 % de velocidad en respuestas cortas.

## Casos de uso
- Asistente conversacional en ruso e inglés con contexto muy largo: el modelo declara 1.048.576 tokens de contexto nativo en metadatos y el motor permite `--kv-resident 131072` para mantener la KV en RAM; es adecuado para conversaciones multi-turno extensas o análisis de documentos largos, siempre que se acepte el coste de RAM fijada (34 GB y ~289 s de arranque en la configuración medida por el autor).
- Generación de código con tool calling en pipelines internos: el modelo soporta llamadas a funciones, aunque el formato nativo requiere el parser con `tool_call_recovery` del motor DACAN; encaja en flujos donde el orquestador pueda normalizar las cinco formas recuperables documentadas.
- Agentes con razonamiento acotado: combinando etiquetas think con `reasoning_budget_tokens: 4096` y `repeat_stop_tokens: 64`, el autor reporta que se contienen los bucles observados con herramientas adjuntas; útil para agentes de varios pasos con presupuesto de razonamiento controlado.
- Atención al cliente automatizada en ruso: el modelo base presenta fugas de caracteres CJK en ruso, por lo que en producción conviene aplicar el ban de logits CJK o uno de los adaptadores comunitarios (Russian-Fix-LoRA, Multilingual-Fix-LoRA) para garantizar salida limpia.
- Procesamiento de documentos con imágenes: con el proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf` y el encoder `dacan-vision` se habilita la entrada visual para tareas de extracción o descripción, aunque el autor no ha publicado mediciones de velocidad en visión.
- Despliegue en hardware de gama alta con VRAM limitada: la cuantización NVFP4 de expertos y Q8_0 del resto permite ejecutar el modelo en dos RTX 2080 Ti de 22 GB (sm75) a 127,6–128,8 tok/s de decodificación, un perfil útil para prototipado y evaluación local.
- Servicio con dos usuarios concurrentes: con `--batch 2` el autor mide 13–105 tok/s totales y un punto de trabajo de 131.072 tokens de contexto, adecuado para entornos de laboratorio con pocos usuarios simultáneos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta mediciones de inferencia propias (CUDA 13, driver 620.70.10):

| Configuración | Decodificación | Prefill | Notas |
|---|---|---|---|
| 2× RTX 2080 Ti 22 GB (sm75), 1 usuario | 127,6–128,8 tok/s | 3.610–3.871 tok/s | — |
| 2× RTX 2080 Ti, `--batch 2` | 13–105 tok/s totales | no disponible | Punto de trabajo: 131.072 de contexto |
| 2× RTX 2080 Ti, 1M × 2 slots con `--kv-resident 131072` | ~100 tok/s por slot | no disponible | 34 GB de RAM fijada, ~289 s de arranque |
| 1× RTX 2080 Ti 22 GB, `--threads 32`, 128k | 82,6 tok/s | no disponible | RSS 38,7 GB |
| 1× RTX 2080 Ti 22 GB, 256k | 77,9 tok/s | no disponible | RSS 42,3 GB |
| 1× RTX 2080 Ti 22 GB, 512k | 83,3 tok/s | no disponible | RSS 45,2 GB |
| 1× RTX 2080 Ti 22 GB, 1M | 78,8 tok/s | no disponible | RSS 50,9 GB; perfil de carga/decodificación con prompt corto |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el autor reporta RSS de 38,7 GB (128k), 42,3 GB (256k), 45,2 GB (512k) y 50,9 GB (1M) en una sola tarjeta de 22 GB con `--threads 32`, lo que implica que parte del modelo y de la KV reside fuera de VRAM.
- GPU recomendadas: el autor valida dos RTX 2080 Ti de 22 GB (sm75) y una sola RTX 2080 Ti de 22 GB; no publica mediciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 2080 Ti de 22 GB (una o dos unidades), con las cifras de RSS anteriores; no hay datos para otras tarjetas de consumo.
- Opciones de despliegue: motor DACAN (`dacan --native <shard 1> ... --serve`), que soporta la arquitectura `qwen4exp`, el tokenizador `qwen4`, expertos NVFP4 y escalas de expertos. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 127,6–128,8 tok/s y prefill de 3.610–3.871 tok/s en 2× RTX 2080 Ti con un usuario; 82,6 tok/s a 128k y 78,8 tok/s a 1M en una sola tarjeta.
- Integridad: el directorio principal se verifica con `sha256sum -c SHA256SUMS`; `mtp-q2/` tiene su propio `SHA256SUMS` y `mtp-q8-small/` se verifica con `sha256sum -c mtp-q8-small/SHA256SUMS`. La cabeza MTP no está cubierta por el `SHA256SUMS` del directorio principal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DACAN (esta ficha) | 55.518.096.512 totales, MoE top-8 | 1.048.576 (metadatos) | 127,6–128,8 tok/s en 2× RTX 2080 Ti 22 GB | apache-2.0 | GGUF en dos shards, 45,9 GB, motor DACAN |
| Qwen/Qwen4-35B-A3B (modelo base) | no disponible en la información | no disponible | no disponible | no disponible | pesos BF16 originales |
| Qwen4-35B-A3B-Russian-Fix-LoRA | adaptador LoRA sobre el base | no disponible | no disponible | no disponible | Hugging Face (0xHgageface) |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador LoRA sobre el base | no disponible | no disponible | no disponible | Hugging Face (LPFchan) |

Los dos adaptadores comunitarios no son alternativas completas, sino complementos que tratan externamente la fuga de escritura CJK en ruso que el autor atribuye a los pesos del base. No se dispone de datos de benchmarks que permitan comparar rendimiento con otros modelos de la misma categoría.

## Limitaciones y advertencias
- Fugas de escritura extranjera: el base inserta ocasionalmente jeroglíficos en texto ruso; la causa está en los pesos. El tratamiento documentado es un ban de logits CJK (−100 al id), que el motor acepta solo con un slot y cuesta ~24 % de velocidad en respuestas cortas, o el uso de los adaptadores Russian-Fix-LoRA y Multilingual-Fix-LoRA.
- Formato de tool calling defectuoso: el formato nativo produce salidas como `<tool_call>read_file>`, `17=browser_vision({"…"})` o `terminal<command>…`; es necesario el parser con `tool_call_recovery` de DACAN para normalizarlas.
- Bucles en razonamiento con herramientas: el autor reporta 32/32 fallos por bucle con thinking+tools a cualquier longitud de prompt; recomienda `reasoning_budget_tokens: 4096` y `repeat_stop_tokens: 64`.
- Decodificación fusionada problemática: `DACAN_QFUSE` está desactivado en esta cuantización porque provoca colapso en repetición tras ~500 palabras; sin él las respuestas son limpias y no más lentas en el equipo del autor (115–119 frente a 97–115 tok/s).
- Contexto declarado no medido: los 1.048.576 tokens son metadatos, no una longitud medida ni un volumen que quepa por sí solo en VRAM.
- Dependencia de motor: requiere un motor con arquitectura `qwen4exp`, tokenizador `qwen4` (BPE con ignore_merges), expertos NVFP4 y escalas de expertos; en la información disponible solo DACAN cumple esos requisitos.
- Visión no autónoma: el modelo no ve imágenes por sí solo; necesita el encoder `dacan-vision` y el proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf`, y no hay mediciones publicadas de velocidad en visión.
- Idiomas limitados a inglés y ruso; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación en la información disponible.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B, cuyos términos no se detallan en la información proporcionada.
- Dos shards: los dos archivos GGUF forman un único modelo; hay que pasar el primer shard al loader y mantener el segundo junto a él.

## Enlaces
- Hugging Face: https://huggingface.co/tirex2001/Qwen4-35B-A3B-DACAN
- Motor DACAN (repositorio): https://github.com/tirex999/DACAN
- Releases de DACAN (incluye `dacan-vision`): https://github.com/tirex999/DACAN/releases
- Sección de visión del README del motor: https://github.com/tirex999/DACAN#images-vision
- Adaptador Russian-Fix-LoRA: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Adaptador Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
