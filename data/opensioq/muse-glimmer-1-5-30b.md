# OpenSiOQ/Muse-Glimmer-1.5-30B

## Resumen

Muse-Glimmer-1.5-30B (SiOQ v0.9.8) es una recopilación cuantizada del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por OpenSiOQ. El modelo original combina un transformer denso de 52 capas para texto con una torre de visión de 50 capas, suma 29,78 mil millones de parámetros y admite una longitud de contexto máxima de 1M tokens. Esta versión concreta se distribuye en el formato propietario SiOQ (`SIOQ0001`, esquema `P3_INT8_EXACT`) con carga mediante mmap sin copia, y ofrece tres variantes de ABI de hardware distintas (Apple Silicon, AMD Strix Halo y NVIDIA Blackwell/DGX Spark) que comparten pesos lógicos idénticos bit a bit.

La propuesta de valor de esta ficha es la eficiencia: con una densidad efectiva de 5,8 bits por peso (5,10 bpw para el camino solo texto, excluyendo la torre de visión en BF16), el modelo cabe en 20,12–20,13 GiB por variante, lo que permite ejecutarlo en equipos de consumo de gama alta como un Apple M5 Pro o un DGX Spark GB10 con 136 GB de memoria unificada. La cuantización es selectiva: mantiene BF16 sin pérdida en `embed_tokens`, la torre de visión, los proyectores y las normas; aplica `HI6 + LUT int8` a las proyecciones sensibles (`q_proj`, `o_proj`, `lm_head`) y `HSQ4_GAUSS_G16` al resto del MLP y la atención.

Es relevante ahora porque demuestra que un modelo multimodal de ~30B con contexto de 1M puede desplegarse localmente con calidad verificada (92,5% en el `quality_suite` de 228 tareas en Apple M5 Ultra) y con aceleración especulativa mediante el drafter oficial `Muse-Glimmer-1.5-30B-assistant` (hasta 2,24× de speedup). La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal: 52 capas de texto + torre de visión de 50 capas con proyectores |
| Parametros totales | 29,78B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens (max context) |
| Tipos de cuantizacion | SiOQ v0.9.8 (`P3_INT8_EXACT`): BF16 sin pérdida en embeddings, torre de visión, proyectores y normas; `HI6 + LUT int8` (64B) en `q_proj`/`o_proj`/`lm_head`; `HSQ4_GAUSS_G16` en el resto de proyecciones MLP/atención. Densidad efectiva 5,8 bpw (5,10 bpw solo texto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SiOQ (`SIOQ0001 v0.9.8`), shards con `SHA256SUMS` y `pack_receipt.json`; tokenizer/procesador/config independientes |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas para el camino de texto, acoplado a una torre de visión de 50 capas con proyectores que la conectan al espacio de embeddings del lenguaje. La suma total es de 29,78B de parámetros, con una ventana de contexto de hasta 1M tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica de esta publicación es el formato SiOQ v0.9.8, un esquema de cuantización con carga mmap sin copia y alineación de memoria específica por ABI de hardware (`layout_abi` 1 para Apple Silicon, 4 para AMD gfx1151 y 3 para NVIDIA sm_121a). La cuantización es mixta y selectiva: los tensores sensibles (embeddings, torre de visión, proyectores, normas) permanecen en BF16; las proyecciones `q_proj`, `o_proj` y `lm_head` usan `HI6 + tabla LUT int8 de 64 bytes` con SQNR de 32,0–32,15 dB; y el resto de proyecciones MLP y de atención usan `HSQ4_GAUSS_G16` con SQNR de 22,83–22,89 dB. Las tres variantes comparten un hash de pesos lógicos idéntico (`weights_sha256 = 4ca5764ecf888f835805d8f8b66c0ff9809cfe825a213a99436d0cabd6caa0e7`). El modelo soporta decodificación especulativa mediante el drafter oficial `Muse-Glimmer-1.5-30B-assistant` (DFlash-2), con paridad exacta de flujo de tokens.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Comprensión de imagen y texto (pipeline `image-text-to-text`): la torre de visión procesa imágenes y las proyecta al espacio del modelo de lenguaje.
- Razonamiento de múltiples pasos y tareas de matemáticas (se reportan resultados de math en los benchmarks de decodificación especulativa).
- Generación y comprensión de código (se reportan resultados de code en los benchmarks de decodificación especulativa).
- Capacidad de recuperación en contexto largo: los tests NIAH (Needle In A Haystack) a 16K, 128K y 960K tokens pasan en GB10 y V100.
- Decodificación especulativa con el drafter DFlash-2 Q4 para acelerar la inferencia.
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Apple Silicon: un desarrollador puede ejecutar el modelo en un M5 Pro o M5 Ultra con la variante `5.8bpw-nax` y atender consultas sobre imágenes y texto sin enviar datos a la nube, con 12,5–27,7 tok/s en `c=1` y hasta 174,9 tok/s con `--parallel 16` en M5 Ultra.
- Análisis de documentos extensos con contexto de 1M tokens: el modelo puede ingerir manuales técnicos, expedientes o repositorios completos y responder preguntas sobre ellos; los tests NIAH a 960K tokens en V100 y a 128K en GB10 confirman la recuperación de información en ventanas muy largas.
- Generación de código asistida en estación de trabajo: con el drafter DFlash-2 Q4 se alcanzan 25,6 tok/s en tareas de código en M5 Pro y 27,2 tok/s en V100, lo que permite integrar el modelo en flujos de autocompletado y revisión de código en local.
- Atención al cliente automatizada con contexto largo: la ventana de 1M tokens permite mantener historiales de conversación extensos y adjuntar documentación de producto o imágenes de incidencias en una misma sesión.
- Procesamiento de imágenes en el borde (edge): la variante `5.8bpw-gfx115x` para AMD Strix Halo `gfx1151` ejecuta el modelo en 20,12 GiB con 22/22 tareas de visión aprobadas, adecuado para equipos compactos sin GPU dedicada de datacenter.
- Investigación en cuantización y formatos de pesos: el repositorio incluye `SHA256SUMS`, `pack_receipt.json` y verificaciones de integridad (`verify_all_rc = 0`, `nan_inf_count = 0`, `bad_align_count = 0`), lo que lo convierte en una referencia reproducible para estudiar esquemas de cuantización mixta con SQNR medido.
- Despliegue en DGX Spark GB10 para prototipado de agentes multimodales: con 136 GB de memoria unificada y la variante `5.8bpw-sm12x`, se obtienen 62/62 en `sioq-bench lite` y 636 tok/s de prefill a 2K, adecuado para iterar en pipelines de visión-lenguaje.

## Benchmarks y rendimiento

| Plataforma / SKU | quality_suite (228) | sioq-bench lite | Vision | Rendimiento clave |
|---|---:|---:|---:|---|
| Apple M5 Ultra (`5.8bpw-nax`, NAX) | 211/228 (92,5%) | 56/62 (90,3%) | 4/4 PASS | `c=1` 26,5–27,7 tok/s; `--parallel 16` 174,9 tok/s; DFlash-2 Q4 math 57,0 tok/s (2,15×); `c=8` 127,7 tok/s (1,40×) |
| Apple M5 Pro (`5.8bpw-nax`, NAX) | 211/228 (92,5%) | — | 22/22 PASS | `c=1` 12,5 tok/s; DFlash-2 Q4 `c=1` code 25,6 / math 28,0 tok/s (2,05×–2,24×); `p=16` 102,2 tok/s (1,30×) |
| Apple M3 Ultra (`5.8bpw-nax`, SIMD) | 207–211/228 | 45/62 (97,8% comp) | 2/2 PASS | Prefill SIMD tiled `pp8K` 275,7 tok/s (4,42×); `pp2K` 275,1 tok/s; `c=1` 16,5–18,5 tok/s; arranque con 1M ctx 1,9 s |
| AMD Strix Halo `gfx1151` (`5.8bpw-gfx115x`, HIP) | 210/228 (92,1%) | 58/62 (93,5%) | 22/22 PASS | Split-KV `grid.z` `dec@32K` 12,5 tok/s (56,8×); `c=4` 31,45 tok/s; `c=16` 58,17 tok/s; arranque 1M ctx 2,2–2,3 s (33 GiB RAM) |
| NVIDIA DGX Spark GB10 (`5.8bpw-sm12x`, `sm_121a`) | 209/228 (91,7%) | 62/62 (100%) | Solo texto | `c=1` 10,4–11,2 tok/s; `pp2K` 636 tok/s; `pp8K` 573 tok/s; NIAH HIT a 16K y 128K (136.150 tok) |
| NVIDIA Tesla V100 (`sm70` repack desde `5.8bpw-sm12x`) | 209/228 (91,7%) | 59/59 (100%) | Solo texto | Split-K FlashDecoding `c=1` 27,2 tok/s; `c=4` 71,1 tok/s; `dec@32K` 25,1 tok/s; NIAH PASS a 960K ctx, 16K |

Notas de la model card: `sioq-bench lite` usó el manifiesto fijado de 62 tareas en M5 Ultra, M3 Ultra y Strix Halo, y manifiestos integrados de 62/59 tareas en GB10 y V100. La variante `5.8bpw-sm70` puede reempaquetarse sin pérdida desde `5.8bpw-sm12x` mediante `sioq_repack.py --abi sm70`.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 20,12–20,13 GiB por variante (2 shards por variante; 64,9 GB de tamaño total del repositorio con las tres variantes). El camino solo texto efectivo ocupa 16,54 GiB (5,10 bpw) excluyendo la torre de visión BF16.
- GPU y plataformas recomendadas: Apple Silicon (M5 Ultra, M5 Pro, M3 Ultra con Metal 4.1 NAX o Metal 3.2 SIMD); AMD Strix Halo `gfx1151` con ROCm/HIP; NVIDIA Blackwell / DGX Spark GB10 `sm_121a`; NVIDIA Tesla V100 `sm70` (repack desde la variante sm12x).
- Cabe en equipos de consumo y estación de trabajo: Apple M5 Pro/M5 Ultra/M3 Ultra, DGX Spark GB10 (136 GB de memoria unificada) y Strix Halo con 33 GiB de RAM asignados para contexto de 1M.
- Opciones de despliegue: la librería `tensorfold` (requerida por el formato SiOQ); el drafter DFlash-2 se invoca con `--drafter-bits 4`; el repack entre ABIs se hace con `sioq_repack.py --abi sm70`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: `c=1` entre 10,4 y 27,7 tok/s según plataforma; con decodificación especulativa DFlash-2 Q4, 25,6–57,0 tok/s; en paralelo, hasta 174,9 tok/s en M5 Ultra (`--parallel 16`) y 127,7 tok/s en `c=8`. Prefill `pp2K`/`pp8K` de 275–636 tok/s según plataforma. Arranque con contexto de 1M en 1,9–2,3 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| Muse-Glimmer-1.5-30B (SiOQ v0.9.8) | 29,78B denso | 1M | Apache 2.0 | Hugging Face (OpenSiOQ), formato SiOQ | Tres variantes ABI, cuantización mixta 5,8 bpw, drafter DFlash-2 |
| Muse-Glimmer-1.5-30B (original) | 29,78B denso | 1M | No disponible en esta ficha | Hugging Face (`meta-models`) | Pesos sin cuantizar; referencia base del repack |
| Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | No disponible | Hugging Face (`meta-models`) | Drafter oficial para decodificación especulativa DFlash-2 |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa de rendimiento frente a terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se reportan tasas de alucinación; como todo modelo generativo, existe riesgo en tareas de hechos y matemáticas, aunque los benchmarks reportados son de calidad de cuantización y rendimiento, no de fidelidad factual.
- Limitaciones de contexto o idioma: la ventana máxima es de 1M tokens, pero el rendimiento en ventanas muy largas depende de la plataforma (los tests NIAH solo se reportan para GB10 y V100). No se especifican idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B`, que no se detalla en esta ficha.
- Caveats para producción: el formato SiOQ requiere la librería `tensorfold` y no es compatible con los runners estándar (vLLM, llama.cpp, Ollama, TGI) según la información disponible; la variante para V100 (`sm70`) se obtiene por repack desde `sm12x` y no se distribuye directamente; la torre de visión solo se valida en Apple Silicon y Strix Halo (en GB10 y V100 los benchmarks son solo texto); las cifras de `sioq-bench lite` usan manifiestos distintos según plataforma, por lo que no son directamente comparables entre sí.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face (repositorio principal): https://huggingface.co/OpenSiOQ/Muse-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variantes incluidas en el repositorio: `5.8bpw-nax/`, `5.8bpw-gfx115x/`, `5.8bpw-sm12x/` (subcarpetas del repositorio principal)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
