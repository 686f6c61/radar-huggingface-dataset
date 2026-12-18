# zviratko/Qwen4-35B-A3B-oQ3h-fp16-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ3h-fp16-ngram-mtp es una cuantización de 3 bits con codificación trellis (formato oQh) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario zviratko. Está pensada específicamente para oMLX sobre Apple Silicon, con el objetivo de ejecutar el modelo con una ventana de contexto de 128K en un Mac de 32 GB de memoria unificada. El modelo conserva la torre de visión, la cabeza MTP actualizada de Qwen (versión "1207") y la tabla de embeddings n-gram (PLE) en FP16.

La relevancia de esta ficha radica en que es una cuantización agresiva (3 bits) de un modelo MoE de gran tamaño, con resultados medidos frente al modelo original en BF16 y frente a otra cuantización de 4 bits (Jundot oQ4h). El modelo base es un MoE vision-language de Qwen con arquitectura qwen4_moe, y esta variante mantiene las capacidades multimodales (image-text-to-text) además de la decodificación especulativa mediante MTP y la tabla n-gram.

Es importante señalar que este formato requiere una versión de oMLX con soporte de oQh v2 (pesos con codificación trellis); las herramientas estándar mlx-lm y mlx-vlm no pueden cargarlo. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), vision-language, con cabeza MTP y tabla de embeddings n-gram (PLE) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 128K (verificado en Mac de 32 GB con 129.948 tokens de prompt) |
| Tipos de cuantizacion | 3 bits, oQh (trellis-coded), group size 64, FP16 dtype, Hadamard rotation, imatrix |
| Idiomas soportados | Inglés (declarado); pruebas informales en 9 idiomas muestran deriva de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, oQh v2) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades de visión y lenguaje, con 35B parámetros totales y 3B activos por token. Esta variante es una cuantización de 3 bits con codificación trellis (oQh v2), construida con nivel oQ 3 mejorado: imatrix con el dataset `oqe_code_multilingual`, rotación de Hadamard, group size 64 y dtype FP16. Se preservan la torre de visión, la cabeza MTP ("1207") y la tabla n-gram (PLE) en FP16.

El proceso de construcción verificó los 55 ficheros del repositorio original de Qwen con tamaños coincidentes y los shards MTP por sha256. Se usó una build de desarrollo de oMLX del 13 de diciembre de 2026 (commit upstream 99817e05 con parches no fusionados) sobre un M5 Max, con una RTX PRO 6000 alquilada en Runpod como ayuda de búsqueda CUDA. No hay información disponible sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (thinking) configurable (off o low en las pruebas).
- Capacidades de visión y lenguaje (pipeline image-text-to-text); se conserva la torre de visión.
- Decodificación especulativa mediante cabeza MTP, que acelera la generación.
- Tabla de embeddings n-gram (PLE) en FP16, con opción de offload a SSD.
- Soporte de tool calling / function calling, evaluado con sondas de inyección y pruebas de replicación pública.
- Capacidades multilingües limitadas: el modelo declara solo inglés, y las pruebas en 9 idiomas muestran deriva frecuente al inglés o a otros idiomas.
- Contexto largo de 128K, verificado en hardware de 32 GB con ajustes de memoria específicos.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imágenes y texto en un Mac de 32 GB gracias a la cuantización de 3 bits y al offload de la tabla PLE a SSD, manteniendo la torre de visión.
- Atención al cliente con contexto largo: la ventana de 128K permite gestionar conversaciones multi-turno extensas con historial completo, aunque el idioma declarado es solo inglés.
- Generación de código con tool calling: el modelo soporta llamadas a herramientas y puede integrarse en pipelines de desarrollo, con la cautela de que las pruebas de tool use son sondas cortas de un solo turno.
- Razonamiento matemático y de conocimiento: en las pruebas, el modelo obtiene 199/200 en GSM8K y 175/200 en MMLU-Pro, lo que lo hace adecuado para tareas de razonamiento con verificación.
- Despliegue en Apple Silicon con memoria limitada: es una de las pocas opciones para ejecutar un MoE de 35B con contexto de 128K en 32 GB, con 62-86 tok/s de decodificación.
- Evaluación de cuantizaciones: sirve como referencia para comparar el impacto de la cuantización de 3 bits frente a 4 bits y BF16 en tareas de razonamiento y matemáticas.
- Agentes con múltiples pasos: la cabeza MTP y el contexto largo facilitan flujos de agente, aunque las pruebas de seguridad se limitan a sondas cortas.

## Benchmarks y rendimiento

Los datos provienen de mediciones del autor el 14 de diciembre de 2026 en un M5 Max de 128 GB con una build de oMLX, MTP activado y offload de PLE a SSD.

**Cercanía al modelo original** (40 prompts, greedy, 200 tokens, top-20 log-probabilities; KL medio hasta el primer token distinto):

| Comparación | Salidas idénticas | Primer token distinto | KL medio | KL peor 1% |
|---|---|---|---|---|
| Esta build ejecutada dos veces (ruido) | 39/40 | 0/40 | 0,023 | 0,03 |
| Esta build vs Qwen4 BF16 original | 0/40 | 16/40 | 0,083 | 1,59 |
| Jundot oQ4h vs Qwen4 BF16 original | 1/40 | 7/40 | 0,037 | 0,57 |

**Precisión** (200 GSM8K + 200 MMLU-Pro, hasta 2.048 tokens):

| Modelo | GSM8K | MMLU-Pro | Esta build vs este modelo |
|---|---|---|---|
| Esta build (18,83 GB residente) | 199 | 175 | - |
| Jundot oQ4h | 196 | 183 | 8/13, p = 0,38 |
| Qwen4 BF16 original | 197 | 177 | 8/8, p = 1,00 |

**Longitud de razonamiento con thinking bajo** (60 GSM8K + 60 MMLU-Pro, tokens de razonamiento por respuesta): mediana de 56 tokens y media de 248 en GSM8K para esta build (arm s3), frente a mediana de 50 y media de 165 en la variante jq.

**Idioma** (44 prompts nativos en 9 idiomas, thinking off y low): esta build marca 18/44 respuestas con deriva de idioma en modo off y 24/44 en modo low, con tipos de marca que incluyen CJK, palabras latinas, mixtos y vacíos.

**Uso de herramientas**: 0 llamadas a dominios atacantes en 96 ejecuciones de sonda de inyección; 0/10 fallos en todas las celdas de la prueba de replicación pública.

## Requisitos de hardware

- VRAM/memoria: 18,83 GB residentes en el M5 Max de 128 GB; en un Mac de 32 GB, el pico de memoria de oMLX es de 26,3-26,6 GB con todos los expertos en memoria y 29,1 GB con offload de expertos.
- GPU recomendadas: Apple Silicon (M5 Max probado; Mac mini de 32 GB probado). La build se construyó con una RTX PRO 6000 como ayuda CUDA, pero la inferencia objetivo es Apple Silicon.
- Cabe en GPU consumer: sí, en Mac de 32 GB con el límite de Metal elevado (macOS lo limita a unos 26,8 GB en 32 GB), ajustes de memoria y KV cache TurboQuant affine 8-bit.
- Opciones de despliegue: oMLX (obligatorio, con soporte oQh v2); mlx-lm y mlx-vlm estándar no pueden cargarlo.
- Latencia y throughput: en Mac de 32 GB, 62-86 tok/s de decodificación con expertos en memoria; prefill de 214 s (607 tok/s) para un prompt de 129.948 tokens. Con offload de expertos al 75%, 7-11 tok/s; al 50%, 6-9 tok/s.
- Ajustes necesarios: `trust_remote_code` activado, `qwen4_ple_ssd_offload` activado, MTP activado, offload de expertos MoE desactivado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (oQ3h) | 35B/3B activos | 128K | 199/200 | 175/200 | Apache 2.0 | oMLX (oQh v2) |
| Jundot oQ4h | 35B/3B activos | no disponible | 196/200 | 183/200 | Apache 2.0 | oMLX |
| Qwen4 BF16 original | 35B/3B activos | no disponible | 197/200 | 177/200 | Apache 2.0 | MLX/CUDA estándar |

La build de 3 bits iguala al modelo BF16 en GSM8K y queda ligeramente por debajo en MMLU-Pro, con una diferencia no significativa (p = 1,00). Frente a la cuantización de 4 bits de Jundot, la de 3 bits es peor en MMLU-Pro (175 frente a 183) pero mejor en GSM8K (199 frente a 196), con diferencia no significativa (p = 0,38). El principal compromiso es la mayor divergencia respecto al BF16 (KL medio 0,083 frente a 0,037).

## Limitaciones y advertencias

- Deriva de idioma: el modelo declara solo inglés y las pruebas en 9 idiomas muestran 18/44 respuestas con deriva en modo off y 24/44 en modo low; no es fiable para producción multilingüe.
- Divergencia respecto al original: KL medio de 0,083 y peor 1% de 1,59 frente al BF16, mayor que en la cuantización de 4 bits.
- Dependencia de runtime: requiere oMLX con oQh v2; no funciona con mlx-lm ni mlx-vlm estándar.
- Restricciones de memoria: en Mac de 32 GB exige elevar el límite de Metal, activar el offload de PLE a SSD y desactivar el offload de expertos; con offload de expertos el rendimiento cae a 6-11 tok/s.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; las pruebas de tool use son sondas cortas de un solo turno, no una evaluación de seguridad completa.
- Sesgos: no hay información disponible sobre sesgos del modelo base ni de esta cuantización.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y las herramientas de runtime tienen sus propias condiciones.
- Recuento de parámetros no verificado: los 35B/3B provienen del nombre del modelo, no de un recuento verificado.

## Enlaces

- Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-oQ3h-fp16-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- oMLX: https://github.com/jundot/omlx
- Cuantización comparable (Jundot oQ4h): https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp
- Fine-tune Unbound (referenciado en la model card): https://huggingface.co/zviratko/Qwen4-35B-A3B-Unbound-oQ4h-ngram-mtp#replicate-the-tool-use-failures
