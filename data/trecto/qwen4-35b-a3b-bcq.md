# Trecto/Qwen4-35B-A3B-BCQ

## Resumen

Qwen4-35B-A3B-BCQ es una cuantización en formato BCQ v3.0 del modelo MoE Qwen/Qwen4-35B-A3B realizada por Trecto, orientada a ejecutarse en la GPU AMD BC-250 de 16 GB con el runtime PreonStar (`p36`). No es un GGUF: el formato BCQ es propio del runtime y solo funciona en él, por lo que su uso está atado a esa herramienta. El repositorio ocupa 62,9 GB y los metadatos del Hub registran 20.480.458.752 parámetros en los pesos.

La aportación principal de la versión v3.0 es una cabeza de salida (`lm_head`) agrupada por frecuencia: las 72.700 filas más frecuentes (29,3 %) quedan en `q8r` bit-idénticas a v2.0 y las 175.620 restantes pasan a `nf4b`, con una tabla de permutación `lm_head_perm` de 0,95 MiB para reconstruir los ids de token. Con esa configuración ocupa 11,80 GiB residentes en la BC-250 y alcanza 94,1–95,7 tokens/s en decodificación sin MTP y 141–147 tokens/s con MTP activado a 2K de contexto.

Además de texto, el paquete soporta visión mediante un proyecto multimodal opcional (`mmproj`) en BCQ nativo o GGUF, y la model card declara soporte de ocho idiomas individuales más la etiqueta `multilingual`. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4, tag `qwen4_moe`) con cabeza MTP |
| Parámetros totales | 20.480.458.752 según metadatos del Hub; el nombre del repo indica 35B-A3B |
| Parámetros activos | no disponible en la información proporcionada |
| Longitud de contexto | ~128K seguro y ~192K máximo con KV `Q8`/`Q4` en BC-250; ~180K seguro con `Q4`/`Q4` y MTP desactivado; 64K verificado con `q8_0` K / `q4_0` V |
| Tipos de cuantización | BCQ v3.0: expertos, trunk y cabeza MTP en BCQ; `lm_head` mixto `q8r` (72.700 filas) + `nf4b` (175.620 filas); PLE en `q8_0` opcional; visión en `q6r` o `q8r` |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y `multilingual` (la ficha del Hub lista solo en y zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ v3.0 nativo de PreonStar (no GGUF); `trunk.safetensors`, `head.safetensors`, `mtp.safetensors` en raíz, `experts/` por capa, `ple/` con mmap en host, `vision/` en safetensors |
| Tamaño del repo | 62,9 GB |
| Memoria residente en GPU | 11,80 GiB |
| Pipeline declarado | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con parámetros totales y activos diferenciados (35B-A3B según la nomenclatura del repositorio) y una cabeza MTP (multi-token prediction) que el runtime puede usar como borrador para decodificación especulativa. El paquete BCQ separa expertos por capa, trunk, cabeza MTP y tabla PLE (probablemente parameter-level embeddings) mapeada en memoria del host; el runtime aplica además cuantización propia de KV (`q8_0` en K y `q4_0` en V).

No hay datos de entrenamiento del modelo base en la información proporcionada: no se indican tokens, composición del dataset ni fases de RLHF/DPO. La información disponible se centra en la cuantización: la v3.0 mantiene expertos, trunk, cabeza MTP y tabla PLE byte a byte respecto a v2.0 y solo cambia el `lm_head`, dividido por frecuencia de predicción. Las filas calientes cubren 28.456 filas con el 99,5 % de la masa de probabilidad del profesor en eval6 (inglés y código) más 44.244 filas con el 99,5 % en un conjunto de calibración de Wikipedia en 20 idiomas; las frías usan niveles NF4 con una escala f16 por cada 128 pesos y búsqueda de recorte por grupo.

## Capacidades

- Generación de texto y conversación multi-turno, con modo de razonamiento y seguimiento de instrucciones propio del modelo base.
- Razonamiento matemático y generación de código, ambos evaluados en el corpus eval6 con divergencia KL baja respecto al profesor BF16.
- Uso de herramientas: el dominio `tools` alcanza top-1 del 96,85 % y una KL de 0,0306 frente al profesor.
- Flujos agénticos y de código agéntico, medidos como dominio específico en eval6 (top-1 92,41 %, KL 0,0587).
- Multilingüe: la tarjeta declara en, zh, pt, es, ja, ko, ru, ar y `multilingual`.
- Visión: entrada de imagen y texto con un proyecto multimodal `mmproj` opcional (q6r de 338 MiB o q8r de 444 MiB), compartido entre repos BCQ/BCQ-M de Qwen4.
- Decodificación especulativa mediante MTP con parámetros `--mtp-draft` y `--mtp-margin`.
- Contexto largo de hasta ~192K tokens en la BC-250 según configuración de KV y MTP.

## Casos de uso

- Agentes de código en local sobre una BC-250: el modelo muestra top-1 de 92,41 % en `agentic_code` y admite 64K de contexto verificado con KV `q8_0`/`q4_0`, suficiente para mantener el historial de un bucle de edición de ficheros y ejecución de tests.
- Asistentes con llamadas a herramientas: el dominio `tools` es el mejor del eval6 (top-1 96,85 %, KL 0,0306), lo que lo hace adecuado para agentes que encadenan búsquedas, APIs y escritura de ficheros con el formato de function calling del modelo base.
- Atención al cliente multilingüe en hardware modesto: soporta ocho idiomas declarados y contexto de ~128K, útil para conversaciones con base de conocimiento larga sin salir de la GPU integrada.
- Procesamiento de documentos con imágenes: el pipeline `image-text-to-text` y el `mmproj` opcional permiten extraer información de capturas, gráficos o formularios escaneados junto a preguntas de texto.
- Servidor de inferencia personal con API HTTP: `p36-server` expone un endpoint compatible con clientes HTTP en `127.0.0.1:8080`, con 94–147 tokens/s en decodificación según MTP, apto para prototipado y aplicaciones de un solo usuario.
- Evaluación y estudio de técnicas de cuantización: el paquete publica métricas KL y top-1/top-5 frente al profesor BF16 por dominio, además de un evaluador Torch (`bcq_eval6.py`), lo que lo convierte en material útil para comparar esquemas de cuantización de `lm_head` por frecuencia.
- Asistencia en matemáticas y resolución de problemas paso a paso: el dominio `math` mantiene top-1 de 94,75 % con KL de 0,0665, con 14.916 tokens evaluados.

## Benchmarks y rendimiento

Calidad frente al profesor BF16 (eval6, tokens de turno de asistente, top-4096, v3.0, runtime `p36` con KV `q8_0` K / `q4_0` V):

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,432 | 1,444 | 0,0306 | 96,85 % | 99,96 % |
| agentic_code | 10.013 | 2,382 | 2,427 | 0,0587 | 92,41 % | 99,60 % |
| math | 14.916 | 1,846 | 1,840 | 0,0665 | 94,75 % | 99,83 % |
| chat | 17.080 | 3,048 | 3,082 | 0,0797 | 90,06 % | 99,71 % |
| Todos los tokens de asistente | 47.398 | 2,268 | 2,285 | 0,0655 | 92,81 % | 99,75 % |

Evaluador Torch sin cuantización de KV del runtime (medido en v2.0):

| Dominio | tools | agentic_code | math | chat | Todos los tokens de asistente | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| KL Torch | 0,0292 | 0,0509 | 0,0634 | 0,0774 | 0,0619 | 92,99 % | 99,75 % |

Velocidad en AMD BC-250 (15,34 GiB UMA, `p36-bench`, PreonStar `dc0b08f`, 10-12-2026):

| Configuración | 2K de contexto |
|---|---:|
| MTP desactivado, decodificación | 94,1–95,7 t/s |
| MTP activado (`--mtp-draft 5 --mtp-margin 1.0`) | 141–147 t/s |

A 8K de contexto no se volvió a medir en v3.0; en v2.0 dio 88,5–89,3 t/s sin MTP y ~111–115 t/s con MTP. La concordancia top-5 está saturada (99,6–99,96 % por dominio) y no discrimina builds; la KL y el top-1 sí. La cuantización de KV del runtime añade ~0,0036 de KL pero deja top-1 y top-5 prácticamente iguales. La variación entre ejecuciones es de ±1–2 % con MTP desactivado y mucho mayor con MTP activado, porque QSA por encima de 2K aún no es determinista entre ejecuciones.

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,80 GiB residentes en GPU con la configuración v3.0; contexto de 64K añade 917 MiB de buffers medidos en v2.0 (v3.0 libera otros 171 MiB).
- GPU objetivo: AMD BC-250 con 16 GB (15,34 GiB UMA). No se documentan requisitos para otras GPU; el backend es Vulkan (`--vulkan`).
- Memoria de sistema: con la PLE `q8_0` opcional se mapean 20,27 GiB en host; en la prueba de 64K el mínimo de `MemAvailable` fue de 1.305 MiB.
- Despliegue: solo PreonStar (`p36-server`) en commit `4882b3d` o posterior (etiqueta `bcq-v3.0`); para versiones anteriores del runtime se usan las revisiones `v2.0` o `v1.0` del repo. No hay soporte en llama.cpp, vLLM, Ollama ni TGI con este formato.
- Latencia y rendimiento: 94,1–95,7 t/s con MTP desactivado y 141–147 t/s con MTP activado a 2K de contexto; 88,5–89,3 t/s y ~111–115 t/s respectivamente a 8K en v2.0.
- Visión: añade un `mmproj` de 338 MiB (q6r) o 444 MiB (q8r); requiere un build de PreonStar con soporte de visión BCQ, aunque también funciona con `mmproj` en GGUF.

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B-BCQ | Qwen4-35B-A3B (BF16) | Qwen4 BCQ-M (otros repos Trecto) |
|---|---|---|---|
| Formato | BCQ v3.0 nativo | pesos originales del base | BCQ / BCQ-M |
| Tamaño en disco | 62,9 GB | no disponible | no disponible |
| Memoria en GPU (BC-250) | 11,80 GiB residentes | no cabe en 16 GB en BF16 | no disponible |
| Contexto | ~128K seguro, ~192K máximo | según modelo base (no disponible) | comparte `ple/*` y visión |
| Calidad frente al profesor | KL 0,0655, top-1 92,81 % (eval6, runtime) | referencia (profesor) | misma PLE y expertos byte a byte |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Runtime | solo PreonStar | múltiples (transformers, vLLM, etc.) | solo PreonStar |

## Limitaciones y advertencias

- El formato es propietario: solo se ejecuta en PreonStar. No hay conversión a GGUF documentada, lo que bloquea el uso con llama.cpp, Ollama, vLLM o TGI.
- El repositorio ocupa 62,9 GB a pesar de la cuantización, por lo que la descarga y el almacenamiento son un obstáculo real; se recomienda excluir `vision/*` y `ple/*` cuando no se necesiten.
- La cuantización introduce divergencia respecto al profesor BF16 (KL 0,0655 global) que se concentra en el dominio `chat` (0,0797) y en el truncado de la cola de la distribución del `lm_head` por debajo de las filas `q8r`.
- Las cifras con MTP activado son indicativas: QSA por encima de 2K no es determinista entre ejecuciones y la varianza supera con creces el ±1–2 % de MTP desactivado.
- La medición de 8K de contexto no se ha repetido para v3.0 y la de 192K no se ha revertido; los valores de contexto largo proceden en parte de v2.0.
- La cuantización de KV del runtime añade ~0,0036 de KL; para comparaciones de calidad hay que distinguir las cifras del runtime y las del evaluador Torch.
- Los metadatos del Hub declaran idiomas `en` y `zh`, mientras la tarjeta declara ocho idiomas más `multilingual`; no hay evaluación por idioma publicada, solo el conjunto de calibración de Wikipedia en 20 idiomas.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que la comparación con otros modelos queda limitada a la evaluación frente al profesor BF16.
- Riesgo de alucinación y sesgos propios del modelo base no cuantificados en la documentación disponible.
- La licencia Apache 2.0 permite uso comercial, pero el requisito de usar PreonStar (el runtime) limita la portabilidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime PreonStar (`p36`): https://github.com/Trecto34/PreonStar
- Etiqueta `bcq-v3.0` y revisiones `v2.0` / `v1.0` del repo del modelo: disponibles en la misma página de Hugging Face
- Visión compartida entre repos Qwen4 BCQ/BCQ-M: `vision/mmproj-Qwen4-35B-A3B-q6r.safetensors` y `vision/mmproj-Qwen4-35B-A3B-q8r.safetensors` en el mismo repositorio
- PLE opcional: `ple/ple_ngram_q8_0.gguf` y `bcq.q8_0.json` en el mismo repositorio
