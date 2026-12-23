# prakharprasad/Muse-Glimmer-1.5-30B-DFlash2-Q2_K-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-Q2_K-GGUF es una cuantizacion mixta de precision (Q2_K_S-MIX, calibrada con imatrix) de un modelo borrador (*draft model*) para decodificacion especulativa DFlash-2 sobre el modelo objetivo Muse-Glimmer-1.5-30B. Lo publica el usuario prakharprasad en Hugging Face, partiendo del GGUF oficial de unsloth (Muse-Glimmer-1.5-30B-GGUF), y esta pensado para acelerar la inferencia del modelo grande sin degradar la calidad final, ya que el modelo objetivo verifica cada token propuesto mediante muestreo por rechazo.

Su relevancia practica es de gestion de memoria: el borrador ocupa 887,47 MiB en GGUF, un 49,4 % del Q4_K_M oficial y un 30,9 % del Q8_0, lo que libera 909 MiB frente a Q4_K_M y 1,93 GiB frente a Q8_0. Con ese margen, una unica RTX 4090 de 24 GB puede mantener las 13 capas de KV global en Q8_0 dentro de la VRAM con una ventana de hasta 1M de tokens (1.048.576), en lugar de desbordar capas por PCIe.

No es un modelo autonomo: requiere Muse-Glimmer-1.5-30B como modelo objetivo. Los metadatos del Hub declaran 2.772.159.744 parametros de pesos y un tamano de repositorio de 1,9 GB, con licencia Apache 2.0 y pipeline de text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modulo borrador DFlash-2 (decodificacion especulativa); 5 capas con sliding_window = 2048 |
| Parametros totales | 2.772.159.744 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en Strata 0.2.38; 1.015.808 (992K) en llama.cpp b13517; contexto de borrador limitado por sliding window de 2048 |
| Tipos de cuantizacion | Q2_K_S-MIX (mezcla de precision calibrada con imatrix, con componentes IQ2_XXS y Q2_K_S); comparado con Q4_K_M y Q8_0 del modelo objetivo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo dflash-Muse-Glimmer-1.5-30B-Q2_K_S-MIX.gguf de 887,47 MiB |

## Arquitectura y entrenamiento

El artefacto es un borrador DFlash-2 de 5 capas, todas con ventana deslizante de 2048 tokens, disenado para proponer secuencias de tokens que el modelo objetivo Muse-Glimmer-1.5-30B valida despues. La verificacion se hace por muestreo por rechazo, de modo que el resultado es sin perdida (*lossless*): el modelo objetivo acepta o descarta cada token propuesto. El borrador se distribuye en una cuantizacion mixta Q2_K_S-MIX calibrada con imatrix, que combina componentes IQ2_XXS y Q2_K_S para reducir el peso del archivo a 887,47 MiB.

La integracion se ha verificado en dos motores: strata-glimmer 0.1.90 (Strata 0.2.38) y llama.cpp b13517 (commit 075e6c75d9). En Strata, la herramienta convierte los tensores selector_predecessor y selector_successor de Q8_0 a BF16 al cargar, para alinear el diseño del selector con esta cuantizacion. El borrador usa KV en f16 sin coste adicional frente a q4_0, porque las 5 capas DFlash-2 comparten sliding_window = 2048. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), ya que la informacion proporcionada solo cubre el borrador cuantizado.

## Capacidades

- Generacion de texto acelerada mediante decodificacion especulativa DFlash-2, con verificacion sin perdida por parte del modelo objetivo.
- Reduccion de huella de memoria: 887,47 MiB frente a 2.867 MiB del borrador Q8_0, lo que permite mantener el KV global completo en VRAM.
- Soporte de contexto largo: hasta 1M de tokens en Strata 0.2.38 y 992K en llama.cpp b13517 sobre una RTX 4090 de 24 GB.
- Soporte de edicion de codigo con sufijo (--suffix) en Strata, con 290,40 t/s medidos a 992K.
- Compatibilidad con endpoints (tag endpoints_compatible) y pipeline de text-generation.
- No es un modelo conversacional autonomo: no genera respuestas por si mismo, solo propone tokens para el modelo objetivo.
- Capacidades multilingues, vision, audio y tool calling: no disponibles en la informacion proporcionada (dependen del modelo objetivo).

## Casos de uso

- Aceleracion de inferencia en produccion con contexto largo: desplegar Muse-Glimmer-1.5-30B en una unica RTX 4090 con ventana de 1M tokens usando este borrador, que libera 909 MiB frente a Q4_K_M y permite mantener las 13 capas de KV global en VRAM (0 MiB en host).
- Analisis de repositorios de codigo completos: con 191.871 tokens de contexto en un codebase C++ real, el borrador Q2_K_S-MIX alcanza 157,35 t/s de decodificacion con 5,57 tokens por paso y 31,24 % de aceptacion (1.680/5.378), frente a 131,19 t/s del borrador en modo greedy.
- Edicion de codigo asistida con sufijo: en Strata, la tarea Code Edit (--suffix) rinde 290,40 t/s a 992K, adecuada para herramientas de autocompletado y refactorizacion sobre ficheros extensos.
- Recuperacion de informacion en ventanas de casi un millon de tokens: a 969.178 tokens con chunk=1024, la prueba de retrieval supero tanto la comprobacion de numero de seccion como la de checksum hexadecimal (True/True), con 713 MiB de VRAM y 56.933 MiB de RAM libres.
- Servidores de chat multi-turno con contexto masivo: el despliegue con llama-server (--parallel 1, -c 1015808, KV q8_0) permite atender conversaciones con historial de cientos de miles de tokens en hardware de consumo.
- Evaluacion comparativa de cuantizaciones: el artefacto sirve como referencia para medir el impacto de un borrador de 887 MiB frente a Q8_0 (2.867 MiB) en prefill y decode, con metricas publicadas de aceptacion, tokens por paso y milisegundos por paso.
- Integracion en pipelines de CI/CD de pruebas de rendimiento: las configuraciones verificadas (strata-glimmer 0.1.90 y llama.cpp b13517) permiten reproducir benchmarks de 192K y 969K de forma automatizada.

## Benchmarks y rendimiento

Hardware: 1x RTX 4090 (24.108 MiB de VRAM), 60,7 GiB de RAM. Ajustes: KV global elastico q8_0, KV SWA/draft en fp16, muestreo oficial (temp=1.0, top_p=0.95, top_k=64, min_p=0.0, xhigh).

Strata 0.2.38 (strata-glimmer 0.1.90):

| Borrador | Contexto / Chunk | KV global en VRAM | 192K Code (PP / TG) | 969K Fill (PP / TG) | VRAM usada / libre |
|---|---|---|---|---|---|
| Q2_K_S-MIX | 1M, chunk=1024 | 13/13 (0 MiB host) | 2.606,0 / 188,1 t/s | 1.001,3 / 94,0 t/s | 23.398 / 713 MiB (a 969K) |
| Q8_0 | 1M, chunk=1024 | 9/13 (2.176 MiB host) | 764,8 / 36,1 t/s | no disponible | 19.672 / 4.439 MiB (a 192K) |
| Q2_K_S-MIX | 992K, auto chunk=256 | 13/13 (0 MiB host) | 1.576,8 / 163,45 t/s | no disponible | 17.856 / 6.255 MiB (a 192K) |
| Q8_0 | 262K, auto chunk=1024 | 13/13 (0 MiB host) | 2.605,1 / 157,85 t/s | no disponible | 20.066 / 4.045 MiB (a 192K) |

A 1M, Q2_K_S-MIX es 3,4x mas rapido en prefill y 5,2x mas rapido en decode que Q8_0 a 192K, porque mantiene las 13/13 capas de KV global en VRAM. En tareas cortas (10 ejecuciones) a 992K con chunk automatico de 256: 121,27 t/s; Code Edit (--suffix): 290,40 t/s.

llama.cpp b13517 (codebase C++ real de 191.871 tokens, 2 tareas x 2 semillas, 512 tokens cada una):

| Borrador (contexto) | Config | Decode | Aceptacion (da/dn) | tok/step | ms/step | VRAM libre |
|---|---|---|---|---|---|---|
| Q2_K_S-MIX (992K) | gopt + bs + prob, n15, p_min=0.0 | 157,35 t/s | 31,24 % (1.680/5.378) | 5,57 | 35,44 ms | 225 MiB |
| Q2_K_S-MIX (992K) | gopt + bs + prob, n7, p_min=0.0 | 147,92 t/s | 53,47 % (1.610/3.011) | 4,68 | 31,73 ms | 227 MiB |
| Q2_K_S-MIX (992K) | Baseline (n7, borrador greedy) | 131,19 t/s | 44,92 % (1.549/3.448) | no disponible | no disponible | 233 MiB |
| Q8_0 (736K) | gopt + bs + prob, n7, p_min | no disponible (datos truncados) | no disponible | no disponible | no disponible | no disponible |

En llama.cpp a 992K con Q2_K_S-MIX: 2.112,7 / 157,35 t/s en 192K Code y 895,9 / 83,8 t/s en Full Fill (961K, t=0.0). Con Q4_K_M el contexto maximo baja a 864K frente a 992K con Q2_K_S-MIX.

## Requisitos de hardware

- VRAM del borrador: 887,47 MiB en GGUF Q2_K_S-MIX; el borrador Q8_0 ocupa 2.867 MiB y Q4_K_M 1.797 MiB.
- VRAM total observada en el escenario de referencia: 23.398 MiB usados y 713 MiB libres a 969K tokens con modelo objetivo UD-Q4_K_XL, KV q8_0 y el borrador Q2_K_S-MIX en una RTX 4090 de 24.108 MiB.
- GPU recomendada: RTX 4090 de 24 GB, unica GPU del escenario validado. No hay datos publicados para A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB con el modelo objetivo en UD-Q4_K_XL; no hay datos para GPU de menor VRAM.
- Opciones de despliegue: strata-glimmer 0.1.90 (Strata 0.2.38), recomendado para 1M; llama.cpp b13517 o superior con --spec-type draft-dflash2. No se mencionan vLLM, Ollama ni TGI.
- Throughput: 188,1 t/s de decode en 192K Code y 94,0 t/s en Full Fill de 969K con Strata; 157,35 t/s en codebase C++ de 191.871 tokens con llama.cpp.
- Prefill: 2.606,0 t/s en 192K Code con chunk=1024; pasar --prefill-chunk 1024 de forma explicita, porque el prefill automatico elige chunk=256 a 992K/1M y reduce el prefill de ~2.606 a ~1.577 t/s.
- Para 1M en llama.cpp sobre 24 GB: usar -c 1048576 -b 128 -ub 64 y no definir GGML_CUDA_DISABLE_GRAPHS.

## Comparativa con modelos similares

| Modelo / borrador | Parametros / tamano | Contexto maximo (RTX 4090) | Rendimiento 192K Code (PP / TG) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash-2 Q2_K_S-MIX (este) | 887,47 MiB (2.772.159.744 parametros de pesos) | 1M (Strata) / 992K (llama.cpp) | 2.606,0 / 188,1 t/s | Apache 2.0 | Hugging Face (prakharprasad) |
| DFlash-2 Q8_0 | 2.867 MiB | 1M (Strata, 9/13 KV en VRAM) | 764,8 / 36,1 t/s | Apache 2.0 | Hugging Face (prakharprasad) |
| DFlash-2 Q4_K_M | 1.797 MiB | 864K (llama.cpp) | no disponible | Apache 2.0 | Hugging Face (prakharprasad) |
| Modelo objetivo Muse-Glimmer-1.5-30B UD-Q4_K_XL | no disponible (modelo 30B) | Limitado por VRAM sin borrador | no disponible | Apache 2.0 | Hugging Face (unsloth) |

No se dispone de datos de otros borradores comparables (por ejemplo, borradores EAGLE o Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- No es autonomo: requiere Muse-Glimmer-1.5-30B como modelo objetivo; no puede usarse como modelo de generacion independiente.
- La cuantizacion Q2_K_S-MIX reduce la tasa de aceptacion frente a configuraciones mas precisas: 31,24 % con n15 frente a 53,47 % con n7 en el mismo escenario, lo que obliga a ajustar n-max y muestreo del borrador.
- El contexto del borrador esta acotado por sliding_window = 2048 en sus 5 capas; el contexto largo depende del modelo objetivo y del KV global.
- En llama.cpp el contexto maximo con este borrador es 992K (1.015.808), no 1M completo; para 1M hay que usar Strata 0.2.38.
- No definir GGML_CUDA_DISABLE_GRAPHS en llama.cpp (caveat indicado en la model card).
- El prefill automatico con chunk=256 a 992K/1M penaliza el rendimiento; hay que forzar --prefill-chunk 1024.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; dependen del modelo objetivo, cuya model card no se incluye.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; el estado es una release estatica cuantizada, verificada solo en las versiones de motor indicadas (strata-glimmer 0.1.90 / Strata 0.2.38 y llama.cpp b13517).
- El repo ocupa 1,9 GB aunque el archivo del borrador son 887,47 MiB; el resto corresponde a imagenes de benchmarks y otros ficheros.
- Solo 1 like y 1.138 descargas en el momento de la consulta: adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/prakharprasad/Muse-Glimmer-1.5-30B-DFlash2-Q2_K-GGUF
- Modelo base (GGUF oficial): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Imagen de benchmarks Strata 1M: ./benchmarks-strata-1m.png (relativa al repositorio)
- Imagen de benchmarks llama.cpp: ./benchmarks.png (relativa al repositorio)
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
