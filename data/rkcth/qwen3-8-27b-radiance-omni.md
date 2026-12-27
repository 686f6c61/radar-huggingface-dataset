# rkcth/Qwen3.8-27B-Radiance-Omni

## Resumen

Qwen3.8-27B-Radiance-Omni es un proyecto de empaquetado y cuantización de Qwen/Qwen3.8-27B desarrollado por el usuario rkcth, distribuido como archivos únicos en formato propio `.omni` (versión 1.0). El objetivo no es crear un modelo nuevo, sino ofrecer una infraestructura de ejecución autocontenida que combina cuantización EXL3 e IQ8R con técnicas de compresión de caché KV (`i6-4r` e `i4r`), decodificación especulativa DFlash2 y un sistema de perfiles denominado HATS, pensado para desplegar un modelo multimodal de 27B en tarjetas gráficas de 16 y 32 GB.

La relevancia del proyecto reside en su enfoque de bajo nivel para el aprovechamiento de VRAM: el autor certifica un contexto usable de 47.064 tokens con una GPU de 15.360 MiB (Radeon R9700) y de hasta 202.656 tokens con una GPU de 32 GB, y publica métricas de calidad de cuantización basadas en KLD respecto a BF16. El repositorio incluye dos variantes principales (EXL3 3,50 bpw de ~14,4 GiB e IQ8R de ~30,9 GiB) con licencia Apache 2.0, aunque el modelo base y las herramientas asociadas presentan detalles incompletos en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; el paquete únicamente describe cuantización, caché KV y decodificación) |
| Parámetros totales | 27B (según el identificador del modelo base; no se desglosa) |
| Parámetros activos | no disponible |
| Longitud de contexto | Hasta 47.064 tokens en variante EXL3 16 GB y hasta 202.656 tokens en variante IQ8R 32 GB (cifras reportadas por el autor) |
| Tipos de cuantización | EXL3 3,50 bpw con QAD (variante 16 GB); IQ8R (variante 32 GB); caché KV asimétrica `i6-4r` y `i4r` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.omni` v1.0 (contenedor propio single-file); parches delta `.omnipatch` |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base Qwen/Qwen3.8-27B ni datos de entrenamiento (tokens, composición de dataset, RLHF/DPO o similares). Lo que sí detalla el autor es la capa de inferencia que envuelve a ese modelo base:

- **Cuantización EXL3 3,50 bpw con QAD** para la variante de 16 GB, con confirmación de KLD de 0,000048 (AMD) y 0,000061 (NVIDIA RTX PRO 6000 `sm_120`), y 6/6 en NIAH.
- **Cuantización IQ8R** para la variante de 32 GB, con KLD de 0,000042 frente a BF16 y +19,9 % de contexto alcanzado (202.656 tokens) con 6/6 en NIAH a 32K, 64K y 128K.
- **Caché KV asimétrica `i6-4r`** (y `i4r` en modo "tight-VRAM" para 16 GB) que permite ampliar el contexto efectivo sin exceder la VRAM disponible; se reporta un aumento del 90,88 % de contexto usable en la variante EXL3 (24.656 → 47.064 tokens).
- **DFlash2** como mecanismo de decodificación especulativa, integrado en la variante de 32 GB (`v7`) y presente en el paquete.
- **Sistema HATS** con cuatro perfiles por petición (`auto`, `auto_uncensored`, `prose_en`, `prose_de`), lo que sugiere capas de adaptación estilística o de comportamiento seleccionables en tiempo de inferencia.
- **Actualizadores delta `.omnipatch`** de 3,8 KiB (16 GB) y 1,15 MiB (32 GB) para actualizar versiones sin redescargar el paquete completo.

## Capacidades

- Generación de texto y multimodalidad imagen-texto a texto (pipeline `image-text-to-text`).
- Razonamiento matemático evaluado con AIME (81,67 % según QualityBench reportado por el autor).
- Seguimiento de instrucciones evaluado con IFEval (92,24 %).
- Generación de código evaluada con LiveCodeBench-B (64,00 % en LCB6).
- Uso de herramientas y llamadas a funciones evaluadas con BFCL (89,75 %).
- Razonamiento de dificultad alta evaluado con BigCodeBench Hard (31,08 % en BCB-Hard).
- Comprensión de contexto muy largo: certificación NIAH a 32K, 64K y 128K en la variante IQ8R, y hasta ~47K tokens en la variante EXL3.
- Perfiles de estilo de respuesta conmutables por petición (`auto`, `auto_uncensored`, `prose_en`, `prose_de`).
- Etiquetas think disponibles según la model card (modo de razonamiento activable).
- Ejecución sobre AMD ROCm (RDNA4) y NVIDIA (Ada `sm_89`, Blackwell `sm_120`).

## Casos de uso

- Análisis de documentos extensos con imágenes: la variante IQ8R en una GPU de 32 GB permite procesar hasta 202.656 tokens de contexto con certificación NIAH a 128K, lo que sirve para revisar informes largos con gráficos y tablas en una única pasada.
- Despliegue de asistente multimodal en GPU de consumo: la variante EXL3 de 3,50 bpw ocupa 13,37 GiB y se ha probado en Radeon R9700 con 15.360 MiB, lo que abre la puerta a estaciones de trabajo con GPU AMD RDNA4 de 16 GB.
- Agentes con uso de herramientas en producción: la puntuación BFCL del 89,75 % y el soporte de tool calling lo hacen adecuado para pipelines de automatización con llamadas a APIs.
- Automatización de generación de código asistida: con 64,00 % en LCB6 y 92,24 % en IFEval, la variante de 32 GB encaja en entornos de CI/CD que necesiten resolver tareas acotadas con instrucciones estrictas.
- Razonamiento matemático y problemas cuantitativos: la puntuación de 81,67 % en AIME permite usarlo para tutoría técnica, comprobación de problemas de física o finanzas cuantitativas donde se requiera más que un simple completado.
- Inferencia local de bajo presupuesto mediante perfiles HATS: seleccionando `auto_uncensored` o `prose_en`/`prose_de` según el caso, se ajusta el estilo de salida sin reentrenar, útil para asistentes con normativa editorial concreta.
- Actualizaciones de bajo ancho de banda: con `.omnipatch` de 3,8 KiB (16 GB) y 1,15 MiB (32 GB), los despliegues en entornos con conectividad limitada pueden actualizar el paquete sin recargar los pesos completos.

## Benchmarks y rendimiento

Datos reportados por el autor en la variante v3.2.0 (QUALITYBENCH):

| Benchmark | Resultado |
|---|---|
| AIME | 81,67 % |
| IFEval | 92,24 % |
| LCB6 | 64,00 % |
| BFCL | 89,75 % |
| BCB-Hard | 31,08 % |
| Media QualityBench | 71,75 % |

Rendimiento de inferencia reportado (variante EXL3 16 GB, 1× R9700 a 15.360 MiB, BetterBench 26.12.2.2):

| Escenario | Velocidad | Variación vs. referencia |
|---|---|---|
| `c=1` | 130,10 tok/s | +3,95 % |
| `c=4` | 310,16 tok/s | +6,63 % |
| `c=8` | 311,71 tok/s | +2,46 % |
| Contexto usable | 24.656 → 47.064 tokens | +90,88 % |

Otros datos de rendimiento:

| Entorno | Métrica |
|---|---|
| NVIDIA RTX PRO 6000 `sm_120` | KLD 0,000061; +29,1 % en `c=1` |
| NVIDIA L40S `sm_89` | 69,34 t/s |
| Variante IQ8R 32 GB, KLD | 0,000042 |

## Requisitos de hardware

- VRAM estimada: 13,37 GiB para la variante EXL3 3,50 bpw (pensada para GPUs de 16 GB) y 28,76 GiB para la variante IQ8R (pensada para GPUs de 32 GB). La caché KV asimétrica `i4r` en modo "tight-VRAM" permite comprimirla aún más si hace falta.
- GPU recomendadas: AMD Radeon RDNA4 (se cita explícitamente 1× R9700 con 15.360 MiB), NVIDIA Ada (`sm_89`) y Blackwell (`sm_120`, citado en RTX PRO 6000 y L40S). No se describe soporte oficial para GPUs anteriores.
- Cabe en GPU de consumo: sí, la variante EXL3 está dimensionada para tarjetas de 16 GB, y la IQ8R para 32 GB; no se dan datos concretos de modelos consumer como RTX 4090 o 5090.
- Opciones de despliegue: el paquete utiliza `radiance-omni` (instalado vía `install.sh` desde GitHub) como ejecutor; no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 311,71 tok/s en `c=8` con la variante EXL3 en una R9700; 130,10 tok/s en `c=1`; 69,34 t/s en L40S citados como referencia para `sm_89`. No se informa latencia de prefill ni TTFT.
- El tamaño del repo (104,9 GB) sugiere que el espacio en disco debe reservarse antes de descargar; el uso efectivo de VRAM es inferior al tamaño del repo.

## Comparativa con modelos similares

| Aspecto | Qwen3.8-27B-Radiance-Omni (EXL3 16 GB) | Qwen3.8-27B-Radiance-Omni (IQ8R 32 GB) | Qwen3.8-27B cuantizado GGUF/AWQ típico (referencia) |
|---|---|---|---|
| Parámetros | 27B (según base) | 27B (según base) | 27B |
| Contexto reportado | 47.064 tokens | 202.656 tokens | no disponible |
| Peso en disco | 13,37 GiB | 28,76 GiB | no disponible |
| KLD vs. BF16 | 0,000048 (AMD) / 0,000061 (NVIDIA) | 0,000042 | no disponible |
| Licencia | apache-2.0 | apache-2.0 | habitualmente Apache 2.0 |
| Disponibilidad | 1 archivo `.omni` + ejecutor propio | 1 archivo `.omni` + ejecutor propio | amplia en herramientas estándar |

La comparación con alternativas de cuantización de Qwen en formatos ampliamente soportados (GGUF, AWQ, GPTQ) no puede hacerse con datos aportados por el autor: el README no incluye cifras de otros proyectos.

## Limitaciones y advertencias

- No se dispone de información de sesgos, distribución demográfica ni datos de entrenamiento del modelo base, por lo que no es posible evaluar su comportamiento en dominios sensibles.
- El autor no publica estudio de alucinación; el uso en tareas factuales críticas debe acompañarse de verificación externa.
- El contexto máximo reportado (202.656 tokens en la variante IQ8R) está certificado con NIAH a 32K/64K/128K, pero no hay métricas publicadas de calidad de razonamiento en contexto largo más allá de esas pruebas de aguja en pajar.
- Los benchmarks QualityBench y BetterBench son métricas propias del autor, sin comparación pública con bins oficiales; conviene recalibrar antes de aceptarlos como estado del arte.
- La licencia declarada es `apache-2.0`, pero la model card no aclara si aplica también a `Qwen/Qwen3.8-27B` ni a `z-lab/Qwen3.8-27B-DFlash2`; verificar antes de uso comercial.
- El repositorio pesa 104,9 GB, muy por encima de las dos variantes `.omni` principales; el proceso de descarga no está detallado.
- Existen archivos y scripts de instalación remotos (`install.sh` vía curl) que deben auditarse antes de ejecutarlos.
- No se detallan casos de uso fuera de inglés y alemán en los perfiles HATS (`prose_en`, `prose_de`), aunque el modelo base declare otros idiomas.
- El proyecto no tiene descargas ni likes registrados en el momento de redactar, y cuenta con apenas seis días de vida; no es un recurso contrastado por la comunidad.

## Enlaces

- Modelo y README: https://huggingface.co/rkcth/Qwen3.8-27B-Radiance-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Base DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Variante EXL3 16 GB: https://huggingface.co/rkcth/Qwen3.8-27B-Radiance-Omni/resolve/main/qwen3.8-27b-exl3-3.50bpw-16gb-v2.omni
- Variante IQ8R 32 GB: https://huggingface.co/rkcth/Qwen3.8-27B-Radiance-Omni/resolve/main/qwen3.8-27b-iq8r-dflash-v3.omni
- Parche 16 GB (v1 → v2): https://huggingface.co/rkcth/Qwen3.8-27B-Radiance-Omni/resolve/main/patches/qwen3.8-27b-exl3-3.50bpw-16gb-v1_to_v2.omnipatch
- Parche 32 GB (v6 → v7): https://huggingface.co/rkcth/Qwen3.8-27B-Radiance-Omni/resolve/main/patches/qwen3.8-27b-iq8r-dflash-v2_to_v3.omnipatch
- Repositorio radiance-omni: https://github.com/rkcth/radiance-omni
- Notas de versión v3.2.0: https://github.com/rkcth/radiance-omni/blob/v3.2.0/docs/RELEASE_NOTES_v3.2.0.md
- Upstream radiance: https://codeberg.org/StillDeadcode/radiance
- Repositorio KTQ: https://huggingface.co/keptn42/radiance-ktq
