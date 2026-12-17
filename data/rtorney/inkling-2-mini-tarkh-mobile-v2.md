# RTorney/Inkling-2-Mini-Tarkh-Mobile-v2

## Resumen

Inkling-2-Mini-Tarkh-Mobile-v2 es una cuantización multinivel del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario RTorney. Se trata de un MoE de razonamiento con arquitectura de transformer en bucle (looped transformer): 24 capas físicas que se ejecutan como 48 capas lógicas mediante un bucle de 3× sobre el bloque central, con 128 expertos enrutados y enrutamiento exacto K=8, sin poda de expertos (0% pruned). El modelo total tiene 26,07B parámetros.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una redistribución de precisión orientada a inferencia local en dispositivos sin GPU dedicada: móviles ARM64 (Android/iOS), Raspberry Pi 5 y portátiles x86-64. El autor distribuye tres niveles de cuantización (S, M y L) en un único repositorio, más un borrador especulativo compartido (dflash2), todo en el formato propietario TARKH001 del motor Tarkh, un motor de inferencia C++20 de código abierto.

El contexto, los idiomas soportados y la mayoría de los detalles de entrenamiento del modelo base no están disponibles en la información proporcionada; esta ficha se centra en lo que sí está documentado: cuantización, tamaños, requisitos de memoria y métricas de calidad declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (24 capas físicas → 48 lógicas, bucle 3× en bloque central) |
| Parametros totales | 26,07B (26,1B según el autor) |
| Parametros activos | No disponible (enrutamiento K=8 sobre 128 expertos, sin dato de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TVQ4, TVQ2.5, TVQ2, TVQ1.5 (formato TARKH001); tres niveles: S (1,91 bpw), M (2,18 bpw), L (3,08 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (TARKH001, vector-trellis preempaquetado para ARM64 NEON/SDOT/i8mm y x86-64 AVX2); borrador especulativo en `.pack` (DFLASH-2) |

## Arquitectura y entrenamiento

El modelo base es un MoE de razonamiento con transformer en bucle: 24 capas físicas que se recorren tres veces en el bloque central para producir 48 capas lógicas. Conserva los 128 expertos enrutados con enrutamiento exacto K=8 y no aplica poda alguna (0% pruned). Los 26,07B parámetros se reparten en 24,46B en expertos MoE (93,8%), 644M en atención y proyecciones compartidas (2,5%) y 463M en la cabeza LM (1,8%).

La cuantización no es uniforme: el autor aplica TVQ4 a los 24 bloques de atención y a `lm_head`, mantiene en BF16/FP32 los controladores de bucle, compuertas de mensaje, routers y RMSNorms, y asigna precisión variable a los expertos según su impacto. El nivel S usa TVQ2 (7,42B) y TVQ1.5 (17,04B) con 100% de instrucciones de un registro `vqtbl1q_s8`; el nivel M usa TVQ2 en todos los expertos; el nivel L usa TVQ4 (6,56B) y TVQ2.5 (17,90B) sin `vqtbl4q_s8`. El borrador especulativo dflash2 es un bloque de difusión paralelo de 5 capas con lista corta multilingüe de 16K, verificado de forma matemáticamente sin pérdida. No hay información disponible sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo bucle (48 capas lógicas con 24 físicas).
- Soporte de decodificación especulativa sin pérdida mediante el borrador DFLASH-2 compartido entre los tres niveles.
- Inferencia en CPU sin GPU dedicada: ARM64 (NEON, SDOT, i8mm), x86-64 (AVX2), Android, iOS, macOS, Linux y Raspberry Pi 5.
- Ejecución 100% residente en RAM en equipos de 16 GB (niveles S, M y L); en dispositivos de 8–12 GB se activa automáticamente el Quanta Hot-Expert RAM Pool con 0% de pérdida de calidad.
- Capacidades multilingües: el borrador especulativo incluye una lista corta multilingüe de 16K, pero el modelo base no documenta idiomas soportados en la información disponible.
- Tool calling, function calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en smartphone de gama alta (12–16 GB): el nivel M (6,63 GiB) o S (5,79 GiB) cabe residente en RAM y permite generar texto sin conexión ni GPU dedicada, con latencia adecuada para chat y resúmenes.
- Inferencia en Raspberry Pi 5 (8 GB y 16 GB): el nivel S a 6,02–6,58 tok/s y el nivel L a 5,84 tok/s permiten desplegar un asistente de texto local en un dispositivo de bajo consumo, útil para prototipos de edge AI y automatización doméstica.
- Procesamiento de documentos en portátiles x86-64 sin GPU: el nivel L (9,36 GiB, 98,75% de la calidad BF16) es adecuado para tareas de resumen, extracción y clasificación en equipos con 16 GB de RAM.
- Evaluación de cuantizaciones en pipelines de investigación: al incluir los tres niveles en un mismo repositorio, permite comparar calidad frente a tamaño (69,72% en S, 69,54% en M, 74,02% en L sobre la suite de 4.579 ítems) sin cambiar de repositorio.
- Despliegue en aplicaciones Android/iOS con el motor Tarkh: el formato preempaquetado para NEON/SDOT/i8mm evita conversiones en tiempo de ejecución y simplifica la integración en apps móviles.
- Generación de código en entornos con restricciones de privacidad: con HumanEval 57,93% en el nivel M, es viable para autocompletado y generación de fragmentos en dispositivos donde no se permite enviar código a la nube.
- Razonamiento matemático básico en edge: con GSM8K 76,50% en el nivel M, puede usarse para resolución de problemas aritméticos en asistentes educativos offline.

## Benchmarks y rendimiento

Datos declarados por el autor sobre una suite de 4.579 ítems y métricas de perplejidad (WT2):

| Metrica | Tier S (5,79 GiB) | Tier M (6,63 GiB) | Tier L (9,36 GiB) | Referencia BF16 (21,30 GiB) |
|---|---|---|---|---|
| Media de 4 benchmarks | 69,72% | 69,54% | 74,02% | No disponible |
| WT2 (perplejidad) | 8,105 | No disponible | 7,405 | No disponible |
| GSM8K | No disponible | 76,50% | No disponible | No disponible |
| HumanEval | No disponible | 57,93% | No disponible | No disponible |
| MMLU | No disponible | No disponible | 79,74% | No disponible |
| TC16 | No disponible | 14/16 (87,5%) | No disponible | No disponible |
| Tokens/s en Raspberry Pi 5 | 6,02–6,58 | No disponible | 5,84 | No disponible |

El autor compara el nivel L con `UD-IQ2_XXS` (73,03%, +0,99 pp a favor de L) y con `UD-Q4_K_M` (ahorro de 6,11 GiB). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 5,79 GiB (S), 6,63 GiB (M), 9,36 GiB (L), más 210 MiB para el borrador especulativo compartido.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU sin GPU dedicada (ARM64 y x86-64).
- Cabe en GPU consumer: no disponible (el formato TARKH001 está orientado a CPU; no se documenta soporte CUDA).
- Dispositivos objetivo: smartphones de 8–12 GB (S), 12 GB (M), 16 GB (L); Raspberry Pi 5 de 8 GB y 16 GB; portátiles y Macs con 16 GB.
- Opciones de despliegue: motor Tarkh v2.0/v2.0.1+ y v2.1+ (C++20), app móvil Android e iOS Beta, compañero de escritorio en Rust. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,02–6,58 tok/s (S) y 5,84 tok/s (L) en Raspberry Pi 5; benchmarks de Galaxy S24 Ultra y prefill multihilo de S/L anunciados para Tarkh v2.1.2, no disponibles aún.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Tarkh-Mobile-v2 (L) | 26,07B MoE | No disponible | 74,02% media 4-bench; MMLU 79,74% | Apache 2.0 | Hugging Face (RTorney) |
| Inkling-2-Mini BF16 (base) | 26,07B MoE | No disponible | 100% referencia (21,30 GiB) | No disponible | thinkingmachines/Inkling-2-Mini |
| UD-IQ2_XXS (cuantización GGUF del base) | 26,07B MoE | No disponible | 73,03% media 4-bench | No disponible | No disponible |
| RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2 | 35B MoE (A3B) | No disponible | No disponible | No disponible | Hugging Face (RTorney) |
| RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2 | 15B MoE (A2,5B) | No disponible | No disponible | No disponible | Hugging Face (RTorney) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo base no documenta tasas de alucinación.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles; el borrador especulativo menciona una lista corta multilingüe de 16K, pero no se detallan los idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (thinkingmachines/Inkling-2-Mini) no documenta su licencia en la información disponible; conviene verificar la licencia del base antes de uso comercial.
- Formato propietario: los pesos `.tarkh` solo son utilizables con el motor Tarkh; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Dependencia de versión del motor: el nivel v2 requiere Tarkh v2.0/v2.0.1+ y v2.1+; los niveles S y L están verificados en Raspberry Pi 5, pero los benchmarks de Galaxy S24 Ultra y el prefill multihilo de S/L no están disponibles hasta Tarkh v2.1.2.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de las métricas declaradas por el autor.
- El tamaño del repositorio (23,6 GB) incluye los tres niveles y el borrador; no es necesario descargarlo completo para usar un solo nivel.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Tarkh (GitHub): https://github.com/RubenTorney/tarkh
- Documentación y FAQ: https://github.com/RubenTorney/tarkh/blob/main/docs/FAQ.md
- Especificación del formato TARKH: https://github.com/RubenTorney/tarkh/blob/main/docs/TARKH-FORMAT.md
- Quality Paper v2: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Modelo relacionado (Qwen4-35B-A3B): https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2
- Modelo relacionado (MiniCPM5-15B-A2.5B): https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2
