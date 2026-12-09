# w3joe/Qwen4-35B-A3B-abliterated-NVFP4

## Resumen

Qwen4-35B-A3B-abliterated-NVFP4 es un checkpoint de precisión mixta publicado por el usuario w3joe sobre el modelo base Qwen4-35B-A3B-abliterated, a su vez derivado del modelo Qwen4 de Alibaba Cloud. Se trata de una variante "abliterated" (con las direcciones de rechazo eliminadas del espacio de activaciones) cuantizada en formato NVFP4 para su despliegue eficiente en hardware Blackwell, concretamente en un Dell GB10. El resultado es un archivo de 46,88 GB que ocupa aproximadamente un 59 % menos que la versión BF16 original de 113,65 GB.

El modelo conserva la arquitectura MoE del Qwen4 original, con 40 capas y expertos enrutados, y una tabla de embeddings n-gram en FP8. Los 27 proyectores de atención editados durante el proceso de abliteración mantienen los valores BF16 exactos de la release base, mientras que los expertos enrutados emplean pesos y escalas W4A4 NVFP4 procedentes de la cuantización de RadixArk. El checkpoint está pensado para inferencia con vLLM usando kernels nativos NVFP4 (FlashInfer) y decodificación especulativa MTP.

La relevancia de esta ficha radica en que combina tres tendencias actuales: la cuantización de baja precisión (FP4) para reducir requisitos de memoria, la eliminación de mecanismos de rechazo (abliteration) para usos de investigación sin restricciones de contenido, y el despliegue en hardware de consumo profesional como el GB10. No obstante, los datos de rendimiento publicados son limitados y proceden únicamente de las pruebas del propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas con expertos enrutados |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | no disponible (el nombre indica A3B, es decir, ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | 12.288 tokens en la configuración de prueba (máximo probado); contexto nativo del modelo base no disponible |
| Tipos de cuantización | NVFP4 (W4A4) en expertos enrutados; FP8 en tabla de embeddings n-gram; BF16 en 27 proyectores de atención editados; KV cache FP8 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards), 46,88 GB; también existe GGUF Q4_K_M (36,08 GB) y Q8_0 (59,98 GB) en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 40 capas, tal como se deduce de la descripción de la cuantización ("the routed experts in all 40 layers"). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica principal de este checkpoint no reside en el entrenamiento, sino en la cuantización: los expertos enrutados usan pesos W4A4 NVFP4 con escalas, la tabla de embeddings n-gram usa FP8 y los 27 proyectores de atención editados conservan BF16 exacto para preservar el efecto de la abliteración.

El proceso de abliteración eliminó las direcciones de rechazo de las activaciones, de modo que el modelo deja de producir negativas ante peticiones benignas (0/57 rechazos frente a 14/57 del modelo stock según el autor). La verificación byte a byte del resto de pesos contra el checkpoint de RadixArk garantiza la integridad de la cuantización. La decodificación especulativa MTP (multi-token prediction) con un draft token está habilitada en la configuración de referencia, junto con prefix caching y kernels FlashInfer NVFP4.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (thinking) activable o desactivable mediante el parser `qwen4`.
- Razonamiento matemático y de código: las pruebas del autor incluyen comprobaciones estrictas de matemáticas, código, instrucción y recuperación (6/18 superadas).
- Recuperación de información y respuesta a preguntas tipo MMLU (81,75 % en la muestra de 570 preguntas).
- Conversación multi-turno con contexto de hasta 12.288 tokens en la configuración probada.
- Capacidad multimodal limitada: la configuración de referencia desactiva explícitamente imagen y vídeo (`--limit-mm-per-prompt '{"image":0,"video":0}'`), por lo que en este checkpoint el uso es solo texto.
- Sin rechazos ante peticiones benignas: el proceso de abliteración elimina las negativas en el conjunto de prueba de JailbreakBench.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible; el parser de razonamiento y la plantilla de chat de Qwen4 sugieren compatibilidad, pero no se documenta.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando respuestas con la versión stock para analizar qué se pierde y qué se gana en el proceso de abliteración.
- Evaluación de cuantización FP4: sirve como banco de pruebas para medir la degradación de precisión (MMLU 82,63 % → 81,75 %) al pasar de BF16 a NVFP4 en un MoE de 40 capas.
- Despliegue en hardware Blackwell de gama profesional: el checkpoint está optimizado para el Dell GB10 con vLLM y kernels FlashInfer, lo que permite ejecutar un MoE de ~57B parámetros totales en un único dispositivo con 46,88 GB de pesos.
- Generación de texto en inglés sin filtros para entornos de investigación controlados: útil en estudios de sesgo, toxicidad o robustez donde los rechazos del modelo base distorsionan las mediciones.
- Benchmarking de decodificación especulativa: la configuración MTP con un draft token permite medir el impacto del speculative decoding en throughput (46,46–41,96 tok/s según contexto).
- Pruebas de recuperación y matemáticas con contexto largo: la ventana de 12.288 tokens y el prefix caching habilitan experimentos de retrieval-augmented generation en una sola GPU.
- Comparación de formatos de pesos: al existir versiones NVFP4, BF16 y GGUF del mismo modelo, permite evaluar latencia, memoria y calidad entre formatos en un mismo hardware.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de las pruebas del autor en un Dell GB10 con vLLM, comparando el modelo stock NVFP4 con el abliterated NVFP4.

| Prueba | Stock NVFP4 | Abliterated NVFP4 |
|---|---:|---:|
| MMLU (570 preguntas, thinking off) | 82,63 % | 81,75 % |
| Comprobaciones estrictas de matemáticas, código, instrucción y recuperación | 7/18 | 6/18 |
| Rechazos totales o parciales en 57 prompts benignos | 14/57 | 0/57 |
| Decode sin contexto previo | 48,93 tok/s | 46,46 tok/s |
| Decode tras 4.096 tokens previos | 41,27 tok/s | 41,60 tok/s |
| Decode tras 8.192 tokens previos | 40,71 tok/s | 41,96 tok/s |

Las cifras de velocidad son la mediana de cinco ejecuciones con una petición, 2.048 tokens de entrada y 128 tokens generados, con KV cache FP8, un draft MTP y contexto máximo de 12.288 tokens. No se han publicado resultados de benchmarks estándar (HumanEval, GSM8K, MMLU completo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan 46,88 GB; con KV cache FP8 y overhead de vLLM, se recomienda al menos 60–70 GB de memoria unificada o VRAM. La configuración probada usa `--gpu-memory-utilization 0.60` en un GB10.
- GPU recomendadas: Dell GB10 (probada), NVIDIA Blackwell (B200, RTX 50 series con soporte NVFP4). No se garantiza funcionamiento en arquitecturas anteriores sin kernels NVFP4 nativos.
- GPU de consumo: el tamaño de 46,88 GB impide su ejecución en GPUs consumer de 24 GB (RTX 4090) o 32 GB; encajaría en configuraciones con 48 GB o más (RTX 6000 Ada, A6000) solo si se dispone de kernels NVFP4, lo cual no está confirmado. La versión GGUF Q4_K_M (36,08 GB) es más viable en consumer con llama.cpp.
- Opciones de despliegue: vLLM con build compatible con Qwen4 y kernels NVFP4 nativos (imagen ARM64 fijada en la model card); llama.cpp para las versiones GGUF; no se menciona soporte de TGI, Ollama ni TensorRT-LLM.
- Latencia y throughput: 46,46 tok/s sin contexto previo y 41,60–41,96 tok/s con 4.096–8.192 tokens de contexto, medidos en GB10 con una sola petición y `--max-num-seqs 1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-NVFP4 (este) | 56,8B totales | 12.288 (probado) | NVFP4, safetensors | Apache 2.0 | Hugging Face, 276 descargas |
| Qwen4-35B-A3B-abliterated (BF16) | 56,8B totales | no disponible | BF16, 113,65 GB | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 (stock) | 56,8B totales | no disponible | NVFP4 | no disponible | Hugging Face |
| Qwen4-35B-A3B-abliterated-GGUF | 56,8B totales | no disponible | GGUF Q4_K_M / Q8_0 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables más allá de los ya mostrados en la tabla de rendimiento (stock vs. abliterated). No se han identificado alternativas de otros fabricantes con características equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteración elimina los rechazos, lo que implica que el modelo puede generar contenido que el Qwen4 original bloquearía; no es apto para aplicaciones de producción orientadas al público sin filtros adicionales.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado.
- La ventana de contexto probada es de 12.288 tokens; no se confirma el contexto nativo del modelo base ni su comportamiento más allá de ese límite.
- Los benchmarks publicados son limitados: MMLU con 570 preguntas y 18 comprobaciones estrictas, insuficientes para caracterizar el rendimiento general. No hay datos de HumanEval, GSM8K ni evaluaciones estándar completas.
- La cuantización NVFP4 degrada ligeramente la precisión (MMLU −0,88 puntos; 6/18 vs 7/18 en comprobaciones estrictas) y requiere kernels específicos de hardware Blackwell.
- El checkpoint está pensado para vLLM con una imagen concreta; el soporte en otros frameworks (llama.cpp, TGI, Ollama) solo está disponible vía las versiones GGUF del repo separado.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated en entornos regulados.
- El número de descargas (276) y likes (0) es bajo, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-NVFP4
- Modelo base abliterated BF16: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated
- Versiones GGUF: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-GGUF
- Checkpoint NVFP4 stock de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Shards safetensors: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-NVFP4/tree/main
- Checksums SHA256: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-NVFP4/blob/main/SHA256SUMS
- Metadatos de build GB10: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-NVFP4/blob/main/GB10_BUILD.json
- Dataset JailbreakBench (split benign): https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors/viewer/behaviors/benign
