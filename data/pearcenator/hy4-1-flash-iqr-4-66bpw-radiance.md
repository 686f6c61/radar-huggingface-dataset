# Pearcenator/HY4.1-Flash-IQR-4.66bpw-Radiance

## Resumen

HY4.1-Flash-IQR-4.66bpw-Radiance es un contenedor de pesos cuantizados en formato Radiance (`.rad`) generado por Pearcenator a partir del modelo HY4.1-Flash, una arquitectura MoE de 220,26B parámetros totales que combina mezcla de expertos, memoria "Engram" y un drafter especulativo DFly2.1. El paquete aplica una cuantización calibrada IQR a 4,66 bits por peso (bpw) en los expertos enrutados y 5,99 bpw en el conjunto, con las tablas Engram en `fp8_e4m3`, reduciendo el modelo a un archivo de 164,83 GB (153,51 GiB).

El interés del paquete no está en el modelo base sino en la ingeniería de despliegue: está calibrado y perfilado específicamente para 4 GPU AMD Radeon AI PRO R9700 (arquitectura RDNA4) en tensor paralelo TP4 con un límite estricto de 210 W por tarjeta, ejecutado sobre ROCm 10.1 y el stack Radiance v2.13.0 + TP4-Lab. Incluye una configuración de servicio (`tp4-hy41-flash.yaml`) con 5 tokens especulativos, caché KV en `i8` de 256K y métricas públicas de rendimiento y fidelidad frente al BF16 nativo.

Es relevante ahora porque demuestra que un MoE de más de 220B parámetros puede servirse con latencias de decodificación competitivas (185,6 tok/s ponderados en TP4) sobre hardware AMD consumer/prosumer en lugar de GPUs de centro de datos, y porque publica métricas de divergencia KL respecto al original que permiten evaluar el coste de calidad de la cuantización a 4,66 bpw.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE + Engram + drafter especulativo DFly2.1 (modelo base HY4.1-Flash) |
| Parámetros totales | 220,26B |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (caché KV `i8` en VRAM + 64 GiB de caché de prefijos en host) |
| Tipos de cuantización | Cuantización calibrada IQR a 4,66 bpw en expertos enrutados (mezcla `u4`/`u5`/`u6`, 0% `u1`/`u2`/`u3`); 5,99 bpw global con Engram en `fp8_e4m3`; GPTQ rotado calibrado `i8` (`fwht128`) en tronco y `output.weight`; `bf16` en normas, embeddings, visión y drafter |
| Idiomas soportados | no disponible |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | Contenedor Radiance (`.rad`), archivo `hy41-flash-iqr-4.66bpw-v1.rad` de 164.831.170.560 bytes |

## Arquitectura y entrenamiento

El modelo subyacente, HY4.1-Flash, es un transformer de mezcla de expertos con 220,26B parámetros totales que incorpora dos componentes adicionales: tablas de memoria "Engram" y un drafter de decodificación especulativa DFly2.1. Sobre esta base, el paquete de cuantización IQR reparte los expertos enrutados entre precisión `u4` (15.360 tensores, 32,04 GiB), `u5` (19.968 tensores, 40,06 GiB) y `u6` (6.656 tensores, 11,41 GiB), sin usar en ningún caso precisiones `u1`, `u2` o `u3`. Las cuatro tablas Engram se mantienen en `fp8_e4m3` (60,24 GiB) y residen en RAM de host, mientras que el tronco y la capa de salida usan GPTQ rotado calibrado en `i8` con transformada FWHT de 128 dimensiones (6,06 GiB). Las normas, embeddings, el módulo de visión y el drafter permanecen en `bf16` (3,54 GiB).

La calibración se documenta frente a la referencia BF16 nativa en una ventana de 64K posiciones: la divergencia KL media (KLD) en posiciones estándar/estables es de ~0,0103 con un 97,9% de coincidencia Top-1. En documentos completos de 64K con atención dispersa (sparse-DSA) la KLD media sube a 0,07703 con 94,35% de coincidencia Top-1, frente a 0,07335 del modelo BF16 con salida latente, un efecto atribuido a cambios discretos de bloque en el indexador top-k. No se han facilitado datos sobre el corpus de entrenamiento original, el número de tokens ni si hubo etapas de RLHF o DPO; esa información no está disponible en el repositorio.

## Capacidades

- Generación de texto y razonamiento multi-paso, con un mapeo de esfuerzo de razonamiento configurable (`reasoning-effort-map`) en la configuración de servicio.
- Generación de código y edición de archivos, con métricas de rendimiento específicas para tareas de código (199,9 tok/s) y edición de ficheros (195,3 tok/s).
- Salida estructurada en JSON, medida explícitamente en la batería BetterBench (203,4 tok/s).
- Decodificación especulativa integrada mediante el drafter DFly2.1 con `num-speculative-tokens: 5` y 4 slots de sombra.
- Contexto largo real de hasta 262.144 tokens con atención dispersa (DSA) y caché de prefijos en host de 64 GiB.
- Capacidades de visión: el repositorio mantiene los pesos del módulo de visión en `bf16`, aunque no se detallan las tareas de imagen admitidas.
- Servicio multiusuario con concurrencia medida: 345,8 tok/s agregados con c=4 y 441,3 tok/s con c=8 (48/48 peticiones correctas).

## Casos de uso

- Servicio de sumidero y resumen de documentos largos: con 262.144 tokens de contexto y 216,5 tok/s en tareas de sumarización, es adecuado para condensar contratos, informes o expedientes completos sin trocear el texto.
- Asistente de programación en entorno local: los 199,9 tok/s en tareas de código y 195,3 tok/s en edición de ficheros permiten integrar el modelo en flujos de revisión de parches y generación de tests con latencia interactiva (TTFT p50 de 52,9 ms).
- Razonamiento matemático y análisis cuantitativo: la categoría de matemáticas rinde a 205,2 tok/s y el mapeo de esfuerzo de razonamiento permite ajustar la profundidad del análisis según la tarea.
- Generación de JSON para pipelines de automatización: los 203,4 tok/s en JSON y la salida estructurada lo hacen adecuado para extracción de campos y validación de esquemas dentro de procesos ETL.
- Despliegue en laboratorio o empresa con hardware AMD RDNA4: el paquete está calibrado para 4x Radeon AI PRO R9700 con TP4 y un límite de 210 W por tarjeta, lo que permite montar un nodo de inferencia de un modelo de 220B sin GPU de centro de datos.
- Investigación sobre cuantización profunda: el repositorio publica el desglose completo de bits por tensor y las métricas KLD frente a BF16, por lo que sirve como referencia reproducible para estudiar el impacto de 4,66 bpw en MoE.
- Atención a usuarios con contexto persistente: la caché de prefijos de 64 GiB en host más la caché KV `i8` en VRAM reducen el coste de reanudar conversaciones largas o reutilizar system prompts extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas publicadas son de fidelidad frente al BF16 nativo y de rendimiento de servicio en el hardware objetivo:

| Métrica | Valor |
|---|---|
| KLD media en posiciones estándar (64K, concurrencia 1, KV `i8`) | ~0,0103 |
| Coincidencia Top-1 en posiciones estándar | 97,9% |
| KLD media en 64K completo con sparse-DSA | 0,07703 |
| Coincidencia Top-1 en 64K completo con sparse-DSA | 94,35% |
| Decodificación ponderada (4x R9700, TP4, 210 W) | 185,6 tok/s |
| Decodificación por tarea: sumarización / matemáticas / JSON / código / edición de ficheros / razonamiento / chat / prosa | 216,5 / 205,2 / 203,4 / 199,9 / 195,3 / 164,8 / 160,8 / 140,1 tok/s |
| TTFT p50 | 52,9 ms |
| Latencia de actualización en streaming p50 / p99 | 15,9 ms / 16,7 ms |
| Prefill en frío a 64K | 6.076,3 tok/s (2K: 7.222,9; 8K: 6.471,8; 16K: 6.330,3; 32K: 6.182,5) |
| Concurrencia agregada c=4 / c=8 | 345,8 / 441,3 tok/s |

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 164,83 GB en disco; su despliegue objetivo son 4x Radeon AI PRO R9700 (cada una con 32 GB de VRAM), lo que da 128 GB de VRAM agregada más 60,24 GiB de tablas Engram en RAM de host y 64 GiB de caché de prefijos en host.
- GPU de referencia validadas: 4x AMD Radeon AI PRO R9700 (RDNA4) en tensor paralelo TP4 con `tp-wire: exact` y un límite estricto de 210 W por tarjeta.
- No cabe en una GPU consumer única: 164,83 GB de pesos requieren reparto multi-GPU o descarga de capas desde host.
- Software requerido: Radiance v2.13.0 + TP4-Lab (ABI 53), ROCm 10.1 y Clang 24; imagen de contenedor `ghcr.io/pearcenator/radiance-tp4-lab:latest`.
- Configuración de servicio: `tp4-hy41-flash.yaml`, con `num-speculative-tokens: 5`, `place-shadow-slots: 4`, `checkpoint-policy: tip-only`, `reasoning-effort-map` y KV `i8` de 256K. Además requiere la variable de entorno `RADIANCE_HY4_INDEXER=fp8`.
- Latencia y throughput medidos: TTFT p50 de 52,9 ms, 185,6 tok/s de decodificación ponderada en TP4 y 6.076,3 tok/s de prefill a 64K en frío.
- No se documentan estimaciones para vLLM, llama.cpp, Ollama ni TGI: el formato `.rad` depende del runtime Radiance.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de benchmarks estandarizados ni referencias a modelos comparables de igual tamaño o categoría.

## Limitaciones y advertencias

- La licencia es `other` y no se detallan sus términos; antes de cualquier uso comercial es obligatorio revisar el texto completo de la licencia y los términos del modelo base HY4.1-Flash.
- La cuantización a 4,66 bpw introduce degradación medible: KLD de ~0,0103 en posiciones estándar, que sube a 0,07703 en documentos completos de 64K con sparse-DSA por cambios discretos en el indexador top-k. En tareas muy sensibles a la precisión de la salida conviene usar la versión BF16.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe sin una evaluación propia.
- El paquete depende de un runtime y una versión de ABI concretos (Radiance v2.13.0, TP4-Lab, ABI 53, ROCm 10.1) y está calibrado para 4x R9700 a 210 W; fuera de esa configuración no hay métricas de rendimiento publicadas.
- Los 60,24 GiB de tablas Engram residen en RAM de host, por lo que el nodo necesita memoria de sistema abundante además de los 164,83 GB de pesos.
- El rendimiento en tareas de prosa (140,1 tok/s) y chat (160,8 tok/s) es notablemente inferior al de sumarización o matemáticas, lo que indica un perfil desequilibrado según el tipo de carga.
- Riesgo de alucinación: no hay benchmarks de veracidad publicados; el único dato disponible es la divergencia frente al BF16 nativo, que no mide corrección factual.
- El repositorio tiene 41.808 descargas y 4 likes, y se actualizó el mismo día de esta ficha; conviene verificar la integridad del archivo con el `SHA256SUMS.txt` incluido (`b8ebcbfe3d47ad499c1ecef85afc82fa1b91dd325a7987030508d4e677a98338`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pearcenator/HY4.1-Flash-IQR-4.66bpw-Radiance
- Repositorio del runtime y laboratorio TP4: https://github.com/Pearcenator/RadianceTP4-Lab
- Configuración de servicio: `tp4-hy41-flash.yaml` (en el repositorio del modelo)
- Sumas de verificación: `SHA256SUMS.txt` (en el repositorio del modelo)
- Imagen de contenedor: `ghcr.io/pearcenator/radiance-tp4-lab:latest`
- Archivo de pesos: `hy41-flash-iqr-4.66bpw-v1.rad` (en el repositorio del modelo)
