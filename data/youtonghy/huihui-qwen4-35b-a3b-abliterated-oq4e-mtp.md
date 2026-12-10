# youtonghy/Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp es una conversión cuantizada en formato MLX `oQ4e` (mixed-precision data-driven) del modelo `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated`, que a su vez es una versión "abliterated" (con los rechazos de seguridad reducidos mediante abliteration sobre las capas 3 a 31) del modelo multimodal `Qwen/Qwen4-35B-A3B`. El autor de esta conversión es youtonghy, y el trabajo de cuantización se ha realizado con la herramienta oMLX v0.8.6rc1, orientada a inferencia en Apple Silicon.

El modelo base es un MoE disperso híbrido multimodal de tipo `Qwen4MoeForConditionalGeneration`, con 40 capas de decodificador (30 de atención lineal y 10 de atención completa con indexador disperso QSA), 256 expertos enrutados con top-8 activos más un experto compartido, hyper-connections de 4 flujos, una tabla de embeddings PLE N-gram de vocabulario de 10M en la capa 2, una torre de visión de 27 capas, una cabeza MTP nativa de una capa y una longitud de contexto de 1M tokens. La conversión preserva la torre de visión en BF16 y la cabeza MTP para decodificación especulativa.

La relevancia de esta ficha es doble: por un lado, ilustra el estado del arte en cuantización mixta para Apple Silicon (asignación de bits por sensibilidad, calibración imatrix en streaming, refinado Hessiano); por otro, documenta un modelo sin filtros de seguridad, lo que exige advertencias claras para uso en producción. El repo ocupa 35,2 GB y declara 56.823.261.843 parámetros totales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso híbrido multimodal (atención lineal + atención completa con indexador QSA), con cabeza MTP y torre de visión |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | 35B-A3B segun nomenclatura del modelo base (top-8 de 256 expertos enrutados); no se detalla el desglose exacto de activos en la informacion disponible |
| Longitud de contexto | 1M tokens (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | oQ4e mixed-precision: affine 8-bit (grupo 64 y 128), affine 6-bit (lm_head), affine 4-bit (expertos MoE enrutados), affine 4-bit grupo 32 para tabla N-gram PLE; vision tower y normas en BF16; 4.934 bits/peso sin tabla N-gram, 4.958 bits/peso global |
| Idiomas soportados | no disponible (la model card no detalla lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE dispersa híbrida con 40 capas de decodificador: 30 capas de atención lineal y 10 de atención completa con un indexador disperso QSA. Cada capa MoE contiene 256 expertos enrutados (top-8 activos) más un experto compartido, con hyper-connections de 4 flujos. Incluye una tabla de embeddings PLE N-gram de vocabulario de 10M repartida en 128 shards en la capa 2, una torre de visión de 27 capas y una cabeza MTP nativa de una capa para decodificación especulativa. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset del modelo base en la información proporcionada.

La conversión a oQ4e se realizó con oMLX v0.8.6rc1 mediante `quantize_oq_streaming`, calibrando cada capa del decodificador directamente desde el checkpoint BF16 original con PLE respaldado por mmap. La calibración usó el corpus `oqe_code_multilingual` (seq_length 512, micro_batch_size 4), escalada adaptativamente a 1.024 muestras en 8 rondas, alcanzando una cobertura del 99,96% de expertos enrutados (31.476 de 31.488 activos en 123 módulos SwitchLinear). Se recogieron y aplicaron 785 entradas imatrix, se midió la sensibilidad QDQ de las 40 capas y se refinaron 722 tensores con Hessian code refinement (240 muestras × 512 tokens), reduciendo el error de cuantización Hessiano un 8,7%. La cabeza MTP se preserva para decodificación especulativa y la torre de visión se mantiene sin cuantizar en BF16 (0,832 GiB).

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1M tokens.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`, torre de visión de 27 capas preservada en BF16).
- Razonamiento y matemáticas (capacidades heredadas del modelo base Qwen4, sin benchmarks publicados en esta ficha).
- Generación de código, con calibración específica sobre corpus `oqe_code_multilingual`.
- Decodificación especulativa nativa mediante la cabeza MTP de una capa preservada.
- Capacidades multilingües: no disponible el detalle en la model card.
- Modelo "abliterated": los rechazos de seguridad están reducidos, por lo que puede generar contenido sin filtrar.
- Soporte de tool calling y function calling: no confirmado en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX oQ4e está diseñado para ejecutarse en Macs con chip Apple Silicon mediante oMLX, con la tabla N-gram PLE de 11,9 GiB offloadeada a SSD por mmap para no consumir RAM residente.
- Asistentes conversacionales de contexto largo: la ventana de 1M tokens permite mantener conversaciones o documentos extensos en memoria sin truncamiento agresivo.
- Análisis de documentos e imágenes: al conservar la torre de visión en BF16, puede procesar capturas, diagramas o páginas escaneadas junto con texto en un mismo prompt.
- Generación de código asistida: la calibración sobre corpus multilingüe de código sugiere buen comportamiento en tareas de programación, integrable en editores o pipelines locales.
- Investigación sobre cuantización: el repo documenta de forma reproducible el pipeline `quantize_oq_streaming`, útil como referencia para estudiar asignación de bits por sensibilidad y refinado Hessiano.
- Experimentación con decodificación especulativa: la cabeza MTP preservada permite medir aceleraciones de decodificación en entornos MLX.
- Pruebas de robustez y red-teaming: al ser un modelo abliterated, sirve para evaluar comportamientos sin filtros en entornos controlados de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 35,2 GB en disco; en ejecución, la tabla N-gram PLE (11,921 GiB) puede offloadearse a SSD vía mmap, reduciendo la RAM residente necesaria.
- Hardware objetivo: Apple Silicon (tags `apple-silicon`, `mlx`); no está pensado para GPU NVIDIA.
- GPU consumer: no aplica en el sentido habitual; requiere un Mac con memoria unificada suficiente (orientativamente 24-32 GB o más, aunque el dato exacto no está disponible).
- Despliegue: oMLX v0.8.6rc1 o superior (runtime nativo para `qwen4_moe` con soporte MTP y mmap PLE). No compatible directamente con vLLM, llama.cpp, Ollama o TGI al ser formato MLX.
- Latencia y throughput: no disponibles; la decodificación especulativa vía MTP está pensada para acelerar la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp | 56,8B totales (35B-A3B) | 1M | oQ4e mixed-precision (MLX) | apache-2.0 | Hugging Face, runtime oMLX |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B-A3B | 1M | BF16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B-A3B | 1M | BF16 y otras | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: los rechazos de seguridad están reducidos (capas 3 a 31), por lo que puede producir contenido sin filtrar o sensible; requiere moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la ausencia de filtros de seguridad.
- Cuantización agresiva en expertos MoE (4-bit) y en la tabla N-gram PLE: puede degradar ligeramente la calidad frente al checkpoint BF16 original.
- Formato MLX exclusivo: no es desplegable en stacks estándar de GPU (vLLM, TGI, llama.cpp) sin reconversión.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado más allá de lo que herede del modelo base.
- El offload de la tabla PLE a SSD puede introducir latencia adicional en el primer acceso.
- Uso comercial permitido por licencia apache-2.0, pero la responsabilidad sobre el contenido generado recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/youtonghy/Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
