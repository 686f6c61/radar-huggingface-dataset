# RTorney/MiniCPM-o-5_5-Tarkh-Mobile-v2

## Resumen

MiniCPM-o 5.5 Tarkh Mobile v2 es una familia de cuantizaciones de cuatro niveles (v2-S, v2-M, v2-L HQ y v2-XL HQ) del modelo multimodal openbmb/MiniCPM-o-5_5, publicada por Ruben Torney (RTorney) dentro del proyecto Tarkh. El objetivo es llevar un backbone LLM MoE disperso de 34.660B parámetros a dispositivos de borde —móviles Android e iOS, Raspberry Pi 5 y portátiles— sin podar ninguno de los 256 expertos enrutados por capa (0% de poda), mediante un formato propietario llamado TARKH001 que combina cuantización vectorial 4D-VQ, TVQ con Hessian-LDLQ y trellis partido T5/T6.

La familia cubre desde 7.58 GiB (v2-S, 1,88 bpw) hasta 22.66 GiB (v2-XL HQ, 5,62 bpw), frente a los 64.56 GiB del backbone en BF16 oficial. La relevancia inmediata es que el nivel v2-L HQ (13.93 GiB) y el v2-XL HQ (22.66 GiB) se sitúan en tamaño por debajo de los GGUF Q4_K_M (19.71 GiB) y Q8_0 (34.36 GiB) respectivamente, con métricas de calidad publicadas por el autor, y los niveles pequeños incorporan un drafter DSpark-Q4 de 269.6 MiB para decodificación especulativa con paridad codiciosa.

El paquete incluye además visión Q8_0-Pad32 de 568.3 MiB y una librería de ejecución propia (`trellis`) con pesos preempaquetados para ARM64 (NEON/SDOT/i8mm) y x86-64 (AVX2+FMA). El repositorio ocupa 89.1 GB e incluye los cuatro niveles más los componentes auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone LLM MoE disperso híbrido: 30 capas Gated DeltaNet + 10 capas Full Attention; 40 capas en total |
| Parametros totales | 34.660B en el backbone LLM; 35.945B incluyendo visión, audio, TTS y T2W; metadatos del Hub para el tensor principal: 553.981.792 |
| Parametros activos | No disponible (el autor indica 256 expertos enrutados por capa + 1 experto compartido, sin detallar cuántos se activan por token) |
| Longitud de contexto | 262K nativo |
| Tipos de cuantizacion | TARKH001: 4D-VQ con `k=6` y escalado Zipf por niveles (v2-S); TVQ (v2-M); 100% TVQ + Plain8-LDLQ (v2-L HQ); T6/T5 Split-Trellis + Plain8-LDLQ (v2-XL HQ). Visión: Q8_0-Pad32. Drafter: DSpark-Q4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | TARKH001 (librería `trellis`); empaquetado específico para ARM64 y x86-64 |

Presupuestos de tamaño y precisión por nivel:

| Nivel | Tamano | bpw | Compresion vs BF16 (64.56 GiB) | Compresion vs Q8_0 (34.36 GiB) | Compresion vs Q4_K_M (19.71 GiB) |
|---|---|---|---|---|---|
| v2-S | 7.58 GiB (8.14 GB) | 1.88 | 8.51x | 4.53x | 2.60x |
| v2-M | 9.05 GiB (9.72 GB) | 2.24 | 7.13x | 3.80x | 2.18x |
| v2-L HQ | 13.93 GiB (14.96 GB) | 3.45 | 4.63x | 2.47x | -29.3% |
| v2-XL HQ | 22.66 GiB (24.33 GB) | 5.62 | 2.85x | -34.1% | - |

## Arquitectura y entrenamiento

El modelo base MiniCPM-o-5_5 emplea un backbone LLM de tipo mixture-of-experts disperso con 40 capas: 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención completa. Cada capa dispone de 256 expertos enrutados más un experto compartido. Esta combinación híbrida busca reducir el coste de atención en contextos largos (262K tokens nativos) manteniendo capacidad de recuperación en las capas de atención completa. El checkpoint completo asciende a 35.945B parámetros al incluir los módulos de visión, audio, TTS y texto-a-videollamada (T2W); el backbone LLM aislado suma 34.660B.

La aportación de Tarkh Mobile v2 no es un reentrenamiento, sino una recompresión del checkpoint BF16 oficial (milestones de 66.95 GiB / 71.89 GB en 1.721 tensores). El formato TARKH001 combina cuantización vectorial 4D-VQ, TVQ con descomposición Hessian-LDLQ con permutación RHT y trellis partido T5/T6 con un núcleo Plain8-LDLQ, reservando los tensores de mayor sensibilidad a mayor precisión. El autor declara 0% de tensores en 4 bits en v2-XL HQ y 0% de poda de expertos en todos los niveles. Adicionalmente se publican un drafter DSpark-Q4 (269.6 MiB, parámetros k=3 y pmin=0.55, paridad codiciosa bit-exacta verificada en los cuatro niveles) y un módulo de visión Q8_0-Pad32 de 568.3 MiB. No se indica en la información disponible si el modelo base recibió RLHF, DPO u otro tipo de alineación.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento extendido en el modelo base.
- Generación de código: el autor reporta métricas de HumanEval sobre los niveles cuantizados (97.11% de Top-1 teacher-forced en v2-L HQ, 136/164 = 82.93% en rollouts cerrados del mismo nivel).
- Matemáticas: GSM8K y MATH-500 evaluados en rollouts de temperatura 0.
- Visión: módulo Q8_0-Pad32 con OCR verificado (2/2 en el nivel v2-XL HQ) y soporte de entrada de vídeo en directo.
- Audio y voz: el checkpoint base incluye componentes de audio, TTS y texto-a-videollamada (T2W); el autor reporta 238 ms de latencia de voz y 271 ms de barge-in en Galaxy S24 Ultra.
- Full-duplex: conversación interactiva con interrupción del usuario (barge-in) y entrada de vídeo continua.
- Tool calling y function calling: BFCL v4 Live evaluado (99/120 = 82.5% en v2-L HQ); 20/20 en pruebas JSON/Tool de v2-XL HQ.
- Seguimiento de instrucciones: 19/20 en IFEval (v2-XL HQ).
- Contexto largo: verificaciones a 8K, 32K y 64K (3/3 en v2-XL HQ y v2-L HQ), y escalado hasta 128K en Raspberry Pi 5.
- Decodificación especulativa con el drafter DSpark-Q4 (k=3, pmin=0.55).
- Ejecución solo en CPU para ARM64 (NEON/SDOT/i8mm) y x86-64 (AVX2+FMA).

## Casos de uso

- Asistentes de voz full-duplex en móvil: el modelo base incluye TTS, entrada de audio y soporte de barge-in; con los niveles v2-S/v2-M (7.58–9.05 GiB) cabe en teléfonos de 12 GB como Galaxy S24 Ultra o iPhone 17 Pro, con latencias de 238 ms de voz y 271 ms de barge-in reportadas por el autor.
- Análisis de vídeo en directo en Raspberry Pi 5: el nivel v2-S reporta 629 ms de latencia de vídeo en directo sobre Pi 5 con 16 GB gracias al módulo de visión Q8_0-Pad32 y a la ausencia de GPU.
- Atención al cliente con contexto largo: los 262K tokens nativos permiten arrastrar historiales extensos o documentación de producto; el autor valida contextos de 8K, 32K y 64K (3/3) y hasta 128K en Pi 5.
- Copiloto de código en portátil de 16 GB: el nivel v2-L HQ (13.93 GiB, 3.45 bpw) obtiene 136/164 (82.93%) en HumanEval según el autor, lo que permite ejecutar generación de código local sin GPU dedicada en portátiles con 16 GB de RAM.
- Agentes con tool calling en producción: BFCL v4 Live 99/120 (82.5%) y 20/20 en pruebas JSON/Tool del nivel v2-XL HQ, suficiente para pipelines de agente con llamadas a funciones encadenadas sobre CPU x86-64 con AVX2.
- Despliegue en estaciones de trabajo sin GPU: v2-XL HQ (22.66 GiB) está pensado para workstations y Macs de 24–32 GB, con 97.87% de Top-1 teacher-forced y PPL 4.045 frente a 4.029 del BF16 oficial.
- Inferencia en dispositivos Android/iOS sin GPU: los pesos están preempaquetados para ARM64 con NEON/SDOT/i8mm, lo que permite ejecución íntegra en CPU en apps nativas.
- Generación especulativa de baja latencia: el drafter DSpark-Q4 añade 269.6 MiB y decodificación especulativa con paridad codiciosa verificada, útil en entornos donde la latencia percibida es crítica (voz, agentes síncronos).

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor (auditoría Tarkh v2.5). Se presentan tal cual, sin conversión ni ajuste.

Drift teacher-forced a 1 paso (20.480 tokens reservados):

| Metrica | v2-XL HQ (22.66 GiB) | v2-L HQ (13.93 GiB) | BF16 oficial |
|---|---|---|---|
| Top-1 global 1-paso | 97.87% | 95.05% | referencia |
| Top-1 HumanEval Code | 98.89% | 97.11% | no disponible |
| Top-1 MATH-500 | 98.09% | no disponible | no disponible |
| Top-5 global 1-paso | 99.94% | 99.82% | no disponible |
| FKL | 0.01131 (P95 0.0256) | 0.04054 | no disponible |
| PPL | 4.045 (+0.42%) | no disponible | 4.029 |
| Flips HC90 | 2/13.803 (0.014%) | no disponible | referencia |

Rollouts cerrados (temp=0, seed=42) por nivel y referencia:

| Benchmark | v2-XL HQ | v2-L HQ | v2-S | Q8_0 oficial |
|---|---|---|---|---|
| Grande total (484) | no disponible | 388/484 (80.17%) | 4,75 pp por debajo de v2-L (p=0.0044) | 385/484 (79.55%) |
| HumanEval | no disponible | 136/164 (82.93%) | no disponible | no disponible |
| GSM8K | 88/100 (88.0%) | 90/100 (90.0%) | no disponible | no disponible |
| MATH-500 L3-L5 | 25/60 (41.67%) | 24/60 (40.0%) | no disponible | 24/60 |
| BFCL v4 Live | no disponible | 99/120 (82.5%) | no disponible | no disponible |
| JSON/Tool | 20/20 | no disponible | no disponible | no disponible |
| IFEval | 19/20 | no disponible | no disponible | no disponible |
| OCR con visión Pad32 | 2/2 | no disponible | no disponible | no disponible |
| Contexto largo 8K/32K/64K | 3/3 | 3/3 | no disponible | no disponible |

Comparaciones estadísticas declaradas: v2-L HQ frente a Q8_0 oficial, McNemar p = 0.7428 (+0.62 pp), descrito como paridad estadística; v2-XL HQ frente a Q8_0, p = 0.1214.

Rendimiento en silicio real declarado por el autor: Galaxy S24 Ultra con v2-S, 25.4 t/s, 629 ms de vídeo en directo, 271 ms de barge-in y 238 ms de voz; Raspberry Pi 5 con v2-S, 28.9 t/s degradando a 23.4 t/s a 128K de contexto.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según el nivel: v2-S 7.58 GiB (8.14 GB); v2-M 9.05 GiB (9.72 GB); v2-L HQ 13.93 GiB (14.96 GB); v2-XL HQ 22.66 GiB (24.33 GB). Añadir 568.3 MiB para el módulo de visión Q8_0-Pad32 y 269.6 MiB para el drafter DSpark-Q4 si se activan.
- Objetivos declarados: v2-S y v2-M para teléfonos de 12 GB (Galaxy S24 Ultra, iPhone 17 Pro) y Raspberry Pi 5 de 16 GB; v2-L HQ para dispositivos de 16 GB, Raspberry Pi 5 y portátiles; v2-XL HQ para workstations y Macs de 24–32 GB.
- GPU: el modelo está empaquetado para ejecución en CPU (ARM64 con NEON/SDOT/i8mm, x86-64 con AVX2+FMA). La model card no especifica requisitos de GPU ni modelos recomendados (A100, H100, RTX 4090); el autor menciona compatibilidad con Vulkan híbrido para el nivel v2-L HQ en dispositivos de 16 GB.
- Cabe en GPU de consumo: no disponible como dato explícito; no se documentan pruebas con GPU de consumo en la información proporcionada.
- Opciones de despliegue: librería `trellis` y repositorio `RubenTorney/tarkh` (formato TARKH001). La model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI; el formato no es GGUF pese a las etiquetas del Hub.
- Latencia y throughput declarados: 25.4 t/s en Galaxy S24 Ultra (v2-S); 28.9 t/s a contexto corto y 23.4 t/s a 128K en Raspberry Pi 5 (v2-S); 629 ms de vídeo en directo, 271 ms de barge-in y 238 ms de voz en S24 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 Tarkh Mobile v2-XL HQ | 34.66B en backbone MoE (0% poda) | 262K | 22.66 GiB | Apache-2.0 | T6/T5 Split-Trellis + Plain8-LDLQ; 97.87% Top-1 1-paso |
| MiniCPM-o 5.5 Tarkh Mobile v2-L HQ | 34.66B en backbone MoE (0% poda) | 262K | 13.93 GiB | Apache-2.0 | 100% TVQ + Plain8; 388/484 en rollouts cerrados |
| MiniCPM-o 5.5 GGUF Q8_0 (oficial) | 34.66B en backbone MoE | 262K | 34.36 GiB | Apache-2.0 | 385/484 en rollouts cerrados; McNemar p=0.7428 frente a v2-L HQ |
| MiniCPM-o 5.5 GGUF Q4_K_M (oficial) | 34.66B en backbone MoE | 262K | 19.71 GiB | Apache-2.0 | 24/60 en MATH-500 L3-L5; v2-XL HQ lo supera con 25/60 |
| MiniCPM-o 5.5 BF16 oficial | 35.945B totales / 34.66B backbone | 262K | 66.95 GiB (71.89 GB) | Apache-2.0 | Referencia de precisión; PPL 4.029 |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (MoE híbrido multimodal de ~35B con cuantización propietaria para borde); las alternativas son variantes del mismo modelo base.

## Limitaciones y advertencias

- Los benchmarks y las métricas de drift proceden de la auditoría del propio autor del modelo; no consta replicación independiente en la información disponible.
- El formato TARKH001 es propietario y requiere la librería `trellis`; no es compatible con ecosistemas estándar (llama.cpp, vLLM, Ollama, TGI) según lo documentado, lo que limita la portabilidad a otras herramientas.
- Idiomas soportados: no disponible. La evaluación multilingüe no está documentada, por lo que no hay garantía de calidad fuera del inglés en los benchmarks.
- Los benchmarks reportados son mayoritariamente en inglés (HumanEval, GSM8K, MATH-500, BFCL, IFEval); el comportamiento en castellano no está verificado.
- El nivel v2-S (1,88 bpw) presenta una caída declarada de 4,75 pp frente a v2-L HQ en la puntuación global de capacidad (p=0,0044), por lo que no es adecuado para tareas de razonamiento matemático o código de alta exigencia.
- El repositorio ocupa 89,1 GB al incluir los cuatro niveles y los módulos auxiliares; el almacenamiento necesario durante la descarga supera ampliamente el de un único nivel.
- La cuantización 4D-VQ/TVQ introduce degradación acumulada en generaciones largas; el autor reporta 0 errores y 0 bucles en las pruebas de rollouts, pero la evaluación se limita a los tamaños de prueba indicados (20 a 164 ítems por benchmark).
- Los metadatos del Hub indican 553.981.792 parámetros de pesos completos, una cifra muy inferior a los 34.660B declarados en la model card; esta discrepancia debe verificarse antes de integrar el modelo en pipelines que dimensionen memoria a partir de los metadatos.
- Licencia Apache-2.0 en el modelo base y en esta cuantización; no se documentan restricciones adicionales de uso comercial del formato o de la librería `trellis` en la información disponible.
- Riesgo de alucinación: no se reportan evaluaciones específicas de veracidad o calibración; aplicar las precauciones habituales de un LLM de 34.66B con cuantización agresiva.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/MiniCPM-o-5_5-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio Tarkh: https://github.com/RubenTorney/tarkh
- Sitio del autor: https://rubentorney.com
- Activos gráficos de auditoría incluidos en el repositorio: `./assets/tarkh_v25_minicpm_o55_4tier_l_xl.svg`, `./assets/tarkh_v25_minicpm_o55_live_duplex_r2b.svg`, `./assets/tarkh_v25_minicpm_o55_ram_and_dflash2.svg`
