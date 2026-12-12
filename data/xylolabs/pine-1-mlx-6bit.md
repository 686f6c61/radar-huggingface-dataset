# Xylolabs/Pine-1-MLX-6bit

## Resumen

Pine-1-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo multimodal Pine-1, desarrollado por Xylolabs. Pine-1 es un modelo de mezcla de expertos (MoE) de aproximadamente 35B parámetros con 3B activos por token, afinado a partir de Qwen4-35B-A3B para razonamiento, código y uso de herramientas en coreano e inglés. Esta versión MLX está pensada específicamente para ejecutarse en Apple Silicon con memoria unificada de 64 GB o más.

La relevancia de esta ficha radica en que combina varias técnicas de compresión y aceleración en un único checkpoint: cuantización selectiva con Full-Hessian OBS, un codificador de visión conservado en BF16 sin pérdida, tablas n-gram PLE de capa 2 y un drafter MTP nativo para decodificación especulativa. El resultado es un paquete de 47,98 GB que mantiene una divergencia KL muy baja frente a la referencia BF16, con un 93,7 % de acuerdo top-1 en WikiText-2.

El modelo base declara licencia Apache 2.0 y está orientado a inferencia local en Macs, no a despliegues en GPU NVIDIA. Esta ficha documenta exclusivamente la variante cuantizada MLX-6bit, cuyos datos técnicos proceden de la model card y de los metadatos del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (Gated DeltaNet + atención dispersa) + codificador de visión + MTP nativo |
| Parámetros totales | 56.823.261.843 (según safetensors); el modelo base declara 35B + 20B de embedding n-gram |
| Parámetros activos | 3B por token (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits afín (group_size=64) en expertos y tablas PLE; 8 bits (group_size=64) en atención densa, DeltaNet, expertos compartidos, embeddings y lm_head; BF16/FP32 exacto en tensores de control y torre de visión |
| Idiomas soportados | coreano e inglés (según el modelo base); no disponible para otras lenguas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX afín); incluye `model-vision.safetensors`, `model-mtp.safetensors` y shards PLE `shards.0..127` |

## Arquitectura y entrenamiento

Pine-1 emplea una arquitectura híbrida MoE con 40 capas, combinando bloques Gated DeltaNet (atención lineal con estado recurrente) y atención dispersa en una proporción de 3 a 1, más un codificador de visión y un cabezal MTP (multi-token prediction) nativo. El modelo base parte de Qwen4-35B-A3B y se afina para razonamiento, código y uso de herramientas en coreano e inglés. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La variante MLX-6bit aplica una cuantización selectiva: los expertos enrutados (`switch_mlp`) y las tablas n-gram PLE de capa 2 se cuantizan a 6 bits con OBS Full-Hessian de dos pasadas y refit Gauss-Seidel de dos barridos; la atención densa, Gated DeltaNet, expertos compartidos, proyecciones PLE, `embed_tokens` y `lm_head` se mantienen a 8 bits; y los tensores ultra-sensibles (`hyper_connection`, `in_proj_a`/`in_proj_b`, indexador QSA, router MoE, `conv1d` y normas) junto con los 333 tensores de la torre de visión permanecen en BF16/FP32 exacto. El paquete incluye además un drafter MTP de 31 tensores en formato `oMLX` de 8 bits para decodificación especulativa.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Generación y comprensión de código, con soporte declarado para uso de herramientas.
- Capacidades multimodales de visión gracias a la torre de visión conservada en BF16.
- Razonamiento multi-paso y uso de agentes (tool calling / function calling) según el modelo base.
- Decodificación especulativa mediante el drafter MTP nativo incluido en el paquete.
- Soporte de offload SSD de las tablas PLE en Macs con memoria unificada limitada.
- Capacidades multilingües limitadas a coreano e inglés según la model card del modelo base.

## Casos de uso

- Asistente de código local en Mac: el modelo puede integrarse en editores o terminales mediante `mlx-lm`, aprovechando sus 3B parámetros activos para mantener latencia baja en un equipo de sobremesa Apple Silicon con 64 GB o más.
- Análisis de documentos e imágenes en local: la torre de visión en BF16 permite describir capturas, diagramas o páginas escaneadas sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Automatización de agentes con tool calling: el soporte de function calling del modelo base permite orquestar llamadas a APIs y flujos multi-paso en pipelines internos.
- Generación asistida de código en CI/CD: puede emplearse para revisiones automáticas, generación de tests o explicación de diffs, ejecutándose en un runner Mac con memoria unificada suficiente.
- Prototipado de investigación en MLX: sirve como banco de pruebas para experimentar con cuantización selectiva, decodificación especulativa MTP y offload PLE sin necesidad de GPU dedicada.
- Atención al cliente bilingüe coreano-inglés: el modelo base está afinado para ambos idiomas, lo que permite desplegar un chatbot local con contexto conversacional en esos mercados.
- Evaluación de técnicas de cuantización: los datos de KL y top-1 publicados permiten comparar el impacto de distintas estrategias de compresión en un MoE multimodal real.

## Benchmarks y rendimiento

Los datos publicados corresponden a métricas de fidelidad de cuantización frente a la referencia BF16 completa, medidas en `mlx-lm` sobre fragmentos de 512 tokens (WikiText-2 con 80 fragmentos, plantilla de chat con 40 y prosa/código reservado con 40).

| Variante | Tamaño | WikiText-2 KL | top-1 | Chat KL | Reservado KL | top-1 | Chequeo 7-Q |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 61,15 GB | 0,021141 | 93,76 % | 0,027666 | 0,020919 | 94,16 % | 7/7 |
| MLX-6bit | 47,98 GB | 0,022703 | 93,70 % | 0,027909 | 0,022130 | 94,10 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 47,98 GB de safetensors; se recomienda un Mac con 64 GB o más de memoria unificada para el checkpoint de 6 bits.
- Para el checkpoint de 8 bits (61,15 GB) se recomienda un Mac con 96 GB o más.
- GPU recomendadas: Apple Silicon (series M con memoria unificada); no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo Apple Silicon de gama alta; no aplica a RTX 4090 ni A100 por el formato MLX.
- Opciones de despliegue: `mlx-lm` (>= 0.32.3 con soporte Qwen4) para texto; `oMLX` (>= 0.8.6rc1) para visión multimodal, offload SSD de PLE y decodificación especulativa MTP.
- Activación de MTP: `mtp_enabled = true` en los ajustes de `oMLX`; activar `qwen4_ple_ssd_offload` cuando el checkpoint supere el 70 % de la memoria unificada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pine-1-MLX-6bit | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Pine-1-MLX-8bit | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo base está afinado para coreano e inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de fiabilidad.
- La cuantización introduce una divergencia medible (KL de 0,0227 en WikiText-2) respecto a la referencia BF16; para aplicaciones sensibles puede ser preferible el checkpoint de 8 bits.
- El checkpoint está en formato MLX y depende de `mlx-lm` u `oMLX`; no es directamente portable a vLLM, llama.cpp ni TGI.
- El offload SSD de PLE es necesario en Macs donde el checkpoint supera el 70 % de la memoria unificada, lo que puede aumentar la latencia.
- No se detallan sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El repositorio no registra descargas ni interacciones, por lo que no hay validación comunitaria del comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1
- Variante 8 bits: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Modelo Qwen4 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página de Xylolabs: https://xylolabs.com/en/
- Organización en Hugging Face: https://huggingface.co/Xylolabs
- GitHub de Xylolabs: https://github.com/XylolabsInc
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
