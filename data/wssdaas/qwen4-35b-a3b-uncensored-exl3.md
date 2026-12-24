# wssdaas/Qwen4-35B-A3B-Uncensored-EXL3

## Resumen

Qwen4-35B-A3B-Uncensored-EXL3 es una cuantización EXL3 de 4,36 bpw del checkpoint Qwen4-35B-A3B de Qwen, tras fusionarle a escala 1.8 la LoRA "uncensored" publicada por AtomicChat. El modelo resultante conserva la arquitectura Mixture-of-Experts (MoE) del original, con unos 35B de parámetros totales y 3B activos por token, y además mantiene el torre de visión, la cabeza MTP y una tabla de embeddings de n-gramas, lo que lo convierte en un modelo multimodal de texto e imagen orientado a conversación.

Lo relevante de esta publicación es su formato y su enfoque: se empaqueta en EXL3 (librería `exllamav3`) con un objetivo de 4,36 bits por peso, lo que reduce los pesos de texto a unos 22,1 GB repartidos en tres shards de safetensors, pensados para ejecutarse en GPUs de consumo o profesionales de 32 GB como la AMD Radeon AI PRO R9700. El recuento de parámetros del repo está sin verificar por la plataforma, y el tamaño total del repositorio alcanza 85,9 GB porque incluye dos copias de la tabla de n-gramas (BF16 de 40,96 GB y Q8 opcional de 21,76 GB).

Se trata de una conversión no oficial: no está afiliada ni respaldada por Qwen ni por AtomicChat, y hereda la licencia Apache-2.0 del modelo base. Su interés práctico está en ofrecer una versión sin filtros de contenido con cuantización de alto rendimiento lista para servidores de inferencia con ExLlamaV3/TensorFold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 35B (según nombre del base Qwen4-35B-A3B; recuento de parámetros del repo sin verificar) |
| Parametros activos | 3B (según nombre del base Qwen4-35B-A3B; sin verificar) |
| Longitud de contexto | ~200k tokens (inferido del informe de runtime a 200k); valor oficial no disponible |
| Tipos de cuantizacion | EXL3 4,36 bpw (codebook `mul1`), `lm_head` 8 bpw, MTP 4 bpw, torre de visión BF16, tabla n-gram BF16 o Q8 opcional |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, 3 shards + `model-vision.safetensors` + `ngram_embedding.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `Qwen4MoeForConditionalGeneration`, un transformer de tipo Mixture-of-Experts con 35B de parámetros totales y aproximadamente 3B activos por token (dato tomado del nombre del checkpoint base; el recuento de parámetros de este repositorio está marcado como sin verificar). Sobre ese backbone, el pipeline incorpora un torre de visión separada (`model-vision.safetensors`, 0,89 GB en BF16), una cabeza MTP (multi-token prediction) cuantizada a 4 bpw y una tabla de embeddings de n-gramas que se mantiene en BF16 de forma predeterminada, con una variante Q8 opcional. El `lm_head` se cuantiza a 8 bpw.

En cuanto al origen de los pesos, se parte de `Qwen/Qwen4-35B-A3B` en la revisión `849378c`; AtomicChat le fusiona una LoRA "uncensored" a escala 1.8 y publica el resultado en BF16. La card indica que 1.344 tensores permanecen idénticos byte a byte, incluidos torre de visión y MTP. Sobre ese BF16 se realiza la cuantización EXL3 con `exllamav3 1.7.4` en ROCm, objetivo 4,36 bpw, `-mae 0.01` y codebook `mul1`, calibrando con el corpus EXL3 incluido de 786.432 tokens. El layout de 128.018 tensores coincide con la receta pública R9700 de jayleaton. No se documentan detalles de dataset de entrenamiento original, número de tokens vistos ni procesos de RLHF/DPO.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat (plantilla incluida).
- Comprensión de imagen (pipeline `image-text-to-text`) mediante la torre de visión.
- Razonamiento y generación de código (según especificación del Qwen4 base; sin benchmarks publicados para verificar).
- Decodificación especulativa mediante MTP (`--mtp-drafts 3` en referencia de runtime).
- Soporte de contexto largo, con informes de prefill estables hasta 200k tokens.
- Comportamiento "uncensored" derivado de la LoRA de AtomicChat (menor rechazo a solicitudes sensibles).
- Soporte de cuantización selectiva de componentes (cabezas, MTP, tabla n-gram, torre de visión).
- Ejecución con ExLlamaV3/TensorFold, con opciones de `prompt-cache`, `vision` y `ple_io=mmap`.
– Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede sostener conversaciones multi-turno con ventanas de hasta ~200k tokens, gestionando historiales extensos y adjuntos de imagen sin recortar contexto. La decodificación a 180–770 tok/s según MTP permite respuestas interactivas.
- Análisis de documentos e imágenes en pipelines internos: la torre de visión BF16 (0,89 GB) permite extraer texto o describir capturas y diagramas en aplicaciones de soporte técnico, con el modelo servido vía ExLlamaV3.
- Generación y revisión de código en flujos de CI/CD: el formato EXL3 con `lm_head` a 8 bpw equilibra precisión y memoria; el modelo puede integrarse tras un servidor ExLlamaV3 en GPUs de 32 GB para autocompletado, revisión de PRs o generación de tests.
- Investigación sobre modelos sin filtrado: útil para estudiar comportamiento del modelo con prompts sensibles y comparar la versión "uncensored" frente al Qwen4 base con la misma cuantización.
- Despliegue en hardware AMD/ROCm: la conversión está verificada con `exllamav3 1.7.4` y TensorFold 1.3.8 (HIP) sobre R9700, siendo una opción concreta para entornos sin GPUs NVIDIA.
- Resumen y extracción de información sobre corpus largos: el soporte de prefill a ~12K tok/s hasta 200k tokens permite procesar informes extensos o transcripciones en bloques, con caché de prompt de 4 GiB para reutilizar prefijos.
- Servidores de chat multimodales: combinando `--vision` y `--prompt-cache-gib 4`, puede servir una API de chat texto-imagen con baja latencia de carga (~39 s) y uso de VRAM acotado (~28,1 GiB con `ple_io=mmap`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Datos de rendimiento de inferencia (medidos por el autor en AMD Radeon AI PRO R9700, 32 GB, TensorFold 1.3.8 HIP):

- Carga: ~39 s; VRAM ~28,1 GiB con `ple_io=mmap`.
- Prefill de texto: ~11,5–13,5K tok/s hasta ~100k de contexto; ~12,0K tok/s a 200k.
- Decode: ~180–770 tok/s según aceptación de MTP y contenido.

## Requisitos de hardware

- VRAM estimada: ~28,1 GiB con el set de cuantización completo y `ple_io=mmap`; shards de texto ~22,1 GB, torre de visión 0,89 GB y tabla n-gram BF16 40,96 GB (o Q8 21,76 GB) mapeada por mmap.
- GPU recomendadas: AMD Radeon AI PRO R9700 32 GB (probada por el autor); GPUs NVIDIA de 32 GB o más (A100 40GB, H100 80GB) como destino no verificado; GPUs de 24 GB pueden resultar insuficientes por la tabla n-gram y los shards.
- Cabe en consumer GPU: sí en GPUs de 32 GB (R9700 o equivalentes NVIDIA con suficiente VRAM); en 24 GB probablemente no de forma completa.
- Opciones de despliegue: ExLlamaV3 1.7.4 (referencia), TensorFold 1.3.8 (HIP/ROCm) con política `exl3_int8=on,hc_i8=on,head_screen=on,ple_table=q8`; no es compatible directamente con llama.cpp/Ollama al no estar en GGUF.
- Latencia y throughput: prefill ~11,5–13,5K tok/s y decode ~180–770 tok/s en R9700 según el autor.
- Aviso del autor: en hosts con 30 GiB de RAM, usar `--no_swap` para evitar OOM en host al mover pesos de `lm_head`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| wssdaas/Qwen4-35B-A3B-Uncensored-EXL3 | 35B totales / 3B activos (sin verificar) | ~200k (inferido) | EXL3 4,36 bpw safetensors | Apache-2.0 | Cuantización no oficial con LoRA uncensored fusionada |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos (sin verificar) | no disponible | GGUF (BF16 y cuantizaciones) | Apache-2.0 | Origen del BF16 con LoRA fusionada; multiformato GGUF |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (según nombre) | no disponible | safetensors BF16 original | Apache-2.0 | Base oficial sin LoRA uncensored |
| Otras cuantizaciones EXL3 de Qwen4-35B-A3B (p. ej. receta R9700 jayleaton) | 35B / 3B activos | no disponible | EXL3 | Apache-2.0 | Referencia de layout usada por este repo; sin LoRA uncensored |

## Limitaciones y advertencias

- Conversión no oficial: no cuenta con soporte de Qwen ni de AtomicChat; la calidad numérica puede diferir del BF16 original tras la cuantización a 4,36 bpw.
- La LoRA "uncensored" reduce los rechazos del modelo base, lo que implica mayor riesgo de generar contenido sensible, agresivo o inapropiado sin salvaguardas; no recomendado para usuarios finales sin moderación adicional.
- Riesgo de alucinación propio de modelos de 35B MoE; no hay benchmarks publicados para verificar su precisión en razonamiento o matemáticas.
- La tabla de n-gramas en BF16 ocupa 40,96 GB y fuerza el uso de mmap o disco; sin ella el comportamiento será distinto al esperado. La Q8 opcional (21,76 GB) ahorra espacio pero introduce una posible pérdida de calidad adicional.
- El repo total (85,9 GB) exige bastante espacio en disco, y un host de solo 30 GiB de RAM puede sufrir OOM si no se configura `--no_swap`.
- Sin datos de idiomas soportados publicados; el comportamiento multilingüe hereda lo que ofrezca el Qwen4 base, no verificable aquí.
- Recuento de parámetros y activos marcado como sin verificar por la plataforma; no inferir tamaño de pesos ni VRAM de forma independiente.
- Licencia Apache-2.0 habilita uso comercial, pero el uso debe cumplir las condiciones de redistribución de la licencia (incluir aviso y licencia).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wssdaas/Qwen4-35B-A3B-Uncensored-EXL3
- Modelo base GGUF de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Carpeta BF16 usada como fuente: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería de inferencia: ExLlamaV3 (`exllamav3 1.7.4`) y TensorFold 1.3.8 (HIP/ROCm); no se proporcionan enlaces directos en la card.
