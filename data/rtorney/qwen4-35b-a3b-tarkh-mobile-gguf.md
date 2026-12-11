# RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF

## Resumen

Qwen4-35B-A3B-Tarkh-Mobile-GGUF es una distribución cuantizada y optimizada para dispositivos móviles del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el desarrollador independiente RTorney bajo el paraguas del proyecto Tarkh. El objetivo es permitir la ejecución nativa de un modelo híbrido MoE de aproximadamente 35 000 millones de parámetros (39 401 452 672 parámetros reales según safetensors) con capacidades de visión en teléfonos Android de 12-16 GB de RAM y en una Raspberry Pi 5 de 16 GB, sin necesidad de root ni de servidores externos.

La distribución combina cuantizaciones GGUF agresivas (Q4Core, SymQ2, Q2) con poda de expertos selectiva (0 %, 50 % y 62,5 % de los 256 expertos originales) y kernels específicos para ARM64 con extensión i8mm, además de un motor propio denominado quanta_core v6.3. Incorpora decodificación especulativa mediante un drafter MTP (Multi-Token Prediction) de séptima generación, soporte de visión nativo a través de un proyector ViT, y compatibilidad con llama.cpp y Vulkan.

Su relevancia actual radica en que demuestra que un modelo de clase 35B con mezcla de expertos, visión y contexto largo puede ejecutarse de forma interactiva (15-32 tokens por segundo en un Galaxy S24 Ultra) en hardware de consumo, algo reservado hasta hace poco a GPUs dedicadas. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque las optimizaciones del proyecto Tarkh merecen una revisión de sus propios términos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet, MTP y visión nativa (ViT) |
| Parámetros totales | 39 401 452 672 (≈35B nominales, 39,4B reales) |
| Parámetros activos | A3B (≈3 000 millones activos por token, según denominación del modelo base) |
| Longitud de contexto | Hasta 64K verificado en la variante 96E; contexto nativo del modelo base no disponible |
| Tipos de cuantización | IQ4XS-Q4Core-SymQ2-PerBlockPV, BF16-BalREAP-Q4Core-SymQ2, Q4Core-Q2, Q2 (variantes GGUF) |
| Idiomas soportados | No disponible (la app Tarkh soporta 16 idiomas de interfaz, no necesariamente el modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención con Gated DeltaNet (una variante de atención lineal con estado recurrente) y capas de mezcla de expertos (MoE) con 256 expertos enrutados. La distribución Tarkh conserva esta arquitectura pero aplica poda selectiva de expertos (REAP balanceado) en las variantes de 96 y 128 expertos, reduciendo el peso en disco y RAM a costa de una pérdida de perplejidad medible (de PPL 9,71 en la variante 256E sin podar a PPL 12,78 en la 96E-Turbo).

El entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no está detallado en la información proporcionada. La innovación destacable de esta distribución es el motor quanta_core v6.3, que implementa kernels densos y MoE de una sola pasada con i8mm para ARM64, una caché LRU de expertos en RAM, bloqueo Vulkan KGSL (`--vk-lock`), sesgo de expertos calientes (`--moe-hot-bias`) y sincronización de KV de prompt MTP en el servidor HTTP. Incluye además un drafter MTP de 7.ª generación (Dec7) que acelera la decodificación especulativa con tasas de aceptación del 85,7-87,5 % en Raspberry Pi 5.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 64K en variantes seleccionadas).
- Razonamiento y matemáticas: la model card reporta mejoras del +59,7 % en tareas de matemáticas con `--moe-hot-bias 0.50` en SSE en vivo.
- Generación de código: +38,2 % en tareas Python según las pruebas del autor.
- Visión nativa: codificador ViT que procesa imágenes de 256×256 en 2,93 s en Raspberry Pi 5.
- Decodificación especulativa MTP (Multi-Token Prediction) con drafter dedicado y tasas de aceptación verificadas.
- Salida JSON exacta (K=8) para integración estructurada.
- Servidor HTTP con SSE (Server-Sent Events) integrado en la app Tarkh.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible explícitamente, aunque el ecosistema Tarkh incluye un repositorio Tarkh-Agent-Mobile.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en Android: el modelo se ejecuta íntegramente en un Galaxy S24 Ultra de 12 GB sin conexión, gestionando conversaciones multi-turno con 16-17 tok/s en la variante 256E sin podar, adecuado para entornos sin conectividad o con requisitos de privacidad estrictos.
- Procesamiento de documentos con visión en Raspberry Pi 5: el codificador ViT nativo permite extraer información de imágenes y documentos escaneados en 2,93 s por imagen de 256×256, útil para digitalización de archivos en dispositivos de bajo consumo.
- Generación de código asistida en movilidad: la variante 96E-Turbo alcanza 22-32 tok/s con MTP, lo que permite autocompletado y generación de fragmentos Python en un teléfono, con salida JSON exacta para integrarse en herramientas de desarrollo.
- Automatización de respuestas estructuradas: la capacidad de salida JSON exacta (K=8, 100 % exacta en las pruebas) lo hace adecuado para pipelines que requieren respuestas parseables, como extracción de entidades o clasificación.
- Servidor HTTP local para prototipado: la app Tarkh expone un servidor HTTP con SSE y sincronización de KV de prompt, permitiendo desplegar el modelo como endpoint local en una red doméstica o de laboratorio sin GPU.
- Investigación en eficiencia de modelos: las variantes con distintos niveles de poda (0 %, 50 %, 62,5 %) y cuantización permiten estudiar el compromiso entre calidad (PPL 9,71-12,78) y velocidad en hardware ARM, útil para trabajos académicos sobre compresión de MoE.
- Despliegue en GPU de consumo: la variante 128E-Q2 cabe en GPUs de 8 GB y alcanza 132,6 tok/s (168,0 con MTP) y 4 546 tok/s en pp2048 sobre una RTX 3090, adecuada para inferencia local en estaciones de trabajo.

## Benchmarks y rendimiento

Resultados verificados por el autor con quanta_core v6.3 (no son benchmarks estándar tipo MMLU o HumanEval, sino mediciones de velocidad y calidad de la propia distribución):

| Plataforma / variante | Throughput | TTFT | Calidad |
|---|---|---|---|
| Galaxy S24 Ultra (12 GB), 256E-Unpruned, CLI B=1 | 17,83 tok/s | — | 8,9/10 live |
| Galaxy S24 Ultra, 256E-Unpruned, JSON K=8 SSE | 16,30 tok/s | 0,18 s | 100 % exacto |
| Galaxy S24 Ultra, 256E-Unpruned, Python SSE | 16,68 tok/s (+38,2 %) | — | — |
| Galaxy S24 Ultra, 256E-Unpruned, Math SSE | 17,06 tok/s (+59,7 %) | — | — |
| Galaxy S24 Ultra, 96E-Turbo, pp128 | 67,02 tok/s | — | — |
| Galaxy S24 Ultra, 96E-Turbo, CLI MTP | 32,34 tok/s | — | 85,7 % acc |
| Galaxy S24 Ultra, 96E-Turbo, SSE DFlash2 | 25,73 tok/s | 0,14 s | — |
| Raspberry Pi 5 (16 GB), 256E-Unpruned, CLI | 15,20 tok/s | — | 87,5 % MTP acc |
| Raspberry Pi 5, 256E-Unpruned, SSE | 14,41 tok/s | 0,32 s | — |
| Raspberry Pi 5, 96E-Turbo | 13,10 tok/s | — | — |
| RTX 3090, 128E-Q2, pp2048 | 4 546 tok/s | — | — |
| RTX 3090, 128E-Q2, generación | 132,6 tok/s (168,0 MTP) | — | — |

Calidad de perplejidad por variante: 256E-Q2 PPL 9,71 / KLD 0,472; 128E-Q2 PPL 10,91 / KLD 0,651; 128E-Turbo PPL 11,25 / KLD 0,689; 96E-Turbo PPL 12,78 / KLD 0,850. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: desde 3,53 GiB (96E-Turbo en Pi 5) hasta 10,90 GiB (256E-Q2) en RAM activa; en disco, de 10,10 a 21,63 GB según variante.
- Smartphones Android: 12-16 GB de RAM sin root (verificado en Galaxy S24 Ultra de 12 GB); requiere ARM64 con extensión i8mm.
- Raspberry Pi 5: 16 GB de RAM, CPU Cortex-A76 a 2,4 GHz; variante 256E-Unpruned verificada.
- GPUs de consumo: variante 128E-Q2 cabe en GPUs de 8 GB (RTX 3070/4060 Ti); variante 256E-Q2 requiere 12-16 GB de VRAM.
- GPUs profesionales: RTX 3090 verificada con 132,6 tok/s; A100/H100 no reportadas pero compatibles con llama.cpp.
- Opciones de despliegue: llama.cpp (motor principal), app Tarkh v1.3.1 (APK ARM64 de 19,68 MB), servidor HTTP integrado con SSE, Vulkan con bloqueo KGSL, escritorio Rust de 700 KB.
- Latencia: TTFT de 0,14-0,32 s en móvil y Pi 5; throughput de 13-32 tok/s en ARM y 132-168 tok/s en RTX 3090.
- Drafters MTP opcionales: 245,7 MiB (móvil) y 461,7 MiB (Pi 5), con tasas de aceptación del 85,7-87,5 %.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen4-35B-A3B-Tarkh-Mobile (esta ficha) | 39,4B totales / ~3B activos | Hasta 64K verificado | Apache 2.0 | MoE híbrido con visión, optimizado para ARM64 y móvil |
| Qwen4-35B-A3B (base) | 39,4B totales / ~3B activos | No disponible | Apache 2.0 | Modelo original sin cuantización móvil ni poda |
| MiniCPM5-15B-A2.5B-Tarkh-Mobile | 15B totales / 2,5B activos | No disponible | No disponible | Alternativa más pequeña del mismo autor, también para móvil |
| Nanbeige4.3-3B-Tarkh-Boost | 3B | No disponible | No disponible | Modelo denso pequeño del mismo ecosistema Tarkh |

La comparativa con modelos de otros autores (Llama, Mistral, Gemma) no está disponible en la información proporcionada. La ventaja diferencial de esta distribución frente al modelo base es la ejecución en hardware ARM de consumo con pérdida de calidad controlada y medible.

## Limitaciones y advertencias

- La poda de expertos (50 % y 62,5 %) degrada la calidad de forma medible: la perplejidad sube de 9,71 a 12,78 y el KLD de 0,472 a 0,850 entre la variante sin podar y la Turbo.
- Las cifras de rendimiento y calidad (8,9/10 live, +38,2 % en Python, etc.) son mediciones del propio autor con su motor quanta_core, no benchmarks independientes ni estándar; deben tomarse con cautela.
- El modelo base Qwen4-35B-A3B es reciente y su comportamiento en tareas estándar (MMLU, HumanEval) no está verificado en esta información.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se reportan evaluaciones específicas de factualidad.
- Idiomas soportados por el modelo no documentados; la app soporta 16 idiomas de interfaz, lo que no garantiza calidad multilingüe del modelo.
- La licencia Apache 2.0 cubre el modelo base, pero las optimizaciones, la app Tarkh y los drafters MTP son obra del autor y podrían tener términos adicionales no especificados en la información disponible.
- Requiere hardware ARM64 con i8mm para el rendimiento reportado; en otros dispositivos el rendimiento puede degradarse notablemente.
- El contexto verificado de 64K solo aplica a la variante 96E; otras variantes no documentan su contexto máximo.
- El repositorio ocupa 92,4 GB, lo que exige espacio de almacenamiento considerable para descargar todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub Tarkh: https://github.com/RubenTorney/tarkh
- Releases (APK v1.3.1): https://github.com/RubenTorney/tarkh/releases/latest
- Documentación de la app (16 idiomas): https://github.com/RubenTorney/tarkh/blob/main/docs/APP-GUIDE.md
- Servidor de cómputo USB-C/Bluetooth: https://github.com/RubenTorney/tarkh/blob/main/docs/USB-COMPUTE-SERVER.md
- Nanbeige4.3-3B Tarkh Boost: https://huggingface.co/RTorney/Nanbeige4.3-3B-Tarkh-Boost-GGUF
- Tarkh-Agent-Mobile (10+ familias): https://huggingface.co/RTorney/Tarkh-Agent-Mobile-GGUF
- MiniCPM5-15B-A2.5B Tarkh Mobile: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Inkling-2-Mini (128K): https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
