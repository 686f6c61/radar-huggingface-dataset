# OrtariaCore/GlimmerChonk-3090-GGUF

## Resumen

GlimmerChonk-3090-GGUF es un paquete de archivos GGUF publicados por OrtariaCore para ejecutar el modelo Muse Glimmer 1.5 30B, desarrollado originalmente por Meta, en una única GPU RTX 3090. El repositorio no contiene pesos cuantizados propios: son copias sin modificar de los GGUF de unsloth/Muse-Glimmer-1.5-30B-GGUF y del proyector de visión de meta-models/Muse-Glimmer-1.5-30B-GGUF, alojadas para mantener disponibles los archivos exactos con los que se validaron las cifras del motor OrtariaCore.

El valor principal del repositorio es la configuración probada de cuantización y decodificación especulativa: 15,7 GB para el modelo principal en Q4_K_XL, 1,9 GB para el borrador DFlash2 en Q4_K_M y 1,7 GB para el proyector de visión en INT4, lo que permite mantener un contexto de hasta 1M tokens en 24 GB de VRAM mediante caché KV cuantizada Q4_1 e atención INT8 aproximada. El modelo base es un transformer con 27.854.794.240 parámetros en metadatos del Hub y ventana de contexto de hasta 1M tokens según las pruebas del autor.

Es relevante para desarrolladores que necesitan desplegar un modelo conversacional multimodal de casi 28B parámetros en hardware de consumo, con métricas verificables de throughput y prefill, y conocer de antemano los compromisos de precisión que introduce la cuantización de la caché KV a contextos muy largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse Glimmer 1.5 30B); decodificación especulativa con borrador DFlash2 |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (probado; advertido como no sin pérdidas) |
| Tipos de cuantizacion | Modelo principal: Q4_K_XL (UD); borrador DFlash2: Q4_K_M; proyector de visión: INT4; caché KV: Q4_1 en capas globales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Tamaños y hashes de los archivos:

| Archivo | Bytes | SHA-256 |
|---|---:|---|
| `Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf` | 15.686.273.120 | `638bff03d01a73b9a6efb869f8044e629f42664e947d1fc41956cdc192d584fa` |
| `dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf` (borrador DFlash2) | 1.883.987.232 | `06617fd223cfaaa9ced6eb06d926a63e28b91f3ddfe9601de39933203f0e4be9` |
| `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` (visión) | 1.664.293.760 | `7b7ccaf0d05732d42c6c41add16616086cffdf426c7c55b9460db82429da2827` |

Tamaño total del repositorio: 19,2 GB.

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO del modelo base Muse Glimmer 1.5 30B. Lo que sí documenta el autor es la arquitectura de inferencia: decodificación especulativa con un borrador DFlash2 de 1,88 GB en Q4_K_M, caché KV cuantizada Q4_1 en las capas globales y atención INT8 aproximada en el motor OrtariaCore, con micro-batch de 2048 tokens.

La innovación destacable del paquete es la combinación de estas técnicas para sostener contextos de 128K y 1M tokens en una sola RTX 3090. Las pruebas comparan dos configuraciones completas: la línea base usa llama.cpp commit `79513e8` con caché KV F16 y `-ub 512`, mientras que Glimmer-3090 usa caché KV Q4_1 y `-ub 2048`; el propio autor advierte que parte de la mejora en prefill proviene del micro-batch mayor. El muestreo empleado es el recomendado por Meta: temperatura 1, top_p 0,95, top_k 64.

## Capacidades

- Generación de texto conversacional en múltiples turnos, con pipeline `text-generation`.
- Decodificación especulativa integrada mediante el borrador DFlash2, orientada a reducir la latencia de generación.
- Entrada de imágenes mediante el proyector de visión INT4: el autor verificó tablas, gráficos y logotipos en 4 peticiones cortas, y dos imágenes simultáneas.
- Contexto largo: hasta 1M tokens con los kernels nuevos, 262.144 tokens con los kernels antiguos.
- Generación de código, prosa, JSON y matemáticas, presentes en el conjunto de pruebas de 12 textos.
- Generación de páginas web en un solo disparo (se muestran tres ejemplos: panadería, sintetizador y sistema solar).
- Compatible con endpoints (`endpoints_compatible` según las etiquetas del Hub).
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidad de entrada de vídeo: no probada según el autor.

## Casos de uso

- Atención al cliente con contexto largo: el modelo puede mantener conversaciones multi-turno con historiales extensos gracias a una ventana de hasta 1M tokens, aunque con la advertencia de recuperación imperfecta a longitudes extremas (14/16 códigos recuperados en una prueba, 15/16 con la configuración anterior).
- Asistentes sobre documentación técnica extensa: indexación implícita en contexto de manuales o repositorios de hasta 128K tokens, donde el autor reporta recuperación completa de códigos de prueba y una divergencia KL de 0,0553 frente a atención exacta.
- Generación de código en pipelines de desarrollo: el conjunto de pruebas incluye código y JSON; a 8K y 32K el autor reporta mejoras de velocidad de generación del 26 % y el 21 % sobre llama.cpp con la configuración de referencia.
- Análisis de documentos con tablas y gráficos: el proyector de visión INT4 permite extraer valores de tablas, gráficos y logotipos, verificado en 4 peticiones cortas con todos los valores esperados encontrados.
- Generación automática de páginas web: el autor documenta generación de páginas HTML en un solo disparo con prompts de panadería, sintetizador y sistema solar, útil para prototipado rápido de maquetas.
- Servicio de inferencia en estación de trabajo con una sola GPU: el paquete cabe en 24 GB de VRAM con contexto de 128K (unos 22,3 GB con visión según el autor), lo que permite desplegar un modelo de 28B parámetros en un equipo individual.
- Procesamiento de JSON estructurado en integraciones: aunque la mejora de velocidad en JSON es modesta (-1 % a 512 tokens, +8 % a 8K, +12 % a 32K), el modelo mantiene la generación de JSON dentro de las tareas evaluadas.
- Arranque rápido en entornos con almacenamiento lento: el cargador con 4 hilos lectores reduce el tiempo de arranque en frío de 25,4 s a 12,3 s, relevante para contenedores o máquinas virtuales con disco virtual.

## Benchmarks y rendimiento

Generación (tokens por segundo, una RTX 3090, mismos GGUF y misma sesión):

| Generación | llama.cpp base | Glimmer-3090 | Ganancia mediana por ejecución |
|---|---:|---:|---:|
| 512 | 96,7 | 111,3 | +26 % |
| 8K | 86,7 | 107,9 | +26 % |
| 32K | 79,5 | 112,4 | +21 % |
| 128K (un texto, 2 muestras) | 108,7 | 124,4 | +14 % |

Prefill (tokens por segundo):

| Prefill | llama.cpp base | Glimmer-3090 | Ganancia |
|---|---:|---:|---:|
| 512 | 1.407 | 1.988 | +41 % |
| 8K | 1.537 | 2.408 | +57 % |
| 32K | 1.458 | 2.321 | +59 % |
| 128K | 1.176 | 1.982 | +69 % |

Metodología: hasta 32K, 12 textos (código, prosa, JSON, matemáticas), 2 muestras cada uno, 384 tokens generados; Glimmer-3090 fue más rápido en 68 de 72 ejecuciones. A 128K las columnas son medias de 2 muestras y la ganancia es su cociente. La línea base usa caché KV F16 y `-ub 512`; Glimmer-3090 usa caché KV Q4_1 y `-ub 2048`, por lo que la comparación es entre configuraciones completas.

Arranque hasta servidor listo:

| Escenario | Memory-mapped | 4 hilos lectores |
|---|---:|---:|
| Archivo fuera de la caché de páginas de Linux (2 ejecuciones) | 25,4 s | 12,3 s |
| Archivo ya en caché de páginas (3 ejecuciones, mediana) | 4,6 s | 3,9 s |

Páginas web: 4 prompts con 2 semillas; Glimmer-3090 tuvo mayor tok/s en las 8 páginas y empleó un 12 % menos de tiempo por cada 1.000 tokens. El autor advierte que una ejecución por motor no dice nada sobre la calidad de la página.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 22,3 GB con contexto de 128K y proyector de visión activo, según el autor; el tamaño nominal de los pesos es de 19,2 GB (15,7 GB modelo + 1,9 GB borrador + 1,7 GB visión).
- GPU recomendadas: RTX 3090, la única probada. Otras GPU no están testeadas.
- Cabe en GPU de consumo de 24 GB, como la RTX 3090; no se documenta comportamiento en tarjetas de 12-16 GB porque el modelo principal por sí solo ocupa 15,7 GB.
- Opciones de despliegue: motor OrtariaCore (el recomendado y soportado actualmente); llama.cpp (la versión antigua con la que se midieron las cifras ya no está en línea); Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: 111,3 tok/s a 512 tokens, 112,4 tok/s a 32K y 124,4 tok/s a 128K en generación; prefill de 1.988 a 2.408 tok/s hasta 32K. Arranque en frío de 12,3 s con 4 hilos lectores y 3,9 s con archivo en caché de páginas.
- Ajustes relevantes: `LLAMA_LOAD_THREADS` para limitar hilos de carga (máximo 4 y nunca más de la mitad de los núcleos lógicos); `GGML_CUDA_G256_MAX_KV=262144` y `GGML_CUDA_FATTN_INT8_MAX_KV=262144` para usar kernels antiguos por encima de 262.144 tokens.
- Entorno probado: Linux únicamente; Windows no está testeado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---:|
| GlimmerChonk-3090-GGUF (OrtariaCore) | 27.854.794.240 (pesos del Hub) | Hasta 1M tokens (probado) | Apache 2.0 | 19,2 GB, 1.406 descargas |
| Meta Muse Glimmer 1.5 30B GGUF (meta-models) | Base del paquete | 1M tokens | Apache 2.0 | Repositorio de origen del proyector de visión |
| Unsloth Muse Glimmer 1.5 30B GGUF (unsloth) | Base del paquete | 1M tokens | Apache 2.0 | Repositorio de origen de los GGUF cuantizados |

Los tres repositorios comparten los mismos pesos de partida: GlimmerChonk-3090-GGUF es un espejo sin modificar de los archivos de unsloth y meta-models, con la diferencia de añadir los hashes, las cifras de rendimiento del motor OrtariaCore y el script de lanzamiento. No hay modelos comparables de terceos disponibles en la información proporcionada.

## Limitaciones y advertencias

- No sin pérdidas: la caché KV está cuantizada y la atención INT8 es aproximada. A 128K, la divergencia KL frente a atención exacta pasó de 0,0715 (caché Q4_1, kernels nuevos desactivados) a 0,0553.
- Contexto de 1M tokens: en una prueba se recuperaron 14/16 códigos frente a 15/16 con la configuración anterior; en otra, 5/6 con `--spec-draft-n-max 7` y 6/6 con 15, el valor del script de lanzamiento.
- La ganancia en JSON es escasa: -1 % a 512, +8 % a 8K y +12 % a 32K.
- Probado solo en una RTX 3090 bajo Linux; otras GPU, Windows, vídeo y peticiones en paralelo no están testeadas.
- El paquete no incluye cuantización propia: los archivos son copias literales; cualquier cambio en los repositorios de origen no se refleja aquí.
- La línea base de llama.cpp empleada en las mediciones ya no está en línea, por lo que las cifras no son reproducibles con ese código.
- Las comparativas web son de una ejecución por motor y no dicen nada sobre la calidad de la página, según el propio autor.
- Licencia Apache 2.0 heredada del modelo original; adicionalmente aplica la política de uso de Meta, documentada en `meta-models/Muse-Glimmer-1.5-30B/USAGE_POLICY.md`.
- Idiomas soportados: no disponible, lo que impide garantizar comportamiento multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; debe asumirse el riesgo habitual de modelos conversacionales de este tamaño.
- Los cargadores limitan la carga a 4 hilos lectores y nunca más de la mitad de los núcleos lógicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrtariaCore/GlimmerChonk-3090-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF de origen (modelo y borrador): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- GGUF de origen (proyector de visión): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Motor OrtariaCore: https://github.com/OrtariaCore/OrtariaCore
- Cifras e instrucciones de lanzamiento: https://github.com/OrtariaCore/Glimmer
- Instalación: https://github.com/OrtariaCore/Glimmer#install
- Resultados de páginas web (16 ejecuciones): https://github.com/OrtariaCore/Glimmer/blob/main/glimmer/results/pages.jsonl
- Política de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Strata: https://github.com/Niko1221/Strata
