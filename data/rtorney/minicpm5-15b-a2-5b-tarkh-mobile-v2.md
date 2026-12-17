# RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2

## Resumen

MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2 es una cuantización del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario RTorney dentro del ecosistema Tarkh. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 15.000 millones de parámetros totales y 2.500 millones activos, empaquetado en un formato propietario de cuantización vectorial denominado TARKH001 (TVQ) orientado a ejecución en dispositivos de borde sin GPU dedicada.

El modelo resuelve el problema de desplegar un LLM de 15B en smartphones Android e iOS, Raspberry Pi 5 y portátiles con CPU únicamente, ofreciendo tres niveles de precisión (S, M y L) en un mismo repositorio, con tamaños de 3,66 GiB, 4,04 GiB y 5,65 GiB respectivamente. Incluye además un borrador especulativo EAGLE-3 de 28,8 MiB para acelerar la decodificación.

Es relevante porque demuestra que un MoE de 15B puede caber íntegramente en RAM de 8 a 16 GB en un móvil, manteniendo el 100% de los 160 expertos sin poda, con velocidades de 13,88 a 16,53 tok/s en Raspberry Pi 5 y hasta 58,6 tok/s en un Samsung S24 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (160 expertos enrutados, 28 capas, top-16 routing) |
| Parametros totales | 15,00B |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TVQ4, TVQ3, TVQ2.5, TVQ2, TVQ1.5 (formato TARKH001); embeddings en INT8; routers y RMSNorms en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (formato propietario TARKH001); borrador EAGLE-3 en `.pack` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 15,00B parámetros totales con 2,5B activos por token, compuesto por 160 expertos enrutados distribuidos en 28 capas con enrutamiento top-16. La cuantización Tarkh preserva el 100% de los parámetros sin poda de expertos, aplicando precisión diferenciada por rol: los expertos MoE (13,59B, 90,6% del total) reciben cuantización TVQ variable según el nivel; atención, experto compartido y capa densa L0 (869M, 5,8%) reciben TVQ4 en los niveles S y L; el `lm_head` (267M, 1,8%) mantiene TVQ4 con vocabulario completo de 130.560 tokens; los embeddings (267M) usan INT8; y routers y RMSNorms (9,0M) permanecen en BF16/FP32 sin cuantizar.

El nivel S (3,66 GiB, 2,09 bpw) usa exclusivamente la instrucción ARM64 NEON `vqtbl1q_s8` de un solo registro, mientras que el nivel L (5,65 GiB, 3,24 bpw) elimina por completo `vqtbl4q_s8`. El repositorio incluye un borrador especulativo EAGLE-3 de 28,8 MiB con verificación matemáticamente sin pérdida (0-drop), compartido entre los tres niveles. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva con arquitectura MoE de 2,5B parámetros activos.
- Razonamiento y matemáticas: el nivel M alcanza 68,0% en GSM8K según la model card.
- Conocimiento general: el nivel L alcanza 75,88% en MMLU.
- Razonamiento científico: 48,89% en ARC-C en el nivel S.
- Cumplimiento de instrucciones estructuradas: 92,3% de JSON válido y 100% de abstención en la suite TC16 (12/16, 75,0%) en el nivel M.
- Decodificación especulativa mediante borrador EAGLE-3 con verificación sin pérdida.
- Ejecución en CPU sin GPU en ARM64 (NEON, SDOT, i8mm), x86-64 (AVX2), Android, iOS, macOS, Linux, Raspberry Pi 5 y GPUs Vulkan.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente local en smartphone Android o iOS: el nivel S (3,66 GiB) o M (4,04 GiB) cabe íntegramente en RAM de dispositivos de 6 a 8 GB, permitiendo inferencia offline sin conexión a la nube ni GPU dedicada, con gestión automática de memoria por `quanta_core` bajo límites de Jetsam en iOS.
- Razonamiento matemático y resolución de problemas en el borde: el nivel M obtiene 68,0% en GSM8K, adecuado para aplicaciones educativas o calculadoras avanzadas que funcionan sin red en Raspberry Pi 5 o portátiles.
- Generación de JSON estructurado en pipelines locales: el 92,3% de validez JSON y 100% de abstención en la suite TC16 permiten usar el modelo para extracción de datos estructurados en aplicaciones de escritorio o móviles con requisitos de privacidad.
- Despliegue en Raspberry Pi 5 como servidor de inferencia doméstico: los tres niveles caben en RAM de 8 o 16 GB con 0 page faults durante la decodificación, ofreciendo 13,88 a 16,53 tok/s con el borrador EAGLE-3 activado.
- Aceleración especulativa en móviles de gama alta: el borrador EAGLE-3 de 28,8 MiB eleva el rendimiento hasta 58,6 tok/s en un Samsung S24 Ultra, útil para asistentes conversacionales con requisitos de baja latencia.
- Evaluación comparativa de cuantizaciones en el borde: los tres niveles S, M y L permiten medir el compromiso calidad/tamaño en un mismo dispositivo, con promedios de 4 benchmarks de 62,69%, 63,66% y 66,60% respectivamente frente al 91,1%, 92,5% y 96,8% del BF16 de referencia.
- Integración en aplicaciones de escritorio con Rust: el companion de escritorio en Rust del motor Tarkh permite incrustar el modelo en herramientas de línea de comandos o aplicaciones nativas x86-64 con AVX2.

## Benchmarks y rendimiento

| Benchmark | Tier S (3,66 GiB) | Tier M (4,04 GiB) | Tier L (5,65 GiB) | BF16 referencia |
|---|---|---|---|---|
| Media 4 benchmarks | 62,69% | 63,66% | 66,60% | 91,1% / 92,5% / 96,8% |
| MMLU | no disponible | no disponible | 75,88% (+6,67 pp vs v2.0) | no disponible |
| GSM8K | no disponible | 68,0% | no disponible | no disponible |
| ARC-C | 48,89% | no disponible | no disponible | no disponible |
| TC16 | no disponible | 12/16 (75,0%) | no disponible | no disponible |
| WT2 (perplejidad) | 11,33 (-1,54 PPL vs v2.0) | no disponible | 10,26 (-2,61 PPL vs v2.0) | no disponible |
| Throughput Pi 5 | 16,53 tok/s (+14,6% vs v2.0) | no disponible | 13,88 tok/s | no disponible |
| Throughput S24 Ultra | no disponible | no disponible | hasta 58,6 tok/s (con EAGLE-3) | no disponible |

El tier L supera a Bartowski IQ2_M (65,90%) en +0,70 pp y al v2.0 en +2,94 pp según la model card.

## Requisitos de hardware

- VRAM/RAM estimada: 3,66 GiB (tier S), 4,04 GiB (tier M), 5,65 GiB (tier L), más 28,8 MiB para el borrador EAGLE-3. Todos caben residentes en RAM de 8 a 16 GB con 0 page faults en decodificación.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU ARM64 (NEON, SDOT, i8mm), x86-64 (AVX2) y GPUs con Vulkan.
- Dispositivos compatibles: smartphones Android de 6 a 8 GB, iPhone con Apple ID gratuito, Raspberry Pi 5 (8 GB y 16 GB), portátiles y Macs.
- Cabe en consumer: sí, en Raspberry Pi 5 y móviles de gama media y alta; no se requieren A100, H100 ni RTX 4090.
- Opciones de despliegue: motor Tarkh (C++20, open source), app móvil Android + iOS Beta, companion de escritorio Rust. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,53 tok/s (tier S) y 13,88 tok/s (tier L) en Raspberry Pi 5; hasta 58,6 tok/s en Samsung S24 Ultra con el borrador EAGLE-3.
- Compatibilidad de versiones: v2 y v2-L requieren Tarkh v2.0/v2.0.1+ y v2.1+; v2-S requiere Tarkh v2.1+.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2 (tier L) | 15,00B totales / 2,5B activos | no disponible | 66,60% media 4 benchmarks (96,8% BF16); MMLU 75,88% | Apache 2.0 | Hugging Face, repo 14,4 GB |
| Bartowski IQ2_M (cuantización GGUF del mismo base) | 15,00B / 2,5B | no disponible | 65,90% media 4 benchmarks | Apache 2.0 (base) | Hugging Face |
| MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2 v2.0 (tier M) | 15,00B / 2,5B | no disponible | 63,66% media 4 benchmarks (92,5% BF16) | Apache 2.0 | Hugging Face |
| RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2 | ~35B / 3B activos | no disponible | no disponible | no disponible | Hugging Face (mencionado en model card) |

## Limitaciones y advertencias

- El formato `.tarkh` es propietario del ecosistema Tarkh; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad a otros motores de inferencia.
- Los benchmarks reportados (62,69% a 66,60% de media en 4 tareas) están muy por debajo del BF16 de referencia (91,1% a 96,8%), por lo que la cuantización introduce una degradación notable de calidad.
- El tier S (2,09 bpw) es la opción más agresiva en cuantización y probablemente la más afectada en tareas sensibles a precisión, aunque no se publican sus resultados en MMLU ni GSM8K.
- No se dispone de información sobre sesgos conocidos, idiomas soportados, longitud de contexto ni riesgo de alucinación en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `openbmb/MiniCPM5-15B-A2.5B` y del motor Tarkh antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria extensa.
- La model card menciona resultados de una suite de 4.579 ítems y de TC16, pero no detalla la metodología de evaluación ni la composición exacta de esos conjuntos.
- La gestión de RAM en dispositivos con límites de Jetsam en iOS es automática por `quanta_core`, pero no se documentan los umbrales exactos de memoria disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio del motor Tarkh: https://github.com/RubenTorney/tarkh
- Documentación y FAQ: https://github.com/RubenTorney/tarkh/blob/main/docs/FAQ.md
- Especificación del formato: https://github.com/RubenTorney/tarkh/blob/main/docs/TARKH-FORMAT.md
- Paper de calidad: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Modelo relacionado Qwen4-35B-A3B-Tarkh-Mobile-v2: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2
- Modelo relacionado Inkling-2-Mini-Tarkh-Mobile-v2: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile-v2
