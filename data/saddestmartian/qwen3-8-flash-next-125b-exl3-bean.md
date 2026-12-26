# saddestmartian/Qwen3.8-Flash-Next-125B-EXL3-BEAN

## Resumen

Qwen3.8-Flash-Next-125B-EXL3-BEAN es un paquete de inferencia en formato `.jane` publicado por el usuario saddestmartian para su runtime Phylotic, orientado a GPU Blackwell (`sm_120a`) y a despliegue en una sola tarjeta. No es un modelo entrenado desde cero: empaqueta los pesos cuantizados del modelo base Qwen/Qwen3.8-Flash-Next, un MoE de 125.000 millones de parametros con 512 expertos y una mezcla de 36 capas GDN y 12 capas QSA, junto con una tabla de embeddings por capa (`ng3`, PLE) servida por streaming desde NVMe y un borrador especulativo DFlash2 de 5 capas.

La relevancia de este paquete es la ingenieria de despliegue: comprime los pesos a EXL3 `mul1` de 1,66 bits por peso (25,81 GiB), lo que permite mantener una ventana de 256K tokens residente en GPU (30,78 GiB de VRAM) con tan solo 1,5 GiB de RAM de host. El autor reporta en una RTX 5090 de 32 GB unas cifras de decodificacion de 381,5 t/s en prosa y 407-529 t/s en codigo con decodificacion especulativa exacta, y 897,6 t/s en regimen estable con batching continuo de 8 peticiones.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, se creo el 21 de diciembre de 2026 y se actualizo el 24 de diciembre de 2026. Se distribuye bajo Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas hibridas (36 capas GDN / 12 capas QSA) |
| Parametros totales | 125B (512 expertos) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (gestion KV K4V4 + Rolling FP16 Tail) |
| Tipos de cuantizacion | EXL3 `mul1` 1,66 bpw (`h4_ng3`); borrador especulativo en NVFP4; tabla PLE en `ng3` |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | `.jane` (JANEv001, alineacion de 256 bytes); `tokenizer.json` en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo base es un MoE de 125B con 512 expertos que combina 36 capas GDN y 12 capas QSA en una arquitectura hibrida. Este paquete no incluye detalles del entrenamiento del base (tokens, composicion del dataset, RLHF o DPO): esa informacion no esta disponible ni en la model card ni en los metadatos de Hugging Face.

La aportacion tecnica del paquete es el pipeline de ejecucion. Los pesos objetivo se comprimen a EXL3 `mul1` a 1,66 bpw (25,813 GiB), formato de cuantizacion propia de exllamav2/turboderp con ajuste por bits enteros. La tabla de embeddings por capa (PLE, `ng3`) se entrega aparte, con 18,478 GiB en disco, y se sirve por streaming directo desde NVMe con una huella de 1,5 GiB de RAM de host (existe un modo opcional de PLE en RAM). La gestion de KV usa K4V4 (cuantizacion de claves y valores a 4 bits) mas una cola final en FP16, verificada con 7/7 pruebas de agujas desde 1K hasta 256K. La decodificacion especulativa emplea Tree-DFlash2 con `B=8` y un borrador NVFP4 de 5 capas (0,575 GiB) con `TVD=0`, ademas de un modo `SAM K=63` para borrador exacto de ediciones de codigo.

## Capacidades

- Generacion de texto en prosa y codigo con decodificacion especulativa exacta (`TVD=0`) mediante Tree-DFlash2.
- Razonamiento y seguimiento de instrucciones: 93,3% en IFEval y 35/42 en MMLU-Pro segun el registro de calidad del autor.
- Resolucion de problemas de conocimiento y ciencia: 29/40 en GPQA.
- Generacion de codigo evaluada en LiveCodeBench v6 con 7/12 (58,3%) en el registro de 154 items.
- Contexto largo de 256K tokens con recuperacion de informacion verificada (7/7 needles PASS).
- Batching continuo hasta `c=64` con 881,6 t/s end-to-end segun el autor.
- Soportes de tool calling, function calling y modo agente: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada con historial extenso: la ventana de 256K con K4V4 + Rolling FP16 Tail mantiene conversaciones multi-turno muy largas en 30,78 GiB de VRAM, con TTFT de 96,6 ms en prefijos multi-turno de 256K.
- Asistentes de codigo en editor: el modo `SAM K=63` alcanza 1.873-2.047 t/s segun el autor, adecuado para edicion interactiva de archivos con borrador exacto (`TVD=0`).
- Generacion de codigo en pipelines de integracion: la decodificacion especulativa en codigo reporta 407-529 t/s con `c=1`, y el batching continuo de 8 peticiones sostiene 897,6 t/s en regimen estable.
- Procesamiento de documentos largos: con 13,2K tokens por segundo de prefill a 256K y 7/7 needles PASS, sirve para resumen, extraccion y preguntas sobre repositorios o informes extensos.
- Inferencia local en estacion de trabajo con una sola GPU: el paquete arranca en 4,77-5,55 s en frio y solo necesita 32 GB de VRAM y 1,5 GiB de RAM de host, con lo que cabe en una RTX 5090.
- Servicio de alto rendimiento con concurrencia moderada: `c=8` estable (861,4 end-to-end) y `c=64` (881,6 end-to-end en 29,25 GiB) permiten servir varias sesiones por tarjeta.
- Entornos con VRAM muy limitada en disco NVMe: el streaming de la tabla PLE evita cargar los 18,478 GiB en memoria, con 202,2 t/s en modo `T=1` usando 2 GiB de PLE por NVMe.

## Benchmarks y rendimiento

Registro de calidad del autor (154 items, EXL3 1,66 bpw, K4V4 + Tail, 64K, T=0,6):

| Benchmark | Resultado |
|---|---|
| MMLU-Pro | 35/42 (83,3%) |
| GPQA | 29/40 (72,5%) |
| IFEval | 56/60 (93,3%) |
| LiveCodeBench v6 | 7/12 (58,3%) |
| Total registro | 127/154 (82,5%) |

Rendimiento de inferencia reportado en 1x RTX 5090 32 GB (`sm_120a`, Phylotic v3):

| Metrica | Valor |
|---|---|
| Decodificacion especulativa `c=1`, prosa | 381,5 t/s |
| Decodificacion especulativa `c=1`, codigo | 407-529 t/s |
| Modo agente 1K-256K | 326-370 t/s de media, 466,7 t/s maximo (9,38-11,52 ms/peticion) |
| `SAM K=63` | 1.873-2.047 t/s |
| `T=1` con PLE en RAM | 209,2 t/s |
| `T=1` con PLE por NVMe (2 GiB) | 202,2 t/s |
| Prefill en frio 16K/64K/128K/256K | 14,0-14,1K / 14,0-14,3K / 13,7K / 13,2K tokens/s |
| TTFT multi-turno 64K/128K/256K | 64,9 / 70,8 / 96,6 ms |
| Batching continuo `c=8` | 861,4 end-to-end / 897,6 estable |
| Batching continuo `c=64` | 881,6 end-to-end (29,25 GiB) |
| Arranque en frio | 4,77-5,55 s |

No se incluyen comparaciones con modelos de referencia en terceros; estos datos son mediciones del autor no reproducidas de forma independiente.

## Requisitos de hardware

- VRAM: 25,813 GiB para los pesos EXL3 a 1,66 bpw, mas KV; 30,78 GiB en total con contexto de 256K (K4V4 + Rolling FP16 Tail).
- RAM de host: 1,5 GiB con PLE por streaming desde NVMe; mayor si se activa PLE en RAM.
- Almacenamiento: 48,2 GB de repositorio, incluyendo 18,478 GiB de tabla PLE en `ng3` que se lee desde NVMe; conviene un SSD NVMe de alta velocidad.
- GPU objetivo: Blackwell con `sm_120a`, validado en 1x RTX 5090 32 GB. No hay datos para A100, H100, RTX 4090 ni otras arquitecturas; este paquete asume capacidad `sm_120a`.
- Opciones de despliegue: runtime Phylotic (clonado de GitHub con instalacion de extras `[hf]`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 20,5 ms en frio corto (pn=40), 0,46 ms en caliente, y hasta 96,6 ms en multi-turno de 256K; throughput de 326-529 t/s en `c=1` segun tarea y hasta 897,6 t/s estables con `c=8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-125B-EXL3-BEAN (este) | 125B MoE, 512 expertos | 256K | EXL3 1,66 bpw | Qwen Community License 1.0 | Hugging Face, runtime Phylotic |
| Qwen/Qwen3.8-Flash-Next | 125B MoE, 512 expertos | no disponible | pesos nativos | Qwen Community License 1.0 | Hugging Face |
| turboderp/Qwen3.8-Flash-Next-exl3 | 125B MoE | no disponible | EXL3 (base del paquete) | Qwen Community License 1.0 | Hugging Face |
| incoai/Qwen3.8-Flash-Next-DFlash2 | no disponible (borrador de 5 capas) | no disponible | NVFP4 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de la misma categoria fuera de esta familia en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete de inferencia, no modelo autonomo: sin el runtime Phylotic ni los archivos acompanantes (tabla PLE, borrador, tokenizador) no es utilizable.
- Dependencia de arquitectura: los tags `blackwell` y `sm_120a` indican que el binario y las kerneles estan optimizados para esa generacion de GPU; el comportamiento en Ampere, Hopper u otras arquitecturas no esta documentado.
- Cifras de rendimiento y calidad proceden del autor, sin validacion independiente, y se obtuvieron con un conjunto de 154 items en 64K y `T=0,6`, no con evaluaciones estandar completas.
- Cuantizacion muy agresiva (1,66 bpw): los benchmarks reportados muestran caidas apreciables en LiveCodeBench v6 (58,3%) y GPQA (72,5%) respecto a lo que cabria esperar de un modelo de 125B sin cuantizar; el paquete no incluye comparacion contra pesos completos.
- Riesgo de alucinacion y sesgos: no hay analisis publicado en la model card; al derivar de Qwen3.8-Flash-Next hereda los del modelo base, que no se detallan aqui.
- Idiomas soportados: no disponibles; no se garantiza el funcionamiento en castellano.
- Licencia Qwen Community License 1.0: incluye clausulas de servicio comercial y de visualizacion de MAU e ingresos; es necesario revisar el texto integro (`LICENSE`) antes de uso comercial.
- Sin datos de soporte de tool calling, agentes o multi-turno estructurado mas alla de las pruebas de agujas; el modo agente se reporta solo en metricas de velocidad.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario, incidencias resueltas ni mantenimiento a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saddestmartian/Qwen3.8-Flash-Next-125B-EXL3-BEAN
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion EXL3 de referencia: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Borrador DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Runtime Phylotic: https://github.com/saddestmartian/phylotic
