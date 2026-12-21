# Shockem/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es un empaquetado en formato Basalt (version 2) del checkpoint BF16 sin censura `kitaniai/Qwen4-35B-A3B-Uncensored`, a su vez derivado de `Qwen/Qwen4-35B-A3B` (revision base `c06f0c1`). Lo publica el usuario Shockem y su proposito es ofrecer una version cuantizada y optimizada para inferencia con el motor Basalt, manteniendo el comportamiento sin censura del checkpoint original. La arquitectura es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B.

El pack incorpora dos mecanismos de decodificacion especulativa: el drafter oficial MTP (multi-token prediction) de Qwen y el drafter de bloques DFlash 2 de RadixArk, que Basalt usa por defecto en configuraciones de una sola GPU. Los expertos enrutados se cuantizan a NVFP4, las proyecciones densas (atencion, GDN y expertos compartidos) se guardan como filas int8 con una escala FP32 por fila, la tabla de n-gramas en Q8_0 y las hiper-conexiones en FP8 E4M3.

El modelo resulta relevante para quienes necesitan ejecutar un MoE de 35B con contexto y capacidades multimodales (incluye proyector de vision) en un unico nodo GPU, con un formato de fichero unico de 41,798 GiB que evita la fragmentacion de safetensors y aplica decodificacion especulativa de forma nativa. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con proyecciones densas, GDN e hiper-conexiones; incluye proyector de vision y drafter MTP/DFlash 2 |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 por filas con escala FP32 (proyecciones densas), Q8_0 (tabla de n-gramas, embeddings y head), FP8 E4M3 (hiper-conexiones), Q2_0 (expertos del drafter MTP), BF16 (drafter DFlash 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt `.basalt` (formato version 2), fichero unico de 41,798 GiB (44.880.788.958 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 35B parametros totales con unos 3B activos por token. El pack Basalt separa los componentes en secciones: los expertos enrutados en NVFP4 (16,875 GiB), las proyecciones densas de atencion, GDN y expertos compartidos como filas int8 (1,323 GiB), la tabla de n-gramas `per_layer_token_embd.weight` en Q8_0 procedente de 128 shards BF16 con 160.003.584 filas de 128 (la mayor parte de los 21,273 GiB de la seccion `gguf`), las hiper-conexiones en FP8 E4M3 (168 tensores, 0,329 GiB) y el proyector de vision `model.visual.*` como `vision/mmproj`.

El checkpoint sin censura aplica Heretic 2.1.0 (ablacion ortogonal que preserva la magnitud) sobre 34 tensores de proyeccion, manteniendo el layout original de Qwen incluida la vision. El pack anade dos drafters: el MTP oficial de Qwen (tensores `mtp.*` de la revision `e45bb952`, convertidos a `mtp/dense` y blobs Q2_0 `mtp/experts`) y el drafter de bloques DFlash 2 de RadixArk (`RadixArk/Qwen4-35B-A3B-Dflash2`, revision `cb9d9b21`, 5 capas, tamano de bloque 8, leyendo las capas objetivo 19, 23, 27, 31 y 35, en BF16 con 754 MiB). La decodificacion especulativa se selecciona con `--drafter dflash2` o `--drafter mtp`; en una GPU Basalt usa DFlash 2 por defecto.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen4, no verificadas con benchmarks en la informacion disponible).
- Capacidades multimodales de vision mediante el proyector `model.visual.*` incluido en el pack.
- Decodificacion especulativa nativa con drafter MTP y drafter de bloques DFlash 2, que acelera la generacion en una y varias GPU.
- Comportamiento sin censura por ablacion ortogonal de 34 tensores de proyeccion, orientado a casos donde las politicas de rechazo del modelo base resultan limitantes.
- Ejecucion en un unico fichero `.basalt` con el motor Basalt 0.7.1 (engine `02b525dd1`).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un MoE de 35B en un solo nodo GPU: el pack de 41,798 GiB con expertos NVFP4 y proyecciones int8 permite servir el modelo con Basalt y decodificacion especulativa DFlash 2 por defecto, evitando cargar decenas de shards safetensors.
- Generacion de texto sin filtros de rechazo: el checkpoint aplica ablacion ortogonal sobre 34 proyecciones, adecuado para investigacion sobre comportamiento de modelos y evaluacion de sesgos.
- Procesamiento de imagenes y texto combinados: el proyector de vision incluido permite tareas de vision-lenguaje (descripcion de imagenes, VQA) sin un componente adicional.
- Aceleracion de inferencia interactiva: con el drafter DFlash 2 (bloque 8, 5 capas) o el MTP oficial, la generacion de tokens se acelera en escenarios de baja concurrencia donde la latencia por token es critica.
- Despliegue en entornos con memoria limitada: la cuantizacion NVFP4 de expertos y int8 de proyecciones reduce la huella frente al checkpoint BF16 original, permitiendo cargar el modelo en GPUs de menor VRAM que las necesarias para BF16.
- Investigacion sobre decodificacion especulativa: el pack expone dos drafters alternativos seleccionables por linea de comandos, util para comparar MTP frente a DFlash 2 en el mismo modelo objetivo.
- Evaluacion de modelos sin censura en pipelines de agentes: al mantener el layout upstream y el proyector de vision, puede integrarse en flujos existentes de Qwen4 sin cambios de arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ocupa 41,798 GiB; con los expertos en NVFP4 (16,875 GiB), proyecciones int8 (1,323 GiB), tabla de n-gramas Q8_0 (mayor parte de 21,273 GiB) e hiper-conexiones FP8 (0,329 GiB), se requiere al menos ~42 GiB de VRAM para cargar el pack completo, mas overhead de contexto y KV cache.
- GPU recomendadas: no disponible de forma explicita; por tamano, GPUs con 48 GB o mas (A6000, L40S, A100 80GB, H100) son las candidatas naturales. El autor menciona una configuracion de tres GPUs peer con `--spec 2` que alcanzo READY.
- Cabe en consumer GPU: no en GPUs de 24 GB (RTX 4090) con el pack completo; requeriria cuantizacion adicional o descarga parcial de secciones, no documentada.
- Opciones de despliegue: Basalt 0.7.1 (engine `02b525dd1`) con `basalt serve models/Qwen4-35B-A3B-Uncensored-NVFP4.basalt`; descarga con `hf download Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt Qwen4-35B-A3B-Uncensored-NVFP4.basalt --local-dir models`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Basalt (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Basalt v2, 41,798 GiB | Pack NVFP4 + int8 con drafters MTP y DFlash 2 |
| kitaniai/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | no disponible | safetensors BF16 | Checkpoint base sin censura, sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | safetensors | Modelo oficial de Qwen, con censura |
| Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt | 35B totales / 3B activos | no disponible | no disponible | Basalt v2 | Variante con abliteracion completa, no solo ablacion ortogonal |

## Limitaciones y advertencias

- El modelo es una version sin censura: puede generar contenido que los modelos alineados rechazan, con implicaciones legales y de seguridad en produccion.
- La ablacion ortogonal sobre 34 tensores de proyeccion puede degradar capacidades respecto al modelo base; no hay benchmarks publicados que lo cuantifiquen.
- Riesgo de alucinacion: no evaluado en la informacion disponible; inherente a modelos de lenguaje de este tamano.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- Los idiomas soportados no estan documentados.
- Requiere el motor Basalt 0.7.1 o superior; no es compatible con ecosistemas estandar como llama.cpp, vLLM u Ollama segun la informacion disponible.
- El pack ocupa 41,798 GiB, lo que exige hardware de gama alta; no cabe en GPUs consumer de 24 GB.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir politicas de proveedores o normativas sectoriales.
- La version anterior del upload (47.149.995.709 bytes) fallaba al cargar por duplicidad de nombres de hiper-conexiones en `hc_fp8` y el pool denso; usar la version actual (44.880.788.958 bytes).

## Enlaces

- Hugging Face: https://huggingface.co/Shockem/Qwen4-35B-A3B-Uncensored-Basalt
- Checkpoint base sin censura: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante abliterada: https://huggingface.co/Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
