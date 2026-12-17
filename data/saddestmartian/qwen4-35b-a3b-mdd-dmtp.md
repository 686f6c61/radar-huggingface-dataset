# saddestmartian/Qwen4-35B-A3B-MDD-DMTP

## Resumen

Qwen4-35B-A3B-MDD-DMTP es un paquete de drafter (modelo borrador para decodificación especulativa) publicado por el usuario saddestmartian para el modelo objetivo Qwen4-35B-A3B-MDD, a su vez basado en Qwen4-35B-A3B-Abliterated-v3. No es un modelo generativo independiente, sino un conjunto de cabezas de predicción entrenadas on-policy para acelerar la inferencia del modelo objetivo mediante rechazo exacto (muestreo de Leviathan con TVD=0 respecto al modelo objetivo cargado).

Técnicamente combina MTP-T1 con un bloque de difusión de 5 capas (DMTP, B=16) y se distribuye en formato propio `.jane`, con dos variantes verificadas: una orientada a contexto largo por defecto y otra optimizada para ráfagas máximas y contexto de hasta 1M. El repo ocupa 1,9 GB y cada fichero de drafter pesa 0,887 GiB. Su relevancia radica en que permite acelerar la decodificación del modelo objetivo sin degradar la distribución de salida, con métricas declaradas de hasta 532 t/s a 256K y 483,3 t/s a 1M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo: MTP-T1 + bloque de difusión de 5 capas (DMTP, B=16), formato `.jane` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M en la variante v1prefix (K4V4); 256K-512K documentado en la variante joint-longctx |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.jane` (formato propio del runtime Phylotic) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo entrenado on-policy para el modelo objetivo Qwen4-35B-A3B-MDD. Combina una cabeza MTP-T1 con un bloque de difusión de 5 capas (DMTP con B=16), lo que sugiere una propuesta de tokens por bloque en lugar de una propuesta autoregresiva token a token. El entrenamiento se realizó en Phylotic, el runtime del autor, y el mecanismo de aceptación utiliza muestreo de rechazo de Leviathan matemáticamente exacto, con TVD=0 frente al modelo objetivo cargado; es decir, la salida final mantiene exactamente la distribución del modelo objetivo.

Se publican dos variantes con checksum SHA-256: `joint-longctx` (0,887 GiB), orientada a contexto largo con 4,64 ms/r a 1K y 4,87 ms/r a 64K (+11,5%), y `v1prefix` (0,887 GiB), orientada a ráfagas máximas con 1.391-1.439 tokens de pico y 483,3 t/s a 1M en configuración K4V4. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Aceleración de decodificación especulativa exacta del modelo objetivo Qwen4-35B-A3B-MDD (sin cambio en la distribución de salida).
- Propuesta de tokens por bloque mediante difusión (DMTP, B=16) combinada con MTP-T1.
- Soporte de contexto largo: métricas declaradas a 1K, 64K, 256K, 512K y 1M.
- Orientado a despliegue en hardware Blackwell según las etiquetas del repo.
- No es un modelo de propósito general: no genera texto de forma autónoma ni ofrece tool calling, visión o capacidades multilingües propias.
- No se documentan capacidades de agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Aceleración de inferencia en producción del modelo Qwen4-35B-A3B-MDD: cargar el drafter `joint-longctx` junto al modelo objetivo en Phylotic para reducir la latencia por token manteniendo la distribución exacta, con 4,64 ms/r a 1K de contexto.
- Servicio de chat con contexto largo: usar la variante `joint-longctx`, que solo degrada un 11,5% entre 1K y 64K, adecuada para conversaciones multi-turno con historial extenso.
- Procesamiento de documentos largos (hasta 1M de tokens): emplear la variante `v1prefix` en configuración K4V4, con 483,3 t/s declarados y 3/3 needles recuperados en la prueba de aguja.
- Generación en ráfagas para tareas de código o completado: la variante `v1prefix` alcanza 1.391-1.439 tokens de pico, útil en escenarios donde se prioriza el throughput máximo sobre la latencia media.
- Evaluación de técnicas de decodificación especulativa: el paquete sirve como referencia reproducible (checksums SHA-256, TVD=0) para investigar drafters basados en difusión de bloques.
- Despliegue en clústeres con GPU Blackwell: las etiquetas del repo indican compatibilidad con esta arquitectura, orientada a entornos de alto rendimiento.

## Benchmarks y rendimiento

| Metrica | joint-longctx | v1prefix |
|---|---|---|
| Latencia a 1K | 4,64 ms/r (1.053 media / 1.049 mediana) | no disponible |
| Latencia a 64K | 4,87 ms/r (+11,5%) | no disponible |
| Throughput a 256K | 532 t/s | no disponible |
| Throughput a 512K | no disponible | 610,6 t/s |
| Throughput a 1M (K4V4) | no disponible | 483,3 t/s (3/3 needles) |
| Pico de ráfaga | no disponible | 1.391-1.439 tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de rendimiento del drafter, no de calidad del modelo objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo objetivo Qwen4-35B-A3B-MDD y del runtime Phylotic, no solo del drafter (0,887 GiB por fichero).
- GPU recomendadas: hardware Blackwell según las etiquetas del repo; no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime Phylotic (https://github.com/saddestmartian/phylotic); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,64 ms/r a 1K y 532 t/s a 256K (joint-longctx); 610,6 t/s a 512K y 483,3 t/s a 1M (v1prefix).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MDD-DMTP (joint-longctx) | Drafter DMTP + MTP-T1 | 256K+ | 4,64 ms/r @ 1K; 532 t/s @ 256K | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B-MDD-DMTP (v1prefix) | Drafter DMTP + MTP-T1 | 1M | 610,6 t/s @ 512K; 483,3 t/s @ 1M | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B-MDD | Modelo objetivo (base) | no disponible | no disponible | no disponible | Hugging Face (saddestmartian) |
| Drafters EAGLE / Medusa | Drafter especulativo estándar | Depende del objetivo | no disponible | Variable | Amplia disponibilidad |

No se dispone de datos comparativos de rendimiento frente a drafters estándar (EAGLE, Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo Qwen4-35B-A3B-MDD y el runtime Phylotic; no funciona en pipelines estándar de transformers, vLLM o llama.cpp.
- Formato de pesos propietario (`.jane`), lo que limita la portabilidad y la inspección con herramientas habituales.
- Repo con 0 descargas y 0 likes: sin validación comunitaria ni pruebas independientes de las métricas declaradas.
- Las métricas de rendimiento (ms/r, t/s, needles) provienen únicamente del autor; no hay benchmarks de terceros.
- La variante `joint-longctx` no documenta rendimiento más allá de 256K; la variante `v1prefix` no documenta latencia a 1K ni a 64K.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe del drafter (heredados del modelo objetivo, no evaluados aquí).
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime Phylotic y del modelo objetivo debe verificarse por separado.
- El modelo objetivo se describe como basado en "Qwen4-35B-A3B-Abliterated-v3"; no se detalla el impacto de esa modificación en la calidad del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Qwen4-35B-A3B-MDD-DMTP
- Modelo base: https://huggingface.co/saddestmartian/Qwen4-35B-A3B-MDD
- Runtime Phylotic: https://github.com/saddestmartian/phylotic
