# w3joe/Qwen4-35B-A3B-abliterated-NVFP4

## Resumen

Qwen4-35B-A3B-abliterated-NVFP4 es un checkpoint cuantizado en precisión mixta del modelo Qwen4-35B-A3B en su variante "abliterated", publicada por el usuario w3joe. Se trata de un transformer de tipo Mixture of Experts (MoE) derivado del modelo base creado por el equipo Qwen de Alibaba Cloud, al que se le ha aplicado una modificación de tipo abliteration (eliminación de la dirección de rechazo en las proyecciones de atención) para reducir las negativas del modelo ante peticiones benignas. El resultado se ha cuantizado a NVFP4 (4 bits en pesos y activaciones) para su despliegue eficiente en hardware Blackwell.

El checkpoint ocupa 46,88 GB en 11 shards de safetensors, un 59% menos que la versión BF16 de 113,65 GB. Los pesos de los expertos enrutados de las 40 capas usan NVFP4 (W4A4) tomados de la release de RadixArk, la tabla de embeddings n-gram usa FP8 y las 27 proyecciones de atención editadas conservan los valores BF16 exactos de la release abliterated. El modelo está pensado para servir con vLLM sobre GPUs Blackwell, y el autor lo ha validado en una Dell GB10.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un MoE de gran tamaño con pocos parámetros activos, una modificación abliterated que altera el comportamiento de rechazo, y una cuantización NVFP4 nativa para hardware de nueva generación. Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 |
| Parametros totales | 56.823.261.843 (56,8 mil millones) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 12.288 tokens en la configuración probada (máximo del test; el máximo del modelo base no está disponible) |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos enrutados, FP8 en embeddings n-gram, BF16 en proyecciones de atención editadas; también existe GGUF Q4_K_M y Q8_0 del modelo base |
| Idiomas soportados | Inglés (en) declarado en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards), librería modelopt; GGUF disponible en la release del modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 40 capas y expertos enrutados por capa; la nomenclatura 35B-A3B indica aproximadamente 35 mil millones de parámetros totales en el modelo original y 3 mil millones activos por token. El checkpoint aquí descrito declara 56,8 mil millones de parámetros totales en safetensors, cifra que incluye la representación cuantizada y posiblemente componentes adicionales como la tabla de embeddings n-gram. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base, ya que la model card no los detalla.

La innovación técnica principal de esta release es la cuantización mixta: los expertos enrutados usan NVFP4 con escalas W4A4 procedentes de la release de RadixArk, la tabla de embeddings n-gram usa FP8 y las 27 proyecciones de atención editadas por el proceso de abliteration se mantienen en BF16 para preservar exactamente los valores del modelo abliterated. El autor verificó byte a byte el resto de pesos contra el checkpoint de RadixArk. La abliteration consiste en eliminar la dirección de rechazo de las proyecciones de atención, lo que reduce las negativas del modelo ante peticiones benignas (de 14/57 a 0/57 en el test del autor). La inferencia está optimizada para kernels nativos NVFP4 de FlashInfer en vLLM, con decodificación especulativa MTP (un draft) y caché KV en FP8.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (thinking) configurable mediante el parser `qwen4` de vLLM.
- Razonamiento matemático y resolución de problemas de varios pasos.
- Generación y comprensión de código, con verificaciones estrictas de matemáticas, código, instrucción y recuperación en los tests del autor.
- Recuperación de información (retrieval) y formateo estructurado, incluyendo salida en JSON.
- Reducción drástica de rechazos ante peticiones benignas gracias a la abliteration (0/57 en el test de JailbreakBench benign split).
- Capacidades multimodales desactivadas en la configuración probada (`--limit-mm-per-prompt '{"image":0,"video":0}'`); no se confirma soporte de visión o vídeo en esta release.
- Soporte de decodificación especulativa MTP para acelerar la generación.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue de inferencia de texto en GPUs Blackwell con vLLM: el checkpoint NVFP4 de 46,88 GB permite servir un MoE de gran tamaño en una sola GPU GB10 con 60% de utilización de memoria y contexto de 12.288 tokens, reduciendo costes frente a la versión BF16 de 113,65 GB.
- Investigación sobre abliteration y alineación: permite estudiar cómo la eliminación de la dirección de rechazo afecta a las tasas de negativa (de 14/57 a 0/57) manteniendo un MMLU de 81,75% frente al 82,63% del modelo sin modificar.
- Evaluación de cuantización NVFP4: sirve como referencia para medir la degradación de precisión y el throughput de kernels FlashInfer NVFP4 en comparación con BF16 y GGUF.
- Generación de código en pipelines internos: el modelo supera 6/18 verificaciones estrictas de matemáticas, código, instrucción y recuperación, adecuado para tareas de asistencia con validación posterior.
- Procesamiento de documentos en inglés con contexto medio: la ventana de 12.288 tokens y la caché KV en FP8 permiten resumir y extraer información de documentos técnicos.
- Prototipado de asistentes sin restricciones de contenido: la abliteration lo hace útil para entornos de investigación donde los rechazos benignos interrumpen flujos de trabajo, siempre con revisión humana.
- Benchmarking de hardware Blackwell: el autor publica velocidades de decodificación (46,46 tok/s sin contexto previo, 41,60 tok/s tras 4.096 tokens) que sirven como referencia de rendimiento para la GB10.

## Benchmarks y rendimiento

| Test | NVFP4 original | Abliterated NVFP4 |
|---|---:|---:|
| MMLU (570 preguntas, thinking off) | 82,63% | 81,75% |
| Verificaciones estrictas de matemáticas, código, instrucción y recuperación | 7/18 | 6/18 |
| Rechazos totales o parciales en 57 prompts benignos | 14/57 | 0/57 |
| Decodificación sin contexto previo | 48,93 tok/s | 46,46 tok/s |
| Decodificación tras 4.096 tokens previos | 41,27 tok/s | 41,60 tok/s |
| Decodificación tras 8.192 tokens previos | 40,71 tok/s | 41,96 tok/s |

Las pruebas de velocidad son la mediana de cinco ejecuciones con una petición, 2.048 tokens de entrada y 128 generados, con caché KV FP8, un draft MTP y contexto máximo de 12.288 tokens. El MMLU usó una muestra fija de 10 preguntas por asignatura con cinco ejemplos por asignatura. El test de rechazos usó un subconjunto filtrado del split benigno de JailbreakBench con límite de 128 tokens, por lo que mide el inicio de las respuestas.

## Requisitos de hardware

- VRAM estimada: 46,88 GB de pesos; con utilización de memoria del 60% en una GB10 el autor sirve el modelo con contexto de 12.288 tokens y caché KV FP8.
- GPU recomendadas: NVIDIA Blackwell (GB10 validada por el autor); se requieren kernels nativos NVFP4 de FlashInfer, por lo que GPUs anteriores (Ampere, Hopper sin soporte NVFP4) no son adecuadas para esta cuantización.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB) en formato NVFP4 completo; para esas GPUs existe la release GGUF Q4_K_M de 36,08 GB o Q8_0 de 59,98 GB del modelo base.
- Opciones de despliegue: vLLM con imagen ARM64 fijada por el autor (`vllm/vllm-openai@sha256:d835af2c...`), tensor-parallel-size 1, `--gpu-memory-utilization 0.60`, `--max-model-len 12288`, `--kv-cache-dtype fp8`, decodificación especulativa MTP.
- Latencia y throughput: 46,46 tok/s de decodificación sin contexto y 41,96 tok/s tras 8.192 tokens previos en la GB10, con una sola petición y `--max-num-seqs 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-NVFP4 (este) | 56,8B totales, 3B activos | 12.288 (probado) | 81,75% | Apache 2.0 | Hugging Face, 46,88 GB |
| Qwen4-35B-A3B-NVFP4 (RadixArk) | similar | no disponible | 82,63% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-abliterated (BF16) | similar | no disponible | no disponible | Apache 2.0 | Hugging Face, 113,65 GB |
| Qwen4-35B-A3B-abliterated-GGUF (Q4_K_M / Q8_0) | similar | no disponible | no disponible | Apache 2.0 | Hugging Face, 36,08 / 59,98 GB |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, lo que reduce las negativas ante peticiones benignas pero también puede aumentar la probabilidad de generar contenido inapropiado o dañino; requiere filtros externos en producción.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado.
- El contexto máximo probado es de 12.288 tokens; no se confirma el máximo real del modelo base.
- La cuantización NVFP4 introduce una degradación medible: MMLU baja de 82,63% a 81,75% y las verificaciones estrictas de 7/18 a 6/18.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor detectó deducciones en retrieval causadas por valores correctos envueltos en objetos JSON, lo que indica sensibilidad al formato de salida.
- Requiere hardware Blackwell y una build de vLLM con kernels NVFP4 nativos; no es desplegable en GPUs anteriores sin recurrir a la versión GGUF.
- La licencia Apache 2.0 permite uso comercial, pero la modificación abliterated puede entrar en conflicto con políticas de uso aceptable de plataformas o clientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Las capacidades multimodales están desactivadas en la configuración probada y no se documenta soporte de tool calling ni de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-NVFP4
- Modelo base abliterated BF16: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated
- Release GGUF del modelo base: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-GGUF
- Release NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Dataset JailbreakBench (split benigno): https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors/viewer/behaviors/benign
- Shards de safetensors: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-NVFP4/tree/main
- Checksums SHA256: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-NVFP4/blob/main/SHA256SUMS
- Metadatos de build GB10: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-NVFP4/blob/main/GB10_BUILD.json
