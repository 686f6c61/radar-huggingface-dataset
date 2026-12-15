# wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix es una conversión comunitaria del checkpoint NVFP4 de NVIDIA para el modelo Qwen4-35B-A3B, empaquetada para el motor de inferencia Infernix (C++/CUDA) del mismo autor (wallawalla47). El modelo base es un transformer MoE de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, en versión multimodal (image-text-to-text) y con cuantización NVFP4 de NVIDIA Model Optimizer publicada el 14 de diciembre de 2026.

La conversión mantiene los expertos enrutados NVFP4 de NVIDIA bit-exactos y comprime a 8 bits las proyecciones densas que el checkpoint original guarda en BF16, de ahí el nombre "Dense8". El artefacto resultante ocupa 24,0 GB e incluye en un único archivo el modelo de texto, el drafter MTP de Qwen, el drafter DFlash2 de RadixArk, la torre de visión, una cabeza de propuesta para `--lm-head-draft` y copias de 2 bits de las cabezas. La tabla PLE de n-gramas (160.003.584 filas) se distribuye como volumen separado y no está en este repositorio.

Su relevancia práctica es que permite ejecutar un MoE multimodal de 35B con todos los expertos enrutados residentes en VRAM en una única RTX 5090 (32 GB, arquitectura Blackwell), con decodificación especulativa mediante MTP y DFlash2. Según el autor, alcanza 340 tok/s en decodificación plana frente a los 235 tok/s de la variante bit-exacta, a cambio de un incremento de divergencia KL de +1,9 % en prompts y +2,5 % en decode respecto al modelo oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con MTP y PLE (per-layer embeddings con tabla n-grama) |
| Parametros totales | 35B (Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (bit-exacto de NVIDIA), 8 bits en proyecciones densas (Dense8), 2 bits en cabezas, FP8 en tabla n-grama |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix); `config.json` incluido solo para el conteo de descargas del Hub |
| Tamano del repositorio | 24,0 GB (artefacto de 24.018.005.248 bytes) |
| Modelo base | nvidia/Qwen4-35B-NVFP4 (relación: quantized) |
| Libreria / motor | infernix |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B parámetros totales y unos 3B activos por token, en variante multimodal con torre de visión. Incorpora dos mecanismos destacables: MTP (multi-token prediction) para decodificación especulativa nativa y PLE (per-layer embeddings) que leen una tabla n-grama de 160.003.584 filas, almacenada en FP8 con una escala única de 0,005126953125 compartida por sus 128 shards. La tabla no es entrenada en este artefacto: el autor verificó que coincide byte a byte con la tabla FP8 de RadixArk y con la tabla BF16 de Qwen cuantizada por tensor.

Sobre el entrenamiento original de Qwen no se proporciona información en la model card (número de tokens, composición del dataset, RLHF/DPO: no disponible). Lo que sí se documenta es el proceso de cuantización y empaquetado: NVIDIA aplicó su Model Optimizer para producir el checkpoint NVFP4 (publicado el 14-12-2026), y wallawalla47 lo repackeó para Infernix manteniendo los expertos NVFP4 bit-exactos, comprimiendo las proyecciones densas BF16 a 8 bits y añadiendo los drafters (MTP de Qwen y DFlash2 de RadixArk) y una cabeza de propuesta para `--lm-head-draft` en un solo archivo. La conversión se validó contra el commit `755e91aa7` de Infernix `main` (15-12-2026).

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprensión de imágenes: la torre de visión está incluida en el artefacto.
- Razonamiento y matemáticas: capacidades esperables de la familia Qwen4, aunque no se documentan resultados concretos en la información disponible.
- Generación de código: no documentada explícitamente en la model card.
- Decodificación especulativa integrada mediante drafter MTP de Qwen y drafter DFlash2 de RadixArk, con soporte de `--lm-head-draft` para cabeza de propuesta.
- Ejecución con todos los expertos enrutados residentes en VRAM en una sola GPU Blackwell (RTX 5090, 32 GB).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en una RTX 5090: el artefacto está diseñado para ejecutar el modelo completo (texto, visión, drafters) en 32 GB de VRAM con todos los expertos residentes, lo que permite asistentes visuales en estación de trabajo sin servidor dedicado.
- Asistente conversacional con imágenes: al ser un pipeline image-text-to-text con torre de visión incluida, puede gestionar diálogos multi-turno donde el usuario adjunta capturas, diagramas o documentos escaneados.
- Servicio de chat de baja latencia con decodificación especulativa: los 340 tok/s en decode plano (frente a 235 tok/s de la variante bit-exacta) lo hacen adecuado para aplicaciones interactivas donde la latencia percibida es crítica.
- Prototipado de pipelines MoE en Blackwell: útil para investigadores que quieran medir el efecto de NVFP4 frente a FP8 o BF16 en calidad (KL) y velocidad sobre hardware consumer de última generación.
- Evaluación comparativa de cuantizaciones: el repositorio documenta métricas de divergencia KL (+1,9 % en prompts, +2,5 % en decode) frente al modelo oficial, lo que permite usar el artefacto como referencia en estudios de cuantización.
- Despliegue con volumen n-grama en NVMe: la separación de la tabla PLE en un volumen externo (`--ngram-volume`, `--ngram-residency`) permite montar el modelo en equipos con RAM limitada manteniendo la tabla en disco NVMe.
- Experimentación con drafters especulativos: al incluir MTP y DFlash2 en el mismo archivo, sirve para comparar tasas de aceptación de drafts por prompt en distintos dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento documentados son internos del autor:

| Metrica | Valor |
|---|---|
| Velocidad decode plano (este artefacto) | 340 tok/s |
| Velocidad decode plano (variante bit-exacta) | 235 tok/s |
| Divergencia KL vs. modelo oficial Qwen (prompts) | +1,9 % |
| Divergencia KL vs. modelo oficial Qwen (decode) | +2,5 % |
| Tamano del artefacto | 24,0 GB |
| Tamano de la variante bit-exacta | 26,0 GB (2,0 GB mayor) |

## Requisitos de hardware

- VRAM: el artefacto de 24,0 GB está pensado para caber íntegro en una RTX 5090 de 32 GB, con todos los expertos enrutados residentes en VRAM. La tabla n-grama (20,48 GB en FP8) se lee desde un volumen externo en NVMe y puede mantenerse en RAM si cabe (`--ngram-residency`).
- GPU recomendadas: RTX 5090 (32 GB, Blackwell) es el objetivo declarado; el motor requiere kernels CUDA para NVFP4, por lo que se espera soporte en GPUs Blackwell (serie RTX 50 y datacenter B100/B200). No se documenta compatibilidad con Ampere o Ada.
- Cabe en consumer GPU: sí, en RTX 5090. No hay datos para RTX 4090 (24 GB), donde el artefacto de 24,0 GB más overhead de ejecución no dejaría margen.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA, repositorio github.com/Wallawalla47/Infernix). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI; el formato `.infernix` es propietario.
- Latencia y throughput: 340 tok/s en decode plano según el autor; no se proporcionan cifras de latencia ni de throughput con drafting activo.
- Almacenamiento: se recomienda directorio NVMe para el artefacto y el volumen n-grama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix (este) | 35B totales / ~3B activos | no disponible | NVFP4 expertos + 8 bits densas | Apache 2.0 | Infernix | 24,0 GB, 340 tok/s, KL +1,9 %/+2,5 % |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix (bit-exacto) | 35B / ~3B | no disponible | NVFP4 bit-exacto en todo el modelo | Apache 2.0 | Infernix | 26,0 GB, 235 tok/s |
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix (RadixArk) | 35B / ~3B | no disponible | NVFP4 expertos RadixArk + 8 bits densas | Apache 2.0 | Infernix | Misma receta, expertos calibrados por RadixArk |
| Qwen4-35B-A3B-FP8-Infernix | 35B / ~3B | no disponible | FP8 oficial de Qwen | Apache 2.0 | Infernix | Expertos en RAM, más lento |
| nvidia/Qwen4-35B-NVFP4 (base) | 35B / ~3B | no disponible | NVFP4 (Model Optimizer) | Apache 2.0 | no disponible | Checkpoint original de NVIDIA |

## Limitaciones y advertencias

- El propio autor advierte que el artefacto, la receta de conversión, el motor y la mayor parte de la model card se generaron con IA (principalmente Claude Opus 5.5) y que es trabajo de aficionado, probablemente incompleto o no del todo exacto.
- La cuantización Dense8 introduce divergencia respecto al modelo oficial de Qwen: KL +1,9 % en prompts y +2,5 % en decode. Para tareas sensibles a la precisión numérica conviene evaluar la variante bit-exacta.
- Los expertos NVFP4 de NVIDIA están ligeramente más lejos del modelo oficial que los de RadixArk; la velocidad con drafting depende de la tasa de aceptación de drafts por prompt.
- El formato `.infernix` solo lo lee el motor Infernix; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- La tabla PLE de n-gramas no está en el repositorio: el artefacto está ligado al volumen `Qwen4-35B-A3B-NVFP4-Infernix.ngram` (20,48 GB) y requiere un volumen externo montado en NVMe.
- Requiere GPU Blackwell con kernels NVFP4; no hay soporte documentado para GPUs anteriores.
- No se especifican idiomas soportados, longitud de contexto, sesgos conocidos ni riesgos de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el motor pueden tener sus propias condiciones; se recomienda revisar `LICENSE` y `NOTICE` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Variante bit-exacta: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix
- Variante Dense8 con expertos RadixArk: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Variante FP8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
