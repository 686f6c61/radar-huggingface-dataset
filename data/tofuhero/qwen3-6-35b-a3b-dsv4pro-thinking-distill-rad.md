# tofuhero/Qwen3.6-35B-A3B-DSV4Pro-Thinking-Distill-rad

## Resumen

Qwen3.6-35B-A3B-DSV4Pro-Thinking-Distill-rad es una conversión cuantizada del modelo base Merkyor/Qwen3.6-35B-A3B-DSV4Pro-Thinking-Distill al formato propietario Radiance (.rad, contenedor RAD2), realizada por el usuario tofuhero. El modelo original es un transformer MoE multimodal (visión-lenguaje) de la familia Qwen3.5/3.6 con arquitectura híbrida Gated DeltaNet más atención completa cada 4 capas, 256 expertos enrutados con top-8, 35B de parámetros totales y aproximadamente 3B activos (A3B), orientado a contexto largo de hasta 262.144 tokens.

La relevancia de esta ficha radica en que ofrece dos variantes cuantizadas (IQ4R e IQ8R) ejecutables en GPUs AMD mediante ROCm, algo poco habitual en el ecosistema de modelos abiertos, donde la mayoría de cuantizaciones se distribuyen en GGUF para llama.cpp. El modelo conserva el tower de visión, la cabeza MTP para decodificación especulativa y el modo de razonamiento (etiquetas think), lo que permite su uso como asistente multimodal con razonamiento extendido en hardware de consumo de 16 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5/3.6 MoE híbrida (Gated DeltaNet + full attention cada 4 capas), con tower de visión ViT |
| Parametros totales | 35B (aproximado, según nomenclatura 35B-A3B) |
| Parametros activos | ~3B (top-8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 262.144 tokens en entrenamiento; 131.072 configurado en el ejemplo de despliegue |
| Tipos de cuantizacion | IQ4R (4-bit expertos enrutados + IQ8R en tronco) e IQ8R (8-bit expertos + IQ8R en tronco); pesos en bf16 para router, normas, embeddings y tower de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Radiance .rad (RAD2), bf16 activaciones; no compatible con GGUF, transformers ni Ollama |

Capas: 40 capas de tronco + 1 capa MTP. Dimensión oculta 2048. Atención: 16 cabezas query / 2 KV, head_dim 256. 256 expertos enrutados + 1 compartido, top-8, dimensión intermedia de experto 512. Vocabulario 248.320. Tower de visión: 27 capas ViT, hidden 1152, salida 2048, patch 16, spatial_merge 2, temporal_patch 2.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE híbrida denominada `qwen35moe` (clase `Qwen3_5MoeForConditionalGeneration`), que combina capas de Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con capas de atención completa intercaladas cada 4 capas. El tronco tiene 40 capas más una capa adicional de Multi-Token Prediction (MTP) con una cabeza borrador cuantizada a 2 bits (`mtp.draft_head.weight`), pensada para decodificación especulativa. El modelo incorpora además un tower de visión de 27 capas ViT con fusión espacial y temporal, lo que lo habilita para entrada de imagen y texto.

Sobre el entrenamiento del modelo original no se dispone de detalles en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO, etc.). La model card indica que el nombre incluye "Thinking-Distill", lo que sugiere destilación de un modelo con modo de razonamiento, pero no se aportan más datos. Respecto a la cuantización, se aplicó round-to-nearest con búsqueda de escala, sin datos de calibración (sin GPTQ ni Hessian), usando rotaciones FWHT-128 en la dirección K y escalas por fila en bf16. La conversión se realizó con `rad-convert` (Radiance 2.10.1) sobre CPU, en aproximadamente 26-27 minutos.

## Capacidades

- Generación de texto y razonamiento: el nombre del modelo indica modo thinking (etiquetas think), activable o desactivable mediante `enable_thinking` en el chat template.
- Comprensión de imágenes: pipeline image-text-to-text con tower de visión ViT de 27 capas.
- Contexto largo: hasta 262.144 tokens en entrenamiento, con configuración de ejemplo a 131.072 tokens.
- Decodificación especulativa mediante MTP (cabeza borrador 2-bit incluida en el contenedor), activada por defecto con `num-speculative-tokens: auto`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Compatibilidad con hardware AMD vía ROCm (probado en Radeon RX 9060 XT, gfx1200).

## Casos de uso

- Asistente multimodal en hardware de consumo AMD: el modelo puede procesar imágenes y texto en una GPU de 16 GB (Radeon RX 9060 XT) usando la variante IQ4R con `placement: expert_tiered` y un pool de host de 16 GiB, lo que permite desplegar un modelo de 35B con visión en equipos de escritorio.
- Análisis de documentos con imágenes y contexto largo: gracias a los 262.144 tokens de contexto y al tower de visión, se pueden analizar informes extensos con figuras, tablas o capturas sin truncar el contenido.
- Razonamiento extendido para tareas complejas: el modo thinking (etiquetas think) permite obtener cadenas de razonamiento antes de la respuesta final, útil en problemas de matemáticas, lógica o planificación.
- Generación de código asistida con contexto de repositorio: el contexto de 131.072 tokens en la configuración de ejemplo permite incluir múltiples archivos en el prompt; la decodificación especulativa MTP reduce la latencia en generaciones largas.
- Evaluación de modelos MoE en ROCm: este repositorio sirve como referencia para investigadores que quieran probar arquitecturas MoE híbridas (Gated DeltaNet + atención) en GPUs AMD con el motor Radiance.
- Servicio local de chat con API compatible OpenAI: el servidor Radiance expone `/v1/chat/completions` y `/health`, por lo que puede integrarse en aplicaciones locales que ya consuman la API de OpenAI sin cambiar el código cliente.
- Investigación sobre cuantización sin calibración: al documentar el proceso de conversión (round-to-nearest, FWHT-128, escalas por fila), el repositorio permite estudiar el impacto de cuantizaciones sin datos de calibración en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de carga y memoria en una Radeon RX 9060 XT de 16 GB:

| Metrica | IQ4R | IQ8R |
|---|---|---|
| Tamano de archivo | 19,67 GiB | 35,04 GiB |
| Tiempo de carga | 57-75 s | 152 s |
| VRAM ocupada | 15,39 GiB | 15,38 GiB |
| Pool de host recomendado | 16 GiB | 32 GiB |

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,4 GiB en ambos casos (IQ4R e IQ8R) en la configuración probada, con expertos enrutados descargados a un pool de memoria de host (`placement: expert_tiered`).
- Memoria de host: 16 GiB para IQ4R y 32 GiB para IQ8R (`host-pool-mib`).
- GPU recomendadas: Radeon RX 9060 XT 16 GB (gfx1200) es la única probada oficialmente con ROCm 10.2.0. No hay datos de otras GPUs AMD ni de GPUs NVIDIA.
- ¿Cabe en GPU de consumo? Sí, en la RX 9060 XT de 16 GB con la variante IQ4R, aunque con expertos en memoria de host y una sola secuencia concurrente (`max-num-seqs: 1`).
- Opciones de despliegue: exclusivamente el motor Radiance (imagen Docker `stilldeadcode/radiance:latest`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura `qwen35moe` no admite conversión directa a GGUF.
- Latencia y throughput: no disponibles. La model card solo indica que la decodificación especulativa MTP se activa automáticamente y que el KV cache i8 para 131.072 tokens ocupa aproximadamente 1,51 GiB en una sola secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-DSV4Pro-Thinking-Distill-rad (este) | 35B totales / ~3B activos | 262.144 | Texto + imagen | Apache-2.0 | .rad (Radiance) | Hugging Face, solo motor Radiance |
| Merkyor/Qwen3.6-35B-A3B-DSV4Pro-Thinking-Distill | 35B totales / ~3B activos | 262.144 | Texto + imagen | Apache-2.0 (según este repo) | safetensors bf16 | Hugging Face, compatible con transformers |
| Otros modelos MoE de ~35B con visión | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada. La diferencia principal frente al modelo base es el formato: este repositorio ofrece pesos cuantizados a 4 y 8 bits para ROCm, mientras que el original está en bf16 y requiere aproximadamente 70 GB de memoria.

## Limitaciones y advertencias

- Formato propietario: los archivos .rad solo se cargan con el motor Radiance; no funcionan con transformers, llama.cpp, Ollama, vLLM ni TGI. Esto limita su portabilidad y su integración en ecosistemas estándar.
- Cuantización sin calibración: el proceso usó round-to-nearest con búsqueda de escala, sin datos de calibración (sin GPTQ ni Hessian). La pérdida de calidad respecto al modelo bf16 no está cuantificada en la información disponible.
- Concurrencia muy limitada: la configuración de ejemplo fija `max-num-seqs: 1`, `max-queued-requests: 1` y `max-n: 1`, porque el estado fijo de las capas lineales/convolucionales de Qwen3.5/3.6 es grande. No es adecuado para servir múltiples usuarios simultáneos en una sola GPU de 16 GB.
- Modo thinking activado por defecto: el chat template genera razonamiento por defecto; si no se desactiva con `enable_thinking: false`, el presupuesto de tokens puede consumirse en el razonamiento.
- Hardware restringido: solo se ha probado en una Radeon RX 9060 XT con ROCm 10.2.0. No hay datos de compatibilidad con otras GPUs AMD, NVIDIA ni con CPU.
- Idiomas soportados no documentados: no se especifica la cobertura multilingüe del modelo.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible; al ser un modelo destilado y cuantizado, se recomienda validación en producción.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y la cadena de derivación deben verificarse para cumplir con las condiciones de atribución.
- Repositorio con muy poca tracción: 6 descargas y 0 likes en el momento de la consulta, sin validación comunitaria de la calidad de la cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tofuhero/Qwen3.6-35B-A3B-DSV4Pro-Thinking-Distill-rad
- Modelo base: https://huggingface.co/Merkyor/Qwen3.6-35B-A3B-DSV4Pro-Thinking-Distill
- Motor Radiance (código fuente): https://codeberg.org/StillDeadcode/radiance
- Imagen Docker de Radiance: `stilldeadcode/radiance:latest` (Docker Hub)
