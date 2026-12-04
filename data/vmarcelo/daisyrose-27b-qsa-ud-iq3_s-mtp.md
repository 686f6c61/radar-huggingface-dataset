# vmarcelo/DaisyRose-27B-QSA-UD-IQ3_S-mtp

## Resumen

DaisyRose-27B-QSA-UD-IQ3_S-mtp es una cuantización GGUF en formato IQ3_S del modelo RadixArk/DaisyRose-27B, un transformer denso de 27.373 millones de parámetros (27,4B) construido sobre la arquitectura Qwen3.8. La publica el usuario vmarcelo e incorpora dos modificaciones sobre la cuantización estándar: por un lado, los 80 tensores FP32 del indexador QSA (Qwen Sparse Attention) versión 2, añadidos sin reentrenamiento; por otro, la cabeza MTP (Multi-Token Prediction) conservada para decodificación especulativa. El objetivo es ofrecer un modelo de 27B con ventana de 262.144 tokens ejecutable en una GPU de 16 GB mediante streaming de la caché K/V desde memoria del sistema.

La relevancia de esta ficha está en que el fichero no funciona con llama.cpp estándar ni con las aplicaciones construidas sobre él (LM Studio, Ollama). Requiere los forks Vmarcelo49/Qwen-QSA-llama.cpp o pentaCoxian/Qwen-QSA-llama.cpp, que implementan kernels de atención block-sparse QSA para Vulkan y CUDA. Con esa configuración, el autor reporta aproximadamente 800 tok/s de prefill y 54-68 tok/s de decodificación con 250K tokens de contexto llenos, usando 15,2 GiB de VRAM en una RX 9070 XT.

El modelo es solo texto, con licencia Apache 2.0 y un tamaño de repositorio de 12,3 GB. La cuantización IQ3_S sigue la receta UD-IQ3_S de Unsloth, con la imatrix calculada sobre el Qwen3.8-27B base y no sobre DaisyRose, lo que es un caveat relevante para la calidad de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.8, con indexador QSA (Qwen Sparse Attention) v2 y cabeza MTP |
| Parametros totales | 27.373.132.800 (27,4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible a 524.288 con YaRN (rope-scale 2) |
| Tipos de cuantizacion | IQ3_S (UD-IQ3_S de Unsloth); caché K/V en q8_0/q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único de 12,25 GB) |

## Arquitectura y entrenamiento

El modelo base RadixArk/DaisyRose-27B es un transformer denso de 27,4B parámetros de la familia Qwen3.8. Sobre esa base, esta cuantización añade el indexador QSA v2, compuesto por 80 tensores FP32 procedentes de higa2515/Qwen3.8-27B-QSA-BF16, que se incorporan sin reentrenamiento sobre DaisyRose. El indexador original fue destilado sobre el modelo Qwen3.8 base, no sobre DaisyRose, lo que introduce una discrepancia de dominio que conviene tener en cuenta. La cabeza MTP se mantiene para permitir decodificación especulativa con borradores internos.

La cuantización emplea la receta UD-IQ3_S de Unsloth con la imatrix `imatrix_unsloth.gguf`, calculada sobre Qwen3.8-27B base. El autor verifica que los 866 tensores de tipo coinciden con `Qwen3.8-27B-UD-IQ3_S.gguf` de unsloth, y que todos los tensores salvo los del indexador son idénticos byte a byte a la cuantización UD-IQ3_S simple. El injerto del indexador se realizó con el script `deploy/qsa27b-24gb/gguf_qsa_graft.py` del fork de Vmarcelo49. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general, heredado del modelo base Qwen3.8-27B.
- Procesamiento de contexto largo: ventana nativa de 262.144 tokens, ampliable a 524.288 con YaRN y streaming de caché K/V.
- Decodificación especulativa mediante la cabeza MTP conservada, con hasta 2 borradores por paso (`--spec-draft-n-max 2`).
- Atención dispersa QSA: enrutamiento sparse sobre la atención, con kernels específicos en Vulkan y CUDA.
- Soporte de plantillas Jinja (`--jinja`), lo que habilita tool calling y function calling si la plantilla del modelo base lo incluye.
- Ejecución multi-slot: hasta 2 agentes concurrentes de 128K cada uno, o 4 slots de 16K, en el fork recomendado.
- Solo texto: no hay capacidades de visión ni audio en esta cuantización.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentación extensa: con 262K tokens de contexto nativo, el modelo puede ingerir manuales técnicos, contratos o bases de código completas en una sola pasada, sin necesidad de trocear el contenido ni de pipelines RAG complejos.
- Agentes autónomos de larga duración: la ejecución con `-np 2` permite dos agentes de 128K tokens cada uno compartiendo una GPU de 16 GB, útil para orquestadores que mantienen estado conversacional prolongado y necesitan memoria de trabajo amplia.
- Asistencia en programación sobre repositorios medianos: con contexto de 128K-262K y soporte de plantilla Jinja, puede recibir varios ficheros de un proyecto y responder con parches o explicaciones, integrándose en flujos de revisión de código.
- Procesamiento por lotes de documentos legales o académicos: el prefill a ~800 tok/s permite procesar documentos largos de forma razonablemente rápida en hardware de consumo, con la caché K/V streamada desde RAM del sistema.
- Needle-in-a-haystack y auditoría de contexto: el autor verifica respuestas correctas con dos prompts concurrentes de 101K tokens, lo que lo hace adecuado para tareas de localización de información en corpus extensos.
- Despliegue en estaciones de trabajo con GPU de 16 GB: mediante streaming K/V y cuantización IQ3_S, permite servir un modelo de 27B con contexto muy largo en tarjetas como RX 9070 XT, RTX 4080 o RTX 5070 Ti, sin recurrir a GPUs de datacenter.
- Investigación sobre atención dispersa: sirve como banco de pruebas para evaluar QSA y MTP en un modelo real, ya que el fork expone variables de entorno para ajustar reserva de bloques, ventana MTP y streaming de caché.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad del autor en una RX 9070 XT con Vulkan:

| Escenario | Prefill | Decodificación | VRAM |
|---|---|---|---|
| 1 slot, 250K tokens llenos | ~800 tok/s | 54-68 tok/s | 15,2 GiB |
| 2 slots concurrentes, 101K tokens cada uno | ~880 tok/s | 30-37 tok/s por slot | ~15,5 GiB |
| 1 slot decodificando solo a 101K | no disponible | 61 tok/s | no disponible |
| 4 slots de 16K (`-np 4 -c 65536`) | no disponible | ~92 tok/s en total | no disponible |

## Requisitos de hardware

- VRAM estimada: ~15,2-15,5 GiB para contexto de 262K con streaming K/V activo y caché en q8_0/q4_0; el autor indica que `-ub 256` ahorra unos 250 MiB adicionales.
- Memoria del sistema: el streaming K/V mantiene las celdas antiguas en RAM fijada (pinned), aproximadamente 6,4 GiB a 262K tokens. Contextos mayores con YaRN incrementan principalmente el uso de RAM, no de VRAM.
- GPU probada: AMD RX 9070 XT (16 GB) con backend Vulkan. El fork también incluye kernels CUDA (`ggml-cuda/qsa-attn.cu`), pero no se documentan mediciones en GPU NVIDIA en la información disponible.
- GPU de consumo compatibles por VRAM: RTX 4080/4080 Super, RTX 4090, RTX 5070 Ti, RTX 5080, RX 7900 XT/XTX, RX 9070 XT. En tarjetas de 12 GB o menos no cabría con contexto largo sin reducir mucho la ventana o el streaming.
- GPU de datacenter: A100, H100 y similares son compatibles vía el fork con backend CUDA, aunque no hay cifras publicadas.
- Opciones de despliegue: exclusivamente los forks Vmarcelo49/Qwen-QSA-llama.cpp (recomendado) o pentaCoxian/Qwen-QSA-llama.cpp, compilando `llama-server` con `-DGGML_VULKAN=ON` o el backend CUDA equivalente. No funciona con llama.cpp upstream, LM Studio, Ollama ni vLLM.
- Latencia y throughput: ver tabla de benchmarks. El autor advierte que los slots se turnan en la GPU, de modo que un slot decodifica lentamente mientras el otro procesa un prompt largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-QSA-UD-IQ3_S-mtp (esta ficha) | 27,4B | 262K nativo / 524K YaRN | Apache 2.0 | GGUF IQ3_S | Requiere fork de llama.cpp; QSA + MTP |
| RadixArk/DaisyRose-27B (base) | 27,4B | No disponible | Apache 2.0 | No disponible | Modelo original sin cuantizar |
| unsloth/Qwen3.8-27B-GGUF (UD-IQ3_S) | ~27B | No disponible | Apache 2.0 | GGUF | Misma receta de cuantización, sin QSA ni MTP; funciona con llama.cpp estándar |
| higa2515/Qwen3.8-27B-QSA-BF16 | ~27B | No disponible | No disponible | BF16 | Fuente de los tensores del indexador QSA v2 |

No se dispone de datos de benchmarks que permitan comparar calidad entre estas variantes.

## Limitaciones y advertencias

- No es compatible con llama.cpp upstream, LM Studio, Ollama ni otras aplicaciones basadas en llama.cpp estándar. Cargarlo requiere compilar un fork específico, lo que limita su adopción en entornos gestionados.
- La imatrix empleada se calculó sobre Qwen3.8-27B base, no sobre DaisyRose, por lo que la asignación de bits de la cuantización puede no ser óptima para los pesos reales del modelo.
- El indexador QSA se destiló sobre el modelo base y se injertó sin reentrenamiento sobre DaisyRose; no hay evaluación publicada del impacto en calidad de esta combinación.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K, etc.) ni datos sobre sesgos, alucinación o rendimiento multilingüe.
- El autor documenta un bug de streaming K/V corregido en el commit `8a21b8a` que podía perder texto más allá de ~24K tokens; es imprescindible usar la última `main` del fork.
- La licencia Apache 2.0 permite uso comercial, pero la cadena de dependencias (modelo base, indexador, fork) debe verificarse por separado; el modelo base RadixArk/DaisyRose-27B figura como Apache 2.0 en la información disponible.
- El rendimiento medido corresponde a una única GPU AMD con Vulkan; no hay datos de throughput en NVIDIA ni en configuraciones multi-GPU.
- El contexto más allá de 262K depende de YaRN y degrada la calidad de forma no cuantificada; el autor no publica evaluaciones de perplejidad con rope-scale 2.
- Solo texto: no admite visión, audio ni otras modalidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vmarcelo/DaisyRose-27B-QSA-UD-IQ3_S-mtp
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Cuantización de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Indexador QSA BF16: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- Fork recomendado: https://github.com/Vmarcelo49/Qwen-QSA-llama.cpp
- Fork upstream QSA: https://github.com/pentaCoxian/Qwen-QSA-llama.cpp
- PR #1 (kernel Vulkan block-sparse QSA): https://github.com/pentaCoxian/Qwen-QSA-llama.cpp/pull/1
- PR #2 (streaming K/V QSA en Vulkan): https://github.com/pentaCoxian/Qwen-QSA-llama.cpp/pull/2
- PR #3 (scoring QSA fusionado, mat-vec IQ3, cabeza MTP): https://github.com/pentaCoxian/Qwen-QSA-llama.cpp/pull/3
- Paper referenciado en los tags: arxiv:2608.30320 (no verificado en la información disponible)
