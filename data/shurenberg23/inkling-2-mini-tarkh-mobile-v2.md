# shurenberg23/Inkling-2-Mini-Tarkh-Mobile-v2

## Resumen

Inkling-2-Mini-Tarkh-Mobile-v2 es una cuantización Mobile de Inkling-2-Mini, un modelo de lenguaje de arquitectura MoE con bucle (looped transformer) desarrollado originalmente por el autor. La ficha corresponde a una publicación de shurenberg23, cuyo modelo base es `thinkingmachines/Inkling-2-Mini`. El modelo cuenta con 26,07B parámetros totales (todos los 128 expertos enrutados intactos) y una arquitectura de 24 capas físicas que ejecutan 48 capas lógicas mediante un bucle triple del bloque central.

La cuantización se realiza en formato nativo `TARKH001` (vector-trellis), con tiers `S` (5,79 GiB), `M` (6,63 GiB) y `L` (9,36 GiB), diseñados para inferencia local sin GPU discreta en ARM64 (Android, iOS, Raspberry Pi 5), x86-64 y macOS. El objetivo es llevar un modelo de razonamiento MoE de escala media a móviles y edge devices con quantización adaptativa por componente y sin poda de expertos.

La relevancia actual radica en la combinación de un motor de inferencia en C++20 (Tarkh), un esquema de quantización por roles (TVQ1.5 a TVQ4) y la compatibilidad con decodificación especulativa sin pérdida mediante el borrador `dflash2`. La licencia es Apache-2.0. No se han publicado datos sobre idiomas soportados en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE looped transformer (24 capas físicas, 48 lógicas por bucle 3x del bloque central) |
| Parametros totales | 26,07B (0% podados, 128 expertos enrutados) |
| Parametros activos | no disponible (enrutamiento K=8 exacto; estimación no publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TARKH001 vector-trellis: TVQ4, TVQ2.5, TVQ2, TVQ1.5; tiers S (1,91 bpw), M (2,18 bpw) y L (3,08 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tarkh` (TARKH001), más drafter `.pack` (DFLASH-2) |

## Arquitectura y entrenamiento

La arquitectura es un MoE looped transformer: 24 capas físicas ejecutan 48 capas lógicas mediante una triple pasada del bloque central. Todos los 128 expertos enrutados se mantienen intactos, con enrutamiento exacto K=8 (0% de poda). Los componentes se cuantizan de forma diferenciada por rol: las 24 bloques de atención y `lm_head` reciben TVQ4; los controladores de bucle, message gates, routers y RMSNorms permanecen en BF16/FP32 exactos; y los expertos MoE (24,46B parámetros, 93,8% del total) reciben combos de TVQ2/TVQ1.5 en tier S, TVQ2 en tier M y TVQ4/TVQ2.5 en tier L.

El modelo incluye un borrador de decodificación especulativa `inkling2-mini-dflash2-tarkh-v2.pack` (210 MiB) de 5 capas con block-diffusion paralela y lista corta multilingüe de 16K, con verificación matemáticamente sin pérdida. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF/DPO.

## Capacidades

- Generación de texto con razonamiento multi-paso (reasoning looped).
- Resolución de problemas matemáticos (GSM8K reportado en tier M).
- Generación de código (HumanEval reportado en tier M).
- Enrutamiento MoE con 128 expertos y K=8.
- Decodificación especulativa sin pérdida con drafter DFLASH-2.
- Capacidades multilingües: el drafter incluye lista corta multilingüe de 16K, pero los idiomas del modelo base no están disponibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Inferencia local en smartphones Android/iOS: el tier S (5,79 GiB) cabe en 8-12 GB de RAM y se ejecuta 100% en CPU vía NEON/SDOT/i8mm, permitiendo asistentes locales sin conectividad.
- Raspberry Pi 5 como servidor edge: los tiers S, M y L caben en 8-16 GB de RAM (0 swap) con 5,8-6,6 tok/s, adecuado para automatizaciones domésticas o prototipos offline.
- Generación de código en entornos air-gapped: el modelo reporta HumanEval 57,93% en tier M, lo que permite autocompletado en máquinas sin GPU ni conexión a la nube.
- Resolución de problemas matemáticos locales: GSM8K 76,50% en tier M, útil para tutores o herramientas de cálculo en dispositivos sin GPU.
- Pipelines de CI/CD en runners ARM64/x86 sin GPU: la compatibilidad con AVX2 y NEON permite validar traducciones, resúmenes o refactorizaciones en hardware mínimo.
- Aplicaciones de privacidad por diseño: al residir todo en RAM local con cuantización TARKH, los datos no salen del dispositivo, apto para sectores con requisitos de confidencialidad.
- Evaluación de quantización adaptativa por roles: los tiers S/M/L permiten ajustar calidad-huella (69,72% a 74,02% en promedio de 4 benchmarks) según la memoria disponible del host.
- Decodificación especulativa sin pérdida en móviles: el drafter DFLASH-2 de 210 MiB acelera la generación manteniendo verificación exacta.

## Benchmarks y rendimiento

| Metrica / Tier | S (5,79 GiB) | M (6,63 GiB) | L (9,36 GiB) | BF16 (21,30 GiB) |
|---|---|---|---|---|
| Promedio 4 benchmarks (4.579 ítems) | 69,72% | 69,54% | 74,02% | 74,96% (implícito, L=98,75%) |
| MMLU | no disponible | no disponible | 79,74% | no disponible |
| GSM8K | no disponible | 76,50% | no disponible | no disponible |
| HumanEval | no disponible | 57,93% | no disponible | no disponible |
| TC16 | no disponible | 14/16 (87,5%) | no disponible | no disponible |
| WT2 (perplejidad) | 8,105 | no disponible | 7,405 | no disponible |
| Tokens/s en Raspberry Pi 5 | 6,02-6,58 | no disponible | 5,84 | no disponible |

## Requisitos de hardware

- VRAM/RAM: tier S 5,79 GiB, tier M 6,63 GiB, tier L 9,36 GiB (más 210 MiB del drafter). Diseñado para inferencia 100% en RAM sin swap en hosts de 16 GB.
- GPUs: no requiere GPU discreta; el formato está preparado para ARM64 (Android, iOS, Raspberry Pi 5) y x86-64 (AVX2).
- Consumer GPU: no aplica en el diseño; puede ejecutarse en CPU de portátiles consumer. No se recogen datos específicos de modelos de GPU.
- Despliegue: motor Tarkh v2.0/v2.0.1+/v2.1+ (C++20), con app Android, iOS Beta y compañero Rust Desktop. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,84-6,58 tokens/s en Raspberry Pi 5 según tier y configuración.
- Memoria en móviles de 8-12 GB: `quanta_core` activa Quanta Hot-Expert RAM Pool con bypass `::pread()` para expertos fríos, sin pérdida de calidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Tarkh Mobile v2 (este) | 26,07B (MoE) | no disponible | 69,72% (S) / 74,02% (L) promedio 4 benchmarks | Apache-2.0 | Hugging Face (shurenberg23) |
| Qwen4-35B-A3B-Tarkh-Mobile-v2 | 35B (MoE, A3B activos) | no disponible | no disponible | no disponible | Hugging Face (RTorney) |
| MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2 | 15B (MoE, A2,5B activos) | no disponible | no disponible | no disponible | Hugging Face (RTorney) |
| Inkling-2-Mini (base BF16) | 26,07B | no disponible | ~98,75% del tier L (referencia) | Apache-2.0 | Hugging Face (thinkingmachines) |

## Limitaciones y advertencias

- No se han publicado datos sobre idiomas soportados; la lista corta multilingüe del drafter no implica cobertura del modelo base.
- No hay informes de sesgos, alucinación ni evaluación de seguridad en la información disponible.
- La longitud de contexto no está disponible, lo que impide validar casos de uso con ventanas largas.
- Aunque la licencia es Apache-2.0, el uso comercial está permitido formalmente, pero no hay declaración explícita sobre restricciones adicionales del autor.
- Los benchmarks reportados son del propio autor de la quantización (suite de 4.579 ítems), sin re-evaluación independiente.
- El formato `.tarkh` es propietario del motor Tarkh; no es compatible con ecosistemas estándar como GGUF o safetensors, lo que limita su portabilidad.
- Los tiers S y M muestran calidad inferior al BF16 en ~4-5 puntos porcentuales; el tier L se aproxima al 98,75% del BF16.
- Soporte de tool calling y agentes no confirmado; no apto para pipelines de agentes sin verificación previa.
- El rendimiento en Raspberry Pi 5 (5,84-6,58 tok/s) puede ser insuficiente para aplicaciones interactivas en tiempo real.
- El repo ocupa 23,6 GB por incluir los tres tiers y el drafter; el usuario debe seleccionar un único archivo.

## Enlaces

- Hugging Face: https://huggingface.co/shurenberg23/Inkling-2-Mini-Tarkh-Mobile-v2
- Repositorio del motor Tarkh: https://github.com/RubenTorney/tarkh
- Documentación y FAQ: https://github.com/RubenTorney/tarkh/blob/main/docs/FAQ.md
- Especificación del formato TARKH: https://github.com/RubenTorney/tarkh/blob/main/docs/TARKH-FORMAT.md
- Paper de calidad: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Qwen4-35B-A3B-Tarkh-Mobile-v2: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2
- MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2
