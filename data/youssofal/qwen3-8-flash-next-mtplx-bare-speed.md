# Youssofal/Qwen3.8-Flash-Next-MTPLX-Bare-Speed

## Resumen

Qwen3.8-Flash-Next-MTPLX-Bare-Speed es una cuantización de 4 bits del modelo Qwen3.8-Flash-Next (125B-A6B) de Alibaba Qwen, publicada por el usuario Youssofal y empaquetada específicamente para el runtime MTPLX 3.0 sobre Apple Silicon. Se trata de un modelo híbrido de mezcla de expertos (MoE) con 126.192.584.851 parámetros totales y aproximadamente 6.000 millones de parámetros activos por token, previsualización de la arquitectura Qwen 4. El paquete incluye el cuerpo del modelo cuantizado, la torre de visión completa en BF16 y una tabla n-gram de 51.000 millones de parámetros como sidecar independiente.

La relevancia de esta ficha es doble: por un lado documenta un modelo frontera de Qwen con ventana de contexto de 262.144 tokens, atención lineal Gated DeltaNet, Qwen Sparse Attention y un cabezal nativo de predicción multi-token (MTP) para decodificación especulativa; por otro, muestra una estrategia de despliegue local muy concreta orientada a Macs de 96 GB a 512 GB de memoria unificada, con streaming de la tabla n-gram desde SSD en configuraciones de 96 GB y 128 GB.

El resultado es un artefacto de inferencia local, no un modelo base entrenado desde cero: la licencia es qwen-community-1.0 (etiquetada como `other` en Hugging Face) y el formato de pesos es safetensors con cuantización afín de 4 bits en el cuerpo y 16 bits en los pesos estructurales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet (atención lineal), Qwen Sparse Attention y cabezal nativo de predicción multi-token (MTP); torre de visión incluida |
| Parametros totales | 126.192.584.851 (126,2 B) |
| Parametros activos | Aproximadamente 6 B por token (denominación 125B-A6B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Cuerpo en 4 bits afín con grupos de 64 pesos; pesos estructurales, normas, indexador de atención dispersa y cabezal MTP en 16 bits; torre de visión en BF16; tabla n-gram de 51 B parámetros en sidecar de 32,0 GB |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta `license: other` en Hugging Face) |
| Formato de pesos | safetensors (librería `mtplx`); tabla n-gram en `ngram-table.safetensors` |
| Tamano del repo | 106,3 GB (74,3 GB de pesos + 32,0 GB de tabla n-gram) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.8-Flash-Next (relación: quantized) |
| Descargas / likes | 1.506 descargas, 18 likes (en el momento de la consulta) |
| Fecha de creación / actualización | 2026-08-27 / 2026-12-10 |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3.8-Flash-Next, es una previsualización de la arquitectura Qwen 4 con un diseño híbrido: combina capas de atención lineal Gated DeltaNet con Qwen Sparse Attention, lo que reduce el coste computacional del contexto largo frente a atención densa clásica. Sobre esa columna vertebral se monta una mezcla de expertos con 126,2 B de parámetros totales y unos 6 B activos por token, además de una tabla de memoria n-gram de 51 B parámetros que actúa como componente de recuperación léxica y se distribuye como fichero aparte de 32,0 GB. El modelo incorpora un cabezal nativo de predicción multi-token (1,67 GB) que sirve como borrador especulativo.

Esta publicación concreta no entrena el modelo: lo cuantiza y lo empaqueta. El cuerpo se convierte a 4 bits afín con grupos de 64 pesos, mientras que los parámetros de recurrencia y convolución de la atención lineal, las normas, el indexador de atención dispersa y el cabezal MTP se mantienen en 16 bits para preservar la estabilidad numérica. La torre de visión (0,90 GB) queda intacta en BF16. El runtime MTPLX 3.0 ejecuta las rondas de borrador, verificación y confirmación de la decodificación especulativa de forma nativa en Metal, con aceptación por ratio de probabilidad exacto a cualquier temperatura y una profundidad adaptativa con techo de 3. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Razonamiento y resolución de problemas de varios pasos, con soporte de decodificación especulativa MTP para acelerar la generación.
- Generación y edición de código, con integración declarada en Claude Code, Codex, OpenCode, Pi, Hermes y DeepSeek Harness.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión completa en BF16, apta para capturas de pantalla, diagramas y fotografías.
- Predicción multi-token nativa con profundidad adaptativa (techo de 3) y aceptación por ratio de probabilidad exacto.
- Memoria n-gram de 51 B parámetros para recuperación léxica y soporte de contexto largo.
- Servidor compatible con API de OpenAI y Anthropic en `http://127.0.0.1:8000` mediante `mtplx serve`.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte explícito de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local sobre Mac: el modelo se lanza con `mtplx start claude-code` o `codex` y sirve como backend de agentes de código sin salir del equipo, aprovechando los 262.144 tokens de contexto para mantener varios ficheros y el historial de la sesión en memoria.
- Análisis de repositorios completos: con una ventana de 262.144 tokens y atención lineal Gated DeltaNet, es viable cargar árboles de proyecto extensos, parches y documentación en una sola pasada para tareas de revisión o refactorización.
- Procesamiento de documentación técnica con imágenes: la torre de visión en BF16 permite introducir diagramas de arquitectura, capturas de paneles y tablas escaneadas junto al texto para generar resúmenes o extraer especificaciones.
- Sustitución local de API en flujos de agentes: al exponer un endpoint compatible con OpenAI y Anthropic, se puede apuntar un cliente existente a `127.0.0.1:8000` y ejecutar pipelines de agentes multi-paso sin coste por token ni salida de datos.
- Prototipado de asistentes conversacionales de contexto largo: útil para construir chatbots internos que deban recordar conversaciones extensas o manuales corporativos completos, con la tabla n-gram transmitiendo desde SSD en Macs de 96 GB y 128 GB.
- Investigación en decodificación especulativa: el paquete incorpora el cabezal MTP y métricas de aceptación, lo que permite medir empíricamente la ganancia de tok/s y el consumo energético (J/tok) de distintas configuraciones de borrador sobre Metal.
- Evaluación comparativa de cuantizaciones: al existir variantes hermanas (Optimized Speed con atención de 8 bits, Optimized Quality con pesos de 8 bits), sirve para estudiar el compromiso entre precisión, memoria y velocidad en un mismo modelo base.

## Benchmarks y rendimiento

Los datos publicados corresponden a métricas de velocidad y consumo energético del runtime MTPLX 3.0, no a benchmarks de calidad tipo MMLU o HumanEval.

| Entorno | Modo | Decodificación de código sin límite | 4K multi-turno de código | Prefill 4K / 16K (TTFT) | Energía por token |
|---|---|---:|---:|---|---:|
| Apple M5 Ultra (80 núcleos GPU, 512 GB) | MTP sin pérdida, `T=1.0` | 149,3 tok/s (1,34x) | 128,8 tok/s (1,42x) | 5.346 tok/s (0,90 s) / 5.545 tok/s (3,00 s) | 0,440 J/tok |
| Apple M5 Ultra | MTP sin pérdida, `T=0.0` | 155,6 tok/s | no disponible | 737 tok/s en prompt corto (0,24 s) | 0,421 J/tok |
| Apple M5 Ultra | S-Mode, `T=1.0` | 155,5 tok/s (1,40x) | 137,3 tok/s (1,52x) | 5.323 tok/s (0,92 s) | 0,415 J/tok |
| Apple M5 Max (40 núcleos GPU, 128 GB) | MTP sin pérdida, `T=1.0` | no disponible | no disponible | no disponible | no disponible |

En M5 Ultra, MTPLX 3.0 reduce los lanzamientos de verificación un 41 % (936 frente a 1.579) y ejecuta prefill de 16K en un solo bloque sobre doble die. Las comparaciones porcentuales se refieren a MTPLX 2.13.3. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria: recomendado Mac con 128 GB a 512 GB de memoria unificada; cabe ajustadamente en 96 GB. La huella pico medida en un Mac de 128 GB es de 80,0 GiB sin errores de memoria.
- Pesos en memoria: aproximadamente 74,3 GB (71,74 GB de cuerpo + 0,90 GB de visión + 1,67 GB de cabezal MTP) cuando la tabla n-gram se transmite desde SSD.
- Tabla n-gram: 32,0 GB en sidecar; en Macs de 96 GB y 128 GB se transmite desde SSD con una caché caliente de 256 MB por defecto; en Macs de 192 GB a 512 GB se fija automáticamente en memoria de GPU.
- GPU: el runtime está compilado para Metal y Apple Silicon; no se contemplan GPU NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Hardware de referencia probado: Apple M5 Ultra (80 núcleos GPU, 512 GB) y Apple M5 Max (40 núcleos GPU, 128 GB). Las etiquetas mencionan también M4, M3, MacBook Pro y Mac Studio, sin cifras publicadas para esas configuraciones.
- Despliegue: exclusivamente mediante MTPLX 3.0 (`brew install youssofal/mtplx/mtplx` o `pip install mtplx`), con los comandos `mtplx pull`, `mtplx start` y `mtplx serve`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 155,6 tok/s en decodificación de código y 5.545 tok/s en prefill de 16K sobre M5 Ultra; consumo de 0,415 a 0,440 J/tok según modo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MTPLX-Bare-Speed (esta ficha) | 126,2 B totales / ~6 B activos | 262.144 | 4 bits en cuerpo, 16 bits estructural, BF16 en visión | qwen-community-1.0 | MTPLX 3.0 sobre Apple Silicon |
| Qwen3.8-Flash-Next-MTPLX-Optimized-Speed | mismo modelo base | 262.144 | atención de 8 bits, recomendado para 128 GB o más | qwen-community-1.0 | MTPLX 3.0 |
| Qwen3.8-Flash-Next-MTPLX-Optimized-Quality | mismo modelo base | 262.144 | pesos de 8 bits, recomendado para 256 GB o 512 GB | qwen-community-1.0 | MTPLX 3.0 |
| Qwen/Qwen3.8-Flash-Next (modelo base) | 126,2 B totales / ~6 B activos | 262.144 | BF16 sin cuantizar | qwen-community-1.0 | no disponible |

No se dispone de datos de rendimiento comparativo frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total de MTPLX 3.0 y de Apple Silicon: no hay soporte documentado para CUDA, ROCm ni runtimes alternativos, lo que limita el despliegue a hardware Mac.
- Requisito de memoria elevado: 96 GB de memoria unificada es el mínimo práctico, y en esa configuración la tabla n-gram se transmite desde SSD, lo que puede afectar a la latencia en el primer acceso.
- La cuantización de 4 bits en el cuerpo introduce degradación de precisión respecto al modelo base en BF16; el autor ofrece variantes de 8 bits para quienes prioricen calidad.
- La licencia qwen-community-1.0 impone condiciones específicas de uso comercial que deben revisarse en el fichero LICENSE antes de cualquier despliegue en producción.
- Idiomas soportados no documentados: no se puede garantizar el comportamiento multilingüe sin evaluación propia.
- Soporte de tool calling y function calling no documentado explícitamente en la información disponible, pese a la integración con herramientas de código.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que no es posible verificar el rendimiento cognitivo frente a alternativas.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; debe asumirse el comportamiento del modelo base, no evaluado aquí.
- El paquete es una publicación de terceros (usuario Youssofal), no oficial de Qwen; conviene verificar la integridad de los pesos antes de usarlos en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Bare-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Optimized Speed: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Speed
- Variante Optimized Quality: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Quality
- Sitio del runtime MTPLX: https://mtplx.com
