# RTorney/MiniCPM5-15B-A2.5B-Tarkh-v2

## Resumen

MiniCPM5-15B-A2.5B-Tarkh-v2 es una cuantización de tercera generación del modelo MoE MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario RTorney bajo el formato nativo `.tarkh` (vector-trellis, `TARKH001`) y orientada a inferencia en dispositivos sin GPU dedicada: móviles ARM64, Raspberry Pi 5, portátiles y GPUs Vulkan. El modelo conserva el 100 % de los 15.000 millones de parámetros del original, con los 160 expertos enrutados intactos en las 28 capas y enrutamiento top-16 exacto, sin poda.

La propuesta diferencial es el reparto de precisión por rol de capa: atención, experto compartido, capa densa L0, `lm_head` y los expertos de mayor impacto reciben TVQ4/TVQ3, mientras que los expertos MoE restantes se cuantizan a TVQ2.5, TVQ2 o TVQ1.5 según el nivel. El repositorio agrupa tres niveles (`S` de 3,66 GiB, `M` de 4,04 GiB y `L` de 5,65 GiB) más un borrador especulativo EAGLE-3 (`28,8 MiB`) compartido, lo que permite ejecutar el modelo íntegramente en RAM en equipos de 8 a 16 GB.

Es relevante porque demuestra que un MoE de 15B puede mantener calidad cercana a BF16 (hasta el 96,8 % según la suite propia del autor) con 2,09–3,24 bits por peso, en un formato preparado para instrucciones NEON/SDOT/i8mm de ARM64 y con decodificación especulativa sin pérdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (28 capas, 160 expertos enrutados, top-16) |
| Parametros totales | 15,00B |
| Parametros activos | 2,5B (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TVQ4, TVQ3, TVQ2.5, TVQ2, TVQ1.5 (vector-trellis); INT8 para embeddings; BF16/FP32 para routers y RMSNorms |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (formato nativo TARKH001); borrador especulativo en `.pack` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE disperso de 28 capas con 160 expertos enrutados por capa y enrutamiento top-16 exacto, con 15,00B de parámetros totales y aproximadamente 2,5B activos por token. El modelo base es `openbmb/MiniCPM5-15B-A2.5B`; esta publicación es una cuantización del mismo, no un reentrenamiento, por lo que no se aportan datos sobre corpus, número de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovación técnica está en el formato TVQ (vector-trellis quantization) y en el reparto no uniforme de precisión. En el nivel `M` (2,31 bpw) los expertos MoE usan TVQ2.5 (3,52B parámetros) y TVQ2 (10,07B), la atención y el experto compartido usan TVQ3, y `lm_head` TVQ4. En el nivel `L` (3,24 bpw) los expertos suben a TVQ4 (4,91B) y TVQ2.5 (8,68B), eliminando por completo el uso de `vqtbl4q_s8` en ARM64. El nivel `S` (2,09 bpw) emplea TVQ1.5 en 7,55B de parámetros y es 100 % de un solo registro (`vqtbl1q_s8`). Los routers y RMSNorms permanecen en BF16/FP32 sin cuantizar. Los pesos están preempaquetados para ARM64 (NEON, SDOT, i8mm), x86-64 (AVX2) y Vulkan. El borrador EAGLE-3 de 28,8 MiB permite decodificación especulativa con verificación sin pérdida (0-drop) y está alineado con el objetivo para los tres niveles.

## Capacidades

- Generación de texto autoregresiva con el motor Tarkh (C++20), en Android, iOS (beta), macOS, Linux, Raspberry Pi 5 y GPUs Vulkan.
- Razonamiento y matemáticas de nivel medio: el nivel `M` reporta GSM8K 68,0 % y el nivel `L` MMLU 75,88 %.
- Generación de código y salida estructurada: el nivel `M` reporta 92,3 % de JSON válido y 100 % de abstención en la prueba TC16 (12/16, 75,0 %).
- Decodificación especulativa EAGLE-3 sin pérdida, compartida entre niveles, con hasta 58,6 tok/s en un Galaxy S24 Ultra.
- Inferencia solo CPU sin GPU discreta, con gestión automática de RAM (`quanta_core`) en dispositivos de 6–8 GB.
- Capacidades multilingües: no disponible.
- Tool calling, function calling y uso de agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Asistente local en smartphone Android o iPhone: el nivel `S` (3,66 GiB) o `M` (4,04 GiB) cabe residente en RAM en equipos de 8–12 GB, con gestión automática de memoria en límites Jetsam de iOS, sin conexión a la nube.
- Inferencia en Raspberry Pi 5 (8 o 16 GB): los tres niveles caben en RAM; el nivel `L` reporta 13,88 tok/s y el `S` 16,53 tok/s, suficiente para asistentes de voz, resumen de documentos o automatización de hogar.
- Procesamiento de texto en portátiles sin GPU: el nivel `L` (5,65 GiB, 3,24 bpw) ofrece calidad cercana a BF16 (96,8 %) en CPU x86-64 con AVX2, útil para clasificación, extracción de entidades y resumen por lotes.
- Generación de JSON estructurado en pipelines de datos: el 92,3 % de JSON válido y el 100 % de abstención del nivel `M` lo hacen apto para extracción de campos y validación de esquemas en entornos con recursos limitados.
- Razonamiento matemático y resolución de problemas en dispositivos edge: GSM8K 68,0 % en el nivel `M` permite tutores educativos offline o verificación de cálculos en aplicaciones móviles.
- Prototipado y evaluación de modelos MoE cuantizados: el repositorio permite comparar los tres niveles y el borrador EAGLE-3 en el mismo entorno, útil para investigar el impacto de la cuantización por rol de capa.
- Despliegue en GPU Vulkan de gama baja: el formato preempaquetado para Vulkan permite ejecutar el modelo en equipos con GPU integrada sin CUDA.

## Benchmarks y rendimiento

Los datos provienen de la suite propia del autor (4.579 ítems, "4-Bench Avg") y de pruebas de velocidad en Raspberry Pi 5 y Galaxy S24 Ultra. No hay resultados de benchmarks independientes publicados en la información disponible.

| Metrica | Tier S (3,66 GiB) | Tier M (4,04 GiB) | Tier L (5,65 GiB) | Referencia BF16 |
|---|---|---|---|---|
| Media 4-Bench | 62,69 % | 63,66 % | 66,60 % | 100 % (base) |
| Calidad relativa a BF16 | 91,1 % | 92,5 % | 96,8 % | 100 % |
| MMLU | no disponible | no disponible | 75,88 % (+6,67 pp vs v2.0) | no disponible |
| GSM8K | no disponible | 68,0 % | no disponible | no disponible |
| ARC-C | 48,89 % | no disponible | no disponible | no disponible |
| TC16 (JSON/abstención) | no disponible | 12/16 (75,0 %) · 92,3 % JSON · 100 % abstención | no disponible | no disponible |
| Perplejidad WT2 | 11,33 (-1,54 vs v2.0) | no disponible | 10,26 (-2,61 vs v2.0) | no disponible |
| Throughput Pi 5 | 16,53 tok/s (+14,6 % vs v2.0) | no disponible | 13,88 tok/s | no disponible |
| Throughput S24 Ultra | no disponible | no disponible | hasta 58,6 tok/s (con EAGLE-3) | no disponible |

El nivel `L` supera a la cuantización Bartowski `IQ2_M` (65,90 %) en +0,70 pp según la misma suite del autor.

## Requisitos de hardware

- VRAM/RAM para inferencia: 3,66 GiB (tier `S`), 4,04 GiB (tier `M`) y 5,65 GiB (tier `L`), todos residentes en RAM sin page faults de decodificación en equipos de 8–16 GB.
- GPU recomendadas: no requiere GPU discreta; funciona en CPU ARM64 (NEON, SDOT, i8mm), CPU x86-64 (AVX2) y GPUs Vulkan. No se mencionan A100, H100 ni RTX 4090 en la documentación.
- Cabe en GPU de consumo: no aplica como requisito; el diseño es CPU-only. En Vulkan puede ejecutarse en GPU integradas.
- Dispositivos objetivo: smartphones Android de 6–8 GB y 8–12 GB, iPhone con Apple ID gratuito, Raspberry Pi 5 (8 GB y 16 GB), portátiles y Macs.
- Opciones de despliegue: motor Tarkh v2.0/v2.0.1+ (tiers `M` y `L`) y v2.1+ (tier `S`), con app móvil Android, iOS beta y companion de escritorio en Rust. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,53 tok/s en Raspberry Pi 5 con tier `S`, 13,88 tok/s con tier `L`, hasta 58,6 tok/s en Galaxy S24 Ultra con el borrador EAGLE-3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Tarkh-v2 (tier L) | 15,00B totales / 2,5B activos | no disponible | 66,60 % 4-Bench (96,8 % BF16) | Apache 2.0 | Hugging Face, formato `.tarkh` |
| MiniCPM5-15B-A2.5B (base OpenBMB) | 15,00B totales / 2,5B activos | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |
| Bartowski IQ2_M (cuantización GGUF del mismo base) | 15,00B totales | no disponible | 65,90 % 4-Bench | Apache 2.0 | Hugging Face |
| RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2 | 35B MoE | no disponible | no disponible | no disponible | Hugging Face |
| RTorney/Inkling-2-Mini-Tarkh-Mobile-v2 | no disponible (modelo con bucle de razonamiento de 26B según la model card) | no disponible | no disponible | no disponible | Hugging Face |

La comparación directa con Bartowski `IQ2_M` muestra una ventaja de +0,70 pp del tier `L` en la suite del autor, aunque se trata de una evaluación propia y no independiente.

## Limitaciones y advertencias

- Los benchmarks proceden de la suite interna del autor (4.579 ítems) y no de evaluaciones independientes; deben interpretarse con cautela.
- El modelo es una cuantización de un modelo base; hereda los sesgos y el riesgo de alucinación del MiniCPM5-15B-A2.5B original, no documentados en la información disponible.
- La longitud de contexto y los idiomas soportados no están especificados; no se puede garantizar comportamiento multilingüe ni ventanas largas.
- El formato `.tarkh` es propietario del motor Tarkh: no es compatible con llama.cpp, vLLM, Ollama ni TGI, lo que limita la portabilidad del despliegue.
- El tier `S` requiere Tarkh v2.1+; los tiers `M` y `L` funcionan en v2.0/v2.0.1+. Usar una versión anterior del motor con el tier `S` fallará.
- En dispositivos de 6–8 GB o con límites Jetsam de iOS, la gestión automática de RAM puede degradar el rendimiento; el tier `S` es la opción recomendada en esos casos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base OpenBMB y del motor Tarkh (repositorio GitHub) antes de producción.
- El repositorio tiene 4 descargas y 0 likes en el momento de la consulta; es un proyecto reciente (creado en diciembre de 2026) sin validación comunitaria extensa.
- No hay información sobre tool calling, agentes ni modo de razonamiento; no asumir estas capacidades en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-v2
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Motor Tarkh (GitHub): https://github.com/RubenTorney/tarkh
- Documentación y FAQ: https://github.com/RubenTorney/tarkh/blob/main/docs/FAQ.md
- Especificación del formato TARKH: https://github.com/RubenTorney/tarkh/blob/main/docs/TARKH-FORMAT.md
- Quality Paper v2: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Modelo hermano Qwen4-35B-A3B-Tarkh-Mobile-v2: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2
- Modelo hermano Inkling-2-Mini-Tarkh-Mobile-v2: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile-v2
