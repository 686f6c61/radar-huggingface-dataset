# pardis-studio/embeddings

## Resumen

`pardis-studio/embeddings` es un repositorio de modelos de embedding empaquetados y cuantizados por Pardis Studio en su formato propietario `PRDS0001` (`.prds`), pensado para inferencia en CPU con `mmap` de solo lectura alineado a páginas de 4 KiB y paneles SIMD pre-empaquetados. El repositorio agrupa dos modelos distintos: `Harrier OSS v1 270M` de Microsoft para embeddings de texto multilingüe, y `SigLIP 2 Base Patch16 NaFlex` de Google para embeddings visión-texto. Ambos se distribuyen con tokenizadores compartidos en formato `ASMTOK01` y arenas estáticas `PLAN0001` que, según el autor, reducen la RAM de trabajo un 31,5 % en Harrier y un 27,0 % en SigLIP 2.

El interés práctico del paquete es que ofrece cuantizaciones verificadas (bf16, f32, q8_0, q8_table, q4_0 y selective_mix) con compuertas de paridad coseno estrictas (`ue_p95 <= 5e-3`) frente a la referencia, lo que permite desplegar pipelines RAG y búsqueda multimodal en hardware sin GPU. El modelo por defecto, `q8_table`, ocupa 277,8 MiB para Harrier 270M y 392,3 MiB para SigLIP 2 Base, tamaños compatibles con portátiles y servidores modestos.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 20 de diciembre de 2026 y ocupa 7,6 GB en total. La licencia del repositorio es Apache-2.0, aunque cada subdirectorio incluye su propia licencia y un `manifest.json` que fija el repositorio y la revisión upstream exactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos empaquetados: Harrier OSS v1 270M (transformer de texto) y SigLIP 2 Base Patch16 NaFlex (vision-texto con patch 16 y resolución flexible) |
| Parametros totales | 270M en Harrier OSS v1 270M; tamano de SigLIP 2 Base no disponible en la informacion proporcionada |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, f32, q4_0, q8_0, q8_table (por defecto), selective_mix |
| Idiomas soportados | Harrier: multilingue (etiqueta `persian` en el repo, ejemplo en persa); SigLIP 2: no disponible |
| Licencia | Apache-2.0 para el repositorio; Harrier OSS v1 270M: MIT; SigLIP 2 Base Patch16 NaFlex: Apache-2.0 |
| Formato de pesos | PRDS0001 (`.prds`), con arenas estaticas PLAN0001 y tokenizadores ASMTOK01 (`.asmtok`) |
| Dimension de embedding | No disponible |
| Pipeline | feature-extraction |
| Libreria | pardis-studio |
| Tamano del repositorio | 7,6 GB |

## Arquitectura y entrenamiento

El repositorio no contiene modelos entrenados por Pardis Studio, sino builds pre-empaquetados y cuantizados de modelos upstream. Harrier OSS v1 270M procede de `microsoft/harrier-oss-v1-270m` y se orienta a embeddings de texto multilingüe; SigLIP 2 Base Patch16 NaFlex procede de `google/siglip2-base-patch16-naflex` y se orienta a embeddings conjuntos de imagen y texto con resolución nativa flexible (NaFlex) y parches de 16 píxeles. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en ninguno de los dos modelos upstream.

La innovación técnica del paquete es el contenedor `PRDS0001`: un formato de solo lectura mapeado en memoria con alineación de 64 bytes y 4 KiB, paneles SIMD pre-empaquetados, hash SHA-256 embebido y arenas estáticas `PLAN0001` que reservan los buffers de inferencia por adelantado. Según el autor, esto reduce la RAM de trabajo un 31,5 % en Harrier y un 27,0 % en SigLIP 2 respecto a la ejecución sin arena estática. Las cuantizaciones `q8_table`, `bf16` y `q8_0` superan la compuerta de paridad coseno `ue_p95 <= 5e-3` en CPU; `q4_0` está marcada como experimental.

## Capacidades

- Extracción de embeddings de texto multilingüe con Harrier OSS v1 270M (feature-extraction).
- Extracción de embeddings de imagen y de texto para recuperación cruzada con SigLIP 2 Base Patch16 NaFlex.
- Procesamiento de imágenes con resolución flexible (NaFlex) y parches de 16 píxeles.
- Inferencia en CPU con `mmap` de solo lectura y paneles SIMD pre-empaquetados.
- Tokenizadores compartidos `ASMTOK01` (`.asmtok`) para Harrier y SigLIP 2.
- Cuantizaciones seleccionables por equilibrio calidad/tamaño (`q8_table` por defecto, `bf16` alta calidad, `f32` referencia).
- Soporte de tool calling, agentes, generación de texto, razonamiento y matemáticas: no disponible (son modelos de embedding, no generativos).
- Capacidades de visión generativa o audio: no disponibles.

## Casos de uso

- Búsqueda semántica multilingüe en CPU: indexar documentos con Harrier 270M en `q8_table` (277,8 MiB) y servir consultas en servidores sin GPU, con la ventaja de que el contenedor `mmap` permite compartir el modelo entre procesos sin duplicar memoria residente.
- RAG sobre corpus en persa y otros idiomas: el ejemplo de la model card (`سلام دنیا`) y la etiqueta `persian` indican soporte para recuperación en persa; usar `bf16` (511,5 MiB) si la precisión de recuperación es crítica y `q8_table` si prima el rendimiento.
- Búsqueda multimodal imagen-texto: emplear SigLIP 2 Base Patch16 NaFlex para indexar catálogos de imágenes y recuperar por consulta textual, o viceversa, con `q8_table` (392,3 MiB) en máquinas sin GPU.
- Deduplicación y clustering de imágenes: calcular embeddings con SigLIP 2 y agrupar por similitud coseno para detectar duplicados en repositorios de medios, aprovechando la resolución flexible NaFlex para lotes de imágenes heterogéneas.
- Filtrado de contenido y moderación: generar embeddings de texto con Harrier y comparar contra prototipos de categorías para clasificación zero-shot en pipelines de moderación con latencia baja en CPU.
- Sistemas de recomendación por similitud: almacenar embeddings de ítems (texto con Harrier, imagen con SigLIP 2) en un índice vectorial y recuperar vecinos más cercanos para recomendaciones en tiempo real sin depender de GPU.
- Despliegue embebido en dispositivos: el formato `PRDS0001` con `mmap` y arenas estáticas permite integrar los modelos en aplicaciones de escritorio o edge con presupuesto de RAM reducido, usando `q8_table` o `selective_mix` (410,2 MiB en Harrier, 520,9 MiB en SigLIP 2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta compuertas de paridad interna frente a la referencia: `q8_table`, `bf16` y `q8_0` cumplen `ue_p95 <= 5e-3` de similitud coseno en CPU, y las arenas estáticas reducen la RAM de trabajo un 31,5 % (Harrier) y un 27,0 % (SigLIP 2). No hay datos de MMLU, MTEB, ImageNet u otros benchmarks públicos.

## Requisitos de hardware

- VRAM: no aplica; el paquete está orientado a inferencia en CPU con `mmap` de solo lectura.
- RAM aproximada por cuantización en Harrier 270M: `q8_table` 277,8 MiB, `q4_0` 380,0 MiB, `selective_mix` 410,2 MiB, `q8_0` 427,8 MiB, `bf16` 511,5 MiB, `f32` 1022,7 MiB, más 42,4 MiB del tokenizador `harrier.asmtok`.
- RAM aproximada por cuantización en SigLIP 2 Base: `q8_table` 392,3 MiB, `q4_0` 483,1 MiB, `selective_mix` 520,9 MiB, `q8_0` 568,1 MiB, `bf16` 716,7 MiB, `f32` 1431,4 MiB, más 45,8 MiB del tokenizador `siglip2.asmtok`.
- GPU recomendadas: no disponibles; el autor enfatiza la ruta de CPU. No se documenta soporte CUDA ni ROCm.
- Cabe en cualquier GPU de consumo y en CPU de portátil: el modelo por defecto de cada familia ocupa menos de 400 MiB.
- Opciones de despliegue: CLI `pardis-studio` (por ejemplo `pardis-studio embed harrier-embed --model ... --tokenizer ... --text ... --threads 4`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona el parámetro `--threads 4` en el ejemplo de uso, pero no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harrier OSS v1 270M (este repo, empaquetado PRDS0001) | 270M | no disponible | PRDS0001, ASMTOK01 | MIT (upstream) | Hugging Face, 0 descargas |
| Harrier OSS v1 270M (upstream `microsoft/harrier-oss-v1-270m`) | 270M | no disponible | safetensors (formato upstream no detallado) | MIT | Hugging Face |
| SigLIP 2 Base Patch16 NaFlex (este repo, empaquetado PRDS0001) | no disponible | no disponible | PRDS0001, ASMTOK01 | Apache-2.0 | Hugging Face, 0 descargas |
| SigLIP 2 Base Patch16 NaFlex (upstream `google/siglip2-base-patch16-naflex`) | no disponible | no disponible | safetensors (formato upstream no detallado) | Apache-2.0 | Hugging Face |

La comparativa relevante es frente a los propios modelos upstream: el paquete de Pardis Studio no cambia la arquitectura ni los pesos de referencia, sino el formato de empaquetado y la cuantización, con la ventaja de un contenedor `mmap` y cuantizaciones verificadas, y la desventaja de requerir la librería `pardis-studio` en lugar de las herramientas estándar del ecosistema. No se dispone de datos para comparar con otros modelos de embedding de tamaño similar (por ejemplo, familia BGE o E5) porque no aparecen en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (20 de diciembre de 2026): no hay evidencia de uso en producción ni validación independiente.
- El formato `PRDS0001` y la librería `pardis-studio` son propietarios; la portabilidad a vLLM, llama.cpp, Ollama o TGI no está documentada, lo que ata el despliegue al CLI del autor.
- Las cuantizaciones `q4_0` están marcadas como experimentales; solo `q8_table`, `bf16` y `q8_0` tienen paridad verificada frente a la referencia.
- La paridad reportada (`ue_p95 <= 5e-3`) es una métrica interna del autor sin benchmark público que la respalde en tareas downstream (recuperación, clasificación, etc.).
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma más allá de la etiqueta `persian` y el ejemplo en persa; el resto de idiomas soportados por Harrier no está detallado en el repositorio.
- La licencia Apache-2.0 del repositorio convive con licencias upstream distintas (MIT para Harrier, Apache-2.0 para SigLIP 2); conviene revisar el `LICENSE` y el `manifest.json` de cada subdirectorio antes de uso comercial.
- El tamaño total del repositorio (7,6 GB) incluye todas las cuantizaciones de ambos modelos; descargar solo el archivo `.prds` y el `.asmtok` necesarios reduce el consumo a unos pocos cientos de MiB.
- No hay información sobre longitud de contexto, dimensión de embedding ni requisitos de versión de la librería `pardis-studio`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pardis-studio/embeddings
- Motor y código fuente: https://github.com/pardis-studio
- Índice legible por máquina: `catalog.json` dentro del repositorio
- Modelo upstream Harrier OSS v1 270M: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Modelo upstream SigLIP 2 Base Patch16 NaFlex: https://huggingface.co/google/siglip2-base-patch16-naflex
