# thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3 es una cuantización EXL3 de 1,55 bpw (más 1,50 bpw para el módulo DSpark y visión en BF16) del modelo base DeepSeek-V4.1-Flash-1214, publicada por el usuario thundron. Su objetivo es empaquetar un modelo MoE de 763.000 millones de parámetros totales en un único NVIDIA DGX Spark de 128 GB de memoria unificada, manteniendo el pool KV MLA de 1M de tokens en 5 bits mediante TensorFold.

El modelo hereda la arquitectura lopped-transformer con profundidad recurrente (Boundary-20 Looping, T=2/3), decodificación especulativa DSpark, tablas Engram externas en FP8 y capacidad multimodal image-text-to-text. La variante "Megazord" añade un adaptador de destilación Swift-T1 (LoRAs densas en capas L24-L37 plegadas a EXL3 de 5 bits) y un phase_latch armónico adaptativo, todo ello sin modificar los 384 expertos enrutados ni las capas L38-L39 congeladas para DSpark.

Es relevante porque demuestra que un modelo de razonamiento y agentic coding de escala fronteriza puede servirse en hardware de escritorio profesional (DGX Spark) con cuantización extrema, licencia MIT y soporte multilingüe en inglés, chino, ruso, italiano y francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped-transformer de profundidad recurrente (Boundary-20 Looping, T=2/3), atención MLA y decodificación especulativa DSpark |
| Parametros totales | 763b (según tag del autor; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (pool KV MLA compartido en 5 bits vía TensorFold) |
| Tipos de cuantizacion | EXL3 1.55 bpw (expertos enrutados), 1.50 bpw (DSpark), 5-bit EXL3 mul1 (LoRAs densas plegadas), BF16 (visión) |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | MIT |
| Formato de pesos | safetensors (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura MoE con looped-transformer de profundidad recurrente, donde un bloque de capas se ejecuta repetidamente (T=2/3) bajo un esquema Boundary-20 Looping. Incluye atención MLA con pool KV compartido de 1M de tokens comprimido a 5 bits mediante TensorFold, tablas Engram externas en FP8 (shards 47 y 48 descargables por separado) y un módulo DSpark de decodificación especulativa a 1,50 bpw.

Sobre esa base, esta cuantización aplica dos técnicas propias: (1) destilación concisa Swift-T1, que pliega LoRAs densas de las capas L24-L37 en `dense-24..37.safetensors` con escala de salida activada (coseno verificado > 0,998), dejando L38-L39 congeladas para no degradar DSpark; y (2) un adaptador `looped_swift_adapter/` con configuración `phase_latch_config.json` para profundidad armónica adaptativa. Los 384 expertos enrutados (106,02 GiB), DSpark y la visión BF16 permanecen bit a bit idénticos al paquete calibrado de Mia-AiLab. La variante es "Clean" (ABLITERATION_STRENGTH = 0.0), sin ablación de seguridad.

## Capacidades

- Generación de texto, razonamiento multi-paso y modo thinking (etiquetas think).
- Programación y agentic coding con soporte de tool calling / function calling.
- Capacidad multimodal image-text-to-text con torre de visión en BF16.
- Razonamiento de largo alcance gracias al contexto de 1M tokens con KV en 5 bits.
- Decodificación especulativa DSpark para reducir latencia en generación autoregresiva.
- Soporte multilingüe en inglés, chino, ruso, italiano y francés.
- Conversación multi-turno y agentes con planificación iterativa.
- Compatible con el camino de servicio looped de TensorFold (T=1/2/3).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite arrastrar historiales largos e información de cuenta sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests y corrección de errores sobre repositorios extensos.
- Agentes autónomos de investigación: el modo thinking y el razonamiento multi-paso permiten descomponer tareas complejas en subtareas con llamadas a herramientas.
- Análisis de documentos e imágenes: la torre de visión BF16 permite extraer información de capturas, diagramas o PDFs renderizados junto con texto largo.
- Asistente de programación local en DGX Spark: al caber en 128 GB, se puede servir en una estación de trabajo sin depender de la nube, útil para entornos con requisitos de privacidad.
- Traducción y atención multilingüe: cubre inglés, chino, ruso, italiano y francés en un único modelo, adecuado para soporte internacional.
- Evaluación de razonamiento matemático y lógico: el contexto largo y el modo thinking permiten cadenas de demostración extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 108,5 GiB residentes en el DGX Spark (128 GB de memoria unificada), más 1M de tokens de KV en 5 bits vía TensorFold y 0 MiB en reposo para la torre de visión.
- GPU recomendadas: NVIDIA DGX Spark (128 GB) es el objetivo declarado; no está pensado para GPUs consumer de 24-48 GB por el tamaño del paquete.
- No cabe en GPUs consumer habituales (RTX 4090, 3090, etc.) en esta cuantización EXL3 de un solo nodo.
- Opciones de despliegue: ExLlamaV3 con la receta TensorFold de MiaAI-Lab; existen variantes GGUF para llama.cpp / Strata en la familia Megazord.
- Latencia y throughput: no disponible. El módulo DSpark (1,50 bpw) está pensado para acelerar la decodificación especulativa.
- Requiere descargar los shards FP8 Engram 47 y 48 del modelo base y verificar contra `external_engram.sha256` y `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 763b (tag) | 1M | MIT | safetensors | Hugging Face |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark | 763b (tag) | 1M | MIT | EXL3 safetensors | Hugging Face |
| Megazord-One-DGX-Spark-EXL3 (este) | 763b (tag) | 1M | MIT | EXL3 safetensors | Hugging Face |
| Megazord-Looped-Swift-GSQ-RCO-GGUF | 763b (tag) | 1M | MIT | GGUF (6 tiers) | Hugging Face |

La diferencia frente al paquete de Mia-AiLab es la adición de Swift-T1, el adaptador looped y el phase_latch armónico, manteniendo intactos los expertos enrutados. Frente a las variantes GGUF, esta versión EXL3 está optimizada para un único DGX Spark en lugar de llama.cpp.

## Limitaciones y advertencias

- El recuento de parámetros (763b) proviene de un tag del autor y está marcado como no verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- La cuantización a 1,55 bpw es extremadamente agresiva; puede degradar calidad en tareas sensibles frente al modelo base en BF16/FP8.
- Requiere descargar shards externos (Engram 47-48) y verificar hashes; un fallo en este paso rompe el servicio.
- El adaptador looped (T=2/3) y el phase_latch solo son funcionales con el camino de servicio looped de TensorFold; otros runtimes pueden ignorarlos o comportarse de forma distinta.
- Es la variante "Clean" sin ablación: mantiene los filtros de seguridad del modelo base, lo que puede rechazar ciertas peticiones.
- Riesgo de alucinación propio de modelos de razonamiento de gran escala; no hay benchmarks publicados que permitan cuantificarlo.
- Idiomas limitados a en, zh, ru, it, fr; no hay soporte declarado para español.
- El contexto de 1M tokens en KV de 5 bits puede perder precisión en recuperación de información muy lejana.
- Licencia MIT permite uso comercial, pero las dependencias (TensorFold Apache-2.0, ExLlamaV3 MIT) imponen sus propias condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete One-DGX-Spark de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- Receta TensorFold: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TensorFold: https://github.com/ashhart/TensorFold
- spark-attic: https://github.com/bertholomus/spark-attic
- Variante Abliterated: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3
- Adaptador Looped-Swift: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Patch Abliterated: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- GGUF Clean: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF
- GGUF Abliterated: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- Looped-DeepSeek-V4.1-Flash: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Repos de evaluación: https://github.com/jasontitus/dsv41-loop-eval y https://github.com/jasontitus/mlx-stq-trainer
- Papers citados en tags: arXiv:2608.07935, arXiv:2610.02185, arXiv:2611.11901
