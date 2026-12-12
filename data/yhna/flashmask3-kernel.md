# yhna/flashmask3-kernel

## Resumen

FlashMask-3 es un kernel de atención optimizado para GPUs Hopper (H100/H800), empaquetado para la librería `kernels` de Hugging Face. No se trata de un modelo de lenguaje, sino de un componente de infraestructura: implementa la atención FlashMask-3 descrita en el paper homónimo presentado en NeurIPS 2026 (arXiv:2610.17901), derivado del repositorio PaddlePaddle/flash-attention. Su función es aplicar máscaras de atención estructuradas por columnas (column-wise) de forma eficiente, lo que permite manejar documentos empaquetados, atención causal con longitudes variables y otros patrones de enmascaramiento sin recurrir a máscaras densas.

El paquete incluye el código host de PyTorch y el kernel CUDA compilado para una única configuración: SM90, dimensión de cabeza 128, bfloat16, en modo forward y backward. Las rutas de split-KV, paged KV, softcap, PackGQA, FP16 y FP8 están desactivadas en tiempo de compilación, replicando la configuración por defecto de PaddlePaddle 3.4.0 (que distribuye el kernel como `libflashmaskv2.so`).

Es relevante para desarrolladores que entrenan o sirven modelos con atención de contexto largo y necesitan enmascaramiento flexible (por ejemplo, empaquetado de documentos con fronteras por muestra) sin penalización de memoria ni de cómputo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB según los metadatos, aunque el contenido incluye binarios y código fuente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kernel de atención CUDA (FlashMask-3) para GPUs Hopper SM90 |
| Parámetros totales | no disponible (no es un modelo de parámetros) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible como límite fijo; probado con secuencias de 1K, 4K, 8K y 32K tokens |
| Tipos de cuantización | no aplica; soporta bfloat16 (FP16 y FP8 compilados fuera) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | no aplica; se distribuye como código fuente y binario compilado para `torch214-cu130-x86_64-linux` |

## Arquitectura y entrenamiento

El kernel implementa atención FlashMask-3 con máscara column-wise definida mediante `startend_row_indices`, un tensor int32 de forma `[batch, 1 o heads, seq_k, n]`. El parámetro `n` determina el tipo de máscara: 1 para LTS (lower-triangular start, causal), 2 para LTS/LTE en modo causal o LTS/UTE en modo no causal, y 4 para LTS/LTE/UTS/UTE. Las filas dentro de los intervalos [LTS, LTE) y [UTS, UTE) de cada columna de clave quedan enmascaradas, lo que permite expresar fronteras de documentos y patrones de atención estructurados de forma compacta.

La compilación se limita a SM90 con head dim 128 y bfloat16, en forward y backward. El paquete se genera con `kernel-builder` a partir de los ficheros upstream vendorizados en `third_party/flash-attention/`; `kernel/sync_from_vendor.py` regenera `flashmask3_cuda/` y el binding de Torch, y `--check` verifica su integridad. No hay datos de entrenamiento porque no es un modelo entrenado. La procedencia del binario `torch214-cu130-x86_64-linux` registra el commit `42e8a71` con `dirty: true`; antes de la release se reescribió el historial para eliminar el harness de benchmarks de los autores (sin licencia), pasando a `8aa49f0`, con árboles idénticos en `kernel/` y `third_party/flash-attention/`.

## Capacidades

- Atención con máscara column-wise flexible (LTS, LTE, UTS, UTE) mediante `startend_row_indices`.
- Soporte de empaquetado de documentos: cada documento puede tener su propia longitud y las claves posteriores al final del documento quedan ocultas para las filas correspondientes.
- Forward y backward en bfloat16 sobre SM90.
- Integración con la librería `kernels` de Hugging Face vía `get_local_kernel`.
- Verificación numérica frente a una referencia en fp32 de PyTorch en seis máscaras a 1K y 4K tokens.
- Benchmarks incluidos para tres máscaras a 8K y 32K tokens.
- No soporta (compilado fuera): split-KV, paged KV, softcap, PackGQA, FP16, FP8.
- No es un modelo generativo: no hay tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Entrenamiento de modelos con empaquetado de documentos: el kernel permite concatenar varias muestras en una sola secuencia y aplicar la máscara correcta por documento con `startend_row_indices`, evitando el coste de máscaras densas de tamaño S×S.
- Fine-tuning de modelos de contexto largo en H100/H800: al estar compilado para SM90 con head dim 128 y bf16, encaja directamente en stacks de entrenamiento que ya usan FlashAttention en esa configuración.
- Serving de atención con longitudes variables: la máscara column-wise permite gestionar batches con secuencias de distinta longitud sin relleno adicional en el patrón de atención.
- Reproducción de resultados de investigación: el paquete acompaña al repositorio de reproducción del paper (NeurIPS 2026), lo que facilita verificar las mediciones del artículo en hardware Hopper.
- Integración en pipelines de Hugging Face: al instalarse con `kernels.get_local_kernel`, se puede sustituir la atención estándar en scripts de PyTorch existentes sin recompilar.
- Validación de kernels personalizados: los tests incluidos (`tests/test_flashmask3.py`) sirven como plantilla para verificar numéricamente un kernel de atención frente a una referencia en fp32 antes de desplegarlo.
- Benchmarking de atención en 8K y 32K tokens: `benchmarks/benchmark.py` permite medir latencia de tres patrones de máscara en H100, útil para dimensionar infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los tests y benchmarks pasan en una H100 (`logs/h100/kernel_test.log`), pero no se proporcionan cifras de latencia, throughput ni comparaciones numéricas.

## Requisitos de hardware

- GPU: exclusivamente SM90, es decir, NVIDIA H100 o H800. No hay soporte para A100 (SM80), RTX 4090 (SM89) ni otras arquitecturas.
- VRAM: no disponible; depende del tamaño de las secuencias y del batch, no del kernel en sí.
- Configuración fija: head dim 128, bfloat16, forward y backward.
- Cabe en GPU consumer: no, requiere Hopper.
- Despliegue: se usa como kernel dentro de PyTorch mediante la librería `kernels` de Hugging Face (`get_local_kernel`). No aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo.
- Latencia y throughput: no disponibles; los benchmarks del repositorio miden tres máscaras a 8K y 32K tokens en H100, pero no se publican cifras en la información proporcionada.
- Entorno de compilación registrado: `torch214-cu130-x86_64-linux`.

## Comparativa con modelos similares

| Kernel | Arquitectura objetivo | Head dim | Precisión | Máscara column-wise | Licencia |
|---|---|---|---|---|---|
| FlashMask-3 (este paquete) | SM90 (H100/H800) | 128 | bf16 | Sí (LTS, LTE, UTS, UTE) | Apache-2.0 |
| FlashAttention-2 (referencia upstream) | Ampere, Hopper, Ada | variable | fp16, bf16 | No (máscara causal estándar) | BSD-3-Clause |
| FlashAttention-3 | Hopper | variable | fp16, bf16, fp8 | No (causal estándar) | BSD-3-Clause |

La comparación con FlashAttention-2 y FlashAttention-3 se basa en el conocimiento general de esos proyectos; la información proporcionada no incluye una comparativa oficial. La ventaja diferencial de FlashMask-3 es el enmascaramiento column-wise compacto, que FlashAttention no ofrece de forma nativa.

## Limitaciones y advertencias

- Solo funciona en SM90 (H100/H800); no hay binarios para otras arquitecturas.
- Solo head dim 128, bfloat16 y forward/backward; FP16, FP8, split-KV, paged KV, softcap y PackGQA están compilados fuera.
- El repositorio muestra 0 descargas y 0 likes, y el tamaño reportado es 0.0 GB, lo que puede indicar metadatos incompletos o un paquete poco validado por la comunidad.
- El binario registra el commit `42e8a71` con `dirty: true`; el historial se reescribió a `8aa49f0` antes de la release, lo que exige confiar en la equivalencia declarada de los árboles.
- El harness de benchmarks original de los autores se eliminó por no tener licencia, de modo que la reproducibilidad de las cifras del paper depende del repositorio externo de reproducción.
- No es un modelo: no tiene sesgos lingüísticos, riesgo de alucinación ni capacidades multilingües que evaluar. Los riesgos son de corrección numérica e integración, no de contenido generado.
- La licencia Apache-2.0 permite uso comercial, pero se hereda de los autores de FlashAttention y PaddlePaddle; conviene revisar los avisos de copyright upstream.
- No hay garantía de soporte para versiones de PyTorch distintas de la registrada (`torch214-cu130`).

## Enlaces

- Hugging Face: https://huggingface.co/yhna/flashmask3-kernel
- Paper: https://arxiv.org/abs/2610.17901
- Repositorio de reproducción: https://github.com/yhna940/neurips26-flashmask3-2610.17901
- Librería `kernels` de Hugging Face: https://github.com/huggingface/kernels
- Upstream PaddlePaddle/flash-attention: no disponible como enlace directo en la información proporcionada (se cita el commit `1f3e4bb`, directorio `csrc/flashmask_v2`)
