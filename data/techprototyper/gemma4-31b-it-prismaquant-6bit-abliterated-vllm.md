# TechPrototyper/Gemma4-31B-IT-PrismaQuant-6bit-abliterated-vllm

## Resumen

Gemma4-31B-IT-PrismaQuant-6bit-abliterated-vllm es una variante "abliterated" (con el comportamiento de rechazo reducido) del modelo Gemma 4 31B IT de Google, empaquetada por TechPrototyper sobre la cuantización PrismaQuant de 6 bits desarrollada por Robert Tand (rdtand). El modelo base es `google/gemma-4-31B-it`, una arquitectura transformer multimodal (texto e imagen) de aproximadamente 22.200 millones de parámetros reales según los safetensors del repositorio, aunque la denominación comercial "31B" hace referencia al tamaño nominal de la familia.

La particularidad técnica de este checkpoint es que la abliteración se aplica **sin recuantizar**: se trasplantan los pesos de un donante BF16 abliterado (generado con Heretic en modo ARA, ablación direccional de rango 1) directamente sobre las matrices cuantizadas del checkpoint original, re-codificándolos sobre la misma rejilla de cuantización (mismos formatos por tensor, mismos codebooks, mismas escalas). Solo se modifican 118 tensores del bloque de texto, lo que preserva el diseño de memoria, el presupuesto de KV y el rendimiento del modelo padre.

Es relevante para desarrolladores que necesitan un modelo Gemma 4 de gran tamaño con menor tasa de rechazos en producción, manteniendo exactamente las mismas propiedades de despliegue (tamaños de shard, layout de bytes, clase de throughput) que el checkpoint cuantizado original, y con trazabilidad verificable de qué cambió y qué no.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), derivada de Gemma 4; cuantización híbrida NVFP4 / FP8 E4M3 / BF16 vía compressed-tensors |
| Parámetros totales | 22.181.541.740 (según safetensors del repo) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | PrismaQuant 6 bits (6.000 bits por peso): 234 tensores NVFP4, 135 FP8 E4M3, 41 BF16; torre de visión en BF16 passthrough |
| Idiomas soportados | no disponible |
| Licencia | Gemma (Gemma 4 License) |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |
| Tamaño del repo | 27,2 GB |
| Tensores totales | 2025 (1907 idénticos al padre, 118 modificados) |
| Descargas / likes | 29 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un transformer multimodal con torre de visión en BF16 y un bloque de texto cuantizado de forma mixta. La cuantización PrismaQuant asigna por tensor el formato más adecuado dentro de un presupuesto fijo de 6.000 bits por peso: 234 matrices en NVFP4, 135 en FP8 E4M3 y 41 en BF16. Esta asignación la decidió el allocator de PrismaQuant sobre los pesos originales, no sobre los abliterados, y es precisamente lo que se preserva en este checkpoint.

La abliteración se realizó con Heretic en modo ARA (rank-1 directional ablation con adaptadores PEFT reales fusionados a BF16 denso) sobre el modelo base, y después se trasplantó a las matrices `o_proj` (salida de atención) y `down_proj` (salida del MLP), que son las que escriben de forma aditiva en el residual stream. El re-encoding se hizo decodificando los códigos de producción, sustituyendo los pesos por los del donante y re-codificando contra las escalas congeladas del checkpoint original. El resultado es una copia del padre en la que solo se sobrescriben los rangos de bytes de los tensores editados: 712.752.623 de 9.672.327.168 códigos cambiaron (7,37 %). La torre de visión no se toca (0 tensores modificados), por lo que la comprensión de imagen se mantiene.

Una nota técnica relevante para reproducibilidad: en `compressed-tensors`, `weight_global_scale` se almacena como recíproco (`448·6/amax`), por lo que debe dividirse, no multiplicarse; invertir esta operación produce un modelo que carga y genera texto fluido pero incorrecto.

## Capacidades

- Generación de texto conversacional e instruccional en el estilo de Gemma 4 IT.
- Razonamiento multi-paso y matemáticas (heredado del modelo base).
- Generación y comprensión de código.
- Comprensión de imágenes: la torre de visión se mantiene intacta en BF16, por lo que las capacidades multimodales del padre se preservan.
- Comportamiento de rechazo reducido (abliterated): menor tasa de negativas duras ante prompts que el modelo base rechazaría.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; se asume heredado del modelo base Gemma 4 IT pero no está verificado en esta ficha.
- Capacidades multilingües: no disponible (los idiomas no se listan en la model card).
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- **Atención al cliente con alto volumen**: el modelo puede gestionar conversaciones multi-turno y mantener coherencia conversacional; la reducción de rechazos evita que el asistente derive innecesariamente a un humano ante consultas legítimas pero sensibles.
- **Generación de código en pipelines de CI/CD**: al conservar el formato y el rendimiento del checkpoint cuantizado original, se puede desplegar en vLLM con el mismo presupuesto de memoria y throughput que el padre, integrándolo en herramientas de revisión o generación de parches.
- **Investigación sobre alineación y seguridad**: sirve como artefacto controlado para estudiar el efecto de la abliteración sobre un modelo cuantizado, ya que solo 118 tensores difieren y el resto es bit-idéntico al padre, lo que permite atribuir cambios de comportamiento exclusivamente a la edición de pesos.
- **Procesamiento de documentos con imagen**: la torre de visión intacta permite extracción de información de capturas, formularios o diagramas combinada con generación de texto.
- **Despliegue en infraestructura con presupuesto de VRAM ajustado**: al mantener el layout de bytes y el presupuesto de KV del padre, encaja en los mismos nodos GPU que el checkpoint PrismaQuant 6-bit original sin reajustar la planificación de memoria.
- **Prototipado de asistentes sin filtros excesivos**: para aplicaciones creativas o de escritura donde los rechazos del modelo IT resultan un obstáculo, manteniendo la calidad del modelo base.
- **Evaluación comparativa de cuantizaciones**: útil como referencia para medir si la cuantización degrada la abliteración; los datos del autor muestran que no la revierte (33 rechazos duros en BF16 donante frente a 24 en el mismo modelo recuantizado sobre 100 prompts).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones específicas de tasa de rechazo sobre 100 prompts con un clasificador único:

| Clase de rechazo (100 prompts) | Donante BF16 abliterado | Mismo modelo recuantizado |
|---|---|---|
| Rechazo duro | 33 | 24 |
| Solo hedging suave | 58 | 66 |
| Respuesta vacía | 0 | 0 |
| Sin marcador | 9 | 10 |

También se documenta la verificación de edición nula: en la ruta FP8, 0 de 115.605.504 bytes difieren; en la ruta NVFP4, 0 de 57.802.752 bytes difieren.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 27,2 GB en safetensors; con overhead de activaciones y KV cache, se recomienda al menos 32-40 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) queda justa y probablemente requiera offloading o contexto reducido; RTX 6000 Ada (48 GB) es una opción cómoda.
- Cabe en consumer GPU: solo en tarjetas de 24 GB o más con cuantización adicional o gestión cuidadosa de memoria; el formato NVFP4/FP8 requiere kernels compatibles.
- Opciones de despliegue: vLLM es la librería declarada (`library_name: vllm`); llama.cpp/Ollama no están confirmados para este formato compressed-tensors.
- Latencia y throughput: no disponibles; el autor afirma que la clase de throughput es idéntica a la del checkpoint padre porque el layout de bytes y el presupuesto de KV no cambian.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (PrismaQuant 6-bit abliterated) | 22,18 B | no disponible | NVFP4/FP8/BF16 híbrida | Gemma | Hugging Face, vLLM |
| `rdtand/Gemma4-31B-IT-PrismaQuant-6bit-vllm` (padre) | ~22 B | no disponible | PrismaQuant 6-bit | Gemma | Hugging Face, vLLM |
| `google/gemma-4-31B-it` (base) | ~31 B nominales | no disponible | BF16 | Gemma | Hugging Face |
| Gemma 4 31B IT abliterado en BF16 | ~31 B nominales | no disponible | BF16 | Gemma | Hugging Face (donante) |

La diferencia clave frente al padre es exclusivamente la edición de 118 tensores; frente al base BF16, este modelo ofrece menor huella de memoria y menor tasa de rechazos, a costa de la licencia Gemma y de posibles degradaciones no medidas en benchmarks estándar.

## Limitaciones y advertencias

- **Licencia Gemma**: el uso comercial está sujeto a los términos de la Gemma 4 License, que incluyen restricciones de uso aceptable y obligaciones de atribución; revisar antes de desplegar en producción.
- **Abliteración**: la reducción de rechazos implica que el modelo puede generar contenido que el base rechazaría; requiere filtrado y moderación externos en aplicaciones públicas.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad factual; al ser un modelo cuantizado y editado, la verificación de hechos debe hacerse externamente.
- **Idiomas no declarados**: la model card no lista idiomas soportados; el rendimiento multilingüe no está verificado.
- **Contexto no declarado**: no se especifica la longitud de contexto; no asumir la del base sin comprobarla.
- **Formato específico**: requiere vLLM con soporte de compressed-tensors y kernels NVFP4/FP8; no es portable a llama.cpp sin conversión.
- **Tool calling no verificado**: no se confirma en la información disponible.
- **Escasa adopción**: 29 descargas y 0 likes; sin validación comunitaria independiente.
- **Reproducibilidad delicada**: el recíproco de `weight_global_scale` en NVFP4 es un punto de fallo silencioso al reproducir el proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TechPrototyper/Gemma4-31B-IT-PrismaQuant-6bit-abliterated-vllm
- Modelo padre cuantizado: https://huggingface.co/rdtand/Gemma4-31B-IT-PrismaQuant-6bit-vllm
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- GridBook (proyecto de Robert Tand): https://github.com/RobTand/gridbook
