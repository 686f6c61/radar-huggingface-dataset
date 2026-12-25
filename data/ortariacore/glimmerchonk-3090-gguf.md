# OrtariaCore/GlimmerChonk-3090-GGUF

## Resumen

GlimmerChonk-3090-GGUF es un repositorio de ficheros GGUF para ejecutar el modelo Muse-Glimmer-1.5-30B (desarrollado originalmente por Meta y cuantizado por Unsloth) en una única GPU RTX 3090. El autor del repositorio, OrtariaCore, no modifica ni recuantiza los pesos: los aloja junto a un motor de inferencia propio, Glimmer-3090, publicado en GitHub, que incorpora decodificación especulativa DFlash2, atención INT8 aproximada y gestión optimizada de la caché KV. Los ficheros incluyen el modelo principal en Q4_K_XL (15,7 GB), un drafter DFlash2 en Q4_K_M (1,88 GB) y un proyector de visión INT4 (1,66 GB).

El valor del conjunto está en el motor más que en los pesos: sobre la misma RTX 3090 y los mismos GGUF, el autor reporta incrementos del 14 % al 26 % en velocidad de generación y del 41 % al 69 % en prefill frente a llama.cpp con configuración por defecto, además de arranque más rápido mediante carga multi-hilo y soporte de contexto de hasta 1 millón de tokens con requisitos de VRAM contenidos (unos 22,3 GB a 128K con visión). Es relevante ahora porque demuestra que un modelo de 30B con contexto largo y capacidad multimodal puede servirse localmente en hardware de consumo, con licencia Apache 2.0 heredada del modelo base.

La ficha se centra en el paquete tal como se publica: pesos cuantizados, motor de ejecución, rendimiento medido y limitaciones explícitas declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base Muse-Glimmer-1.5-30B; no se detalla en la información disponible) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; ~27,85B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M de tokens (probado con aciertos parciales de recuperación de códigos a 1M); rendimiento medido a 512, 8K, 32K y 128K |
| Tipos de cuantizacion | UD-Q4_K_XL para el modelo principal; Q4_K_M para el drafter DFlash2; INT4 para el proyector de visión (mmproj); caché KV Q4_1 en capas globales y atención INT8 aproximada en el motor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base; sujeta además a la política de uso de Meta) |
| Formato de pesos | GGUF (ficheros: Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf, dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf, mmproj-Muse-Glimmer-1.5-30B-INT4.gguf) |

## Arquitectura y entrenamiento

Los pesos son copias sin modificar de los publicados por Unsloth (modelo y drafter) y por Meta (proyector de visión). El repositorio no documenta detalles de entrenamiento del modelo base, como número de tokens, composición del dataset o uso de RLHF/DPO; esos datos corresponden a la model card de meta-models/Muse-Glimmer-1.5-30B y no están incluidos en la información proporcionada. Como base cuantizada de un modelo de unos 27,85B de parámetros, el paquete ocupa 19,2 GB en el repositorio, con el fichero principal Q4_K_XL de 15.686.273.120 bytes.

La innovación técnica está en el motor Glimmer-3090: decodificación especulativa con el drafter DFlash2 de 1,88 GB, carga de pesos con hasta 4 hilos lectores (hasta la mitad de los núcleos lógicos, configurable con LLAMA_LOAD_THREADS), caché KV cuantizada Q4_1 en las capas globales, atención INT8 aproximada para contextos largos y micro-batch de -ub 2048. Las pruebas comparan dos configuraciones completas distintas (el baseline usa llama.cpp 79513e8, KV en F16 y -ub 512), de modo que parte de la mejora en prefill proviene del mayor micro-batch. Para contextos superiores a 262.144 tokens pueden activarse los kernels antiguos con GGML_CUDA_G256_MAX_KV=262144 y GGML_CUDA_FATTN_INT8_MAX_KV=262144.

## Capacidades

- Generación de texto conversacional en el pipeline text-generation.
- Entrada de imagen mediante el proyector de visión INT4 (tablas, gráficos, logos y dos imágenes simultáneas verificadas en 4 peticiones cortas).
- Contexto largo, con pruebas de recuperación de códigos hasta 1 millón de tokens.
- Razonamiento y generación de código, prosa, JSON y matemáticas, según las categorías de los textos usados en los benchmarks del motor.
- Decodificación especulativa DFlash2 integrada en el motor, compatible con la configuración de muestreo recomendada por Meta: temperature 1, top_p 0,95, top_k 64.
- Servidor compatible con endpoints (etiqueta endpoints_compatible en el Hub).
- Capacidad multimodal de vídeo: no probada según el autor.

## Casos de uso

- Asistente de código local en puesto de trabajo: con un fichero GGUF de 15,7 GB y un motor rápido de prefill (1.988-2.408 tok/s entre 512 y 8K), se puede integrar en editores o CLI para autocompletado, generación de funciones y corrección sobre repositorios medianos sin salir de la RTX 3090.
- Análisis de documentos largos en local: el contexto de 128K con unos 22,3 GB de VRAM (incluyendo visión) permite resumir informes extensos, extraer JSON estructurado y responder preguntas sobre un documento completo en una sola máquina.
- Procesamiento de capturas y tablas: el proyector mmproj INT4 convierte capturas de gráficos, tablas o logos en texto o JSON; las pruebas del autor verificaron valores esperados en tablas y gráficos.
- Generación de páginas HTML y contenido estructurado: los incrementos de rendimiento en JSON (+8 % a 8K, +12 % a 32K) y el soporte de contextos largos lo hacen apto para producir plantillas web o salidas JSON en una pasada, como las páginas generadas de una sola vez en las pruebas.
- Estación de trabajo para evaluación de modelos: al ser pesos sin modificar y con hashes SHA-256 publicados, sirve como entorno reproducible para comparar cuantizaciones y motores de decodificación especulativa en una sola GPU.
- Servicio de chat autónomo en entorno controlado: el servidor compatible con endpoints y la licencia Apache 2.0 permiten desplegar una API interna de generación de texto con contexto medio-largo en un solo equipo.
- Recuperación de información sobre corpus muy grandes: las pruebas de recuperación de códigos a 1M de tokens (14/16 y 5-6/6 según configuración) lo sitúan como candidato experimental para búsqueda semántica en documentos de cientos de miles de tokens, aunque con margen de mejora.

## Benchmarks y rendimiento

Generación (tok/s), misma RTX 3090, mismos GGUF, DFlash2 en ambos lados:

| Contexto | llama.cpp baseline | Glimmer-3090 | Ganancia mediana |
|---|---:|---:|---:|
| 512 | 96,7 | 111,3 | +26 % |
| 8K | 86,7 | 107,9 | +26 % |
| 32K | 79,5 | 112,4 | +21 % |
| 128K (un texto, 2 repeticiones) | 108,7 | 124,4 | +14 % |

Prefill (tok/s):

| Contexto | llama.cpp baseline | Glimmer-3090 | Ganancia |
|---|---:|---:|---:|
| 512 | 1.407 | 1.988 | +41 % |
| 8K | 1.537 | 2.408 | +57 % |
| 32K | 1.458 | 2.321 | +59 % |
| 128K | 1.176 | 1.982 | +69 % |

Otras mediciones declaradas por el autor: Glimmer-3090 fue más rápido en 68 de 72 ejecuciones hasta 32K; en generación de páginas web (4 prompts, 2 semillas), mayor tok/s en las 8 páginas y un 12 % menos de tiempo por 1.000 tokens; arranque hasta servidor listo de 12,3 s (fichero fuera de caché de página) frente a 25,4 s con carga mapeada en memoria, y 3,9 s frente a 4,6 s con el fichero en caché; divergencia KL a 128K de 0,0553 con los kernels nuevos frente a 0,0715 con los kernels nuevos desactivados. No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero principal Q4_K_XL ocupa 15,7 GB en disco; con caché KV Q4_1 en capas globales y atención INT8, el autor indica unos 22,3 GB de VRAM para contexto de 128K incluyendo el proyector de visión.
- GPU recomendadas: RTX 3090 (24 GB) es la única GPU probada por el autor. Otras GPU, Windows, vídeo y peticiones en paralelo no están probadas.
- Comparación de memoria: con el paquete completo (15,7 + 1,88 + 1,66 GB) y contexto largo no cabe en GPU de consumo de 16 GB; sí entra en una RTX 3090 con 24 GB.
- Opciones de despliegue: motor propio Glimmer-3090 (script glimmer/serve.sh) sobre llama.cpp; los GGUF son compatibles con el ecosistema llama.cpp. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: generación de 107,9-124,4 tok/s y prefill de 1.982-2.408 tok/s en la RTX 3090 según contexto; arranque hasta servidor listo entre 3,9 s y 12,3 s.
- Ajustes relevantes: LLAMA_LOAD_THREADS para limitar hilos de carga; GGML_CUDA_G256_MAX_KV y GGML_CUDA_FATTN_INT8_MAX_KV para activar kernels antiguos por encima de 262.144 tokens; --spec-draft-n-max entre 7 y 15 según la prueba de 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlimmerChonk-3090-GGUF (este) | 27,85B (pesos GGUF Q4_K_XL de 15,7 GB) | Hasta 1M (probado 128K en benchmarks) | 111,3-124,4 tok/s generación y 1.982-2.408 tok/s prefill en RTX 3090 | Apache 2.0 | Hugging Face + motor en GitHub |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (origen de los pesos y drafter) | Mismo modelo base (~27,85B) | No disponible en la información proporcionada | No disponible en la información proporcionada; sirve de baseline parcial aquí | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-GGUF (origen del proyector de visión) | Mismo modelo base (~27,85B) | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache 2.0 (con política de uso de Meta) | Hugging Face |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la información proporcionada; la comparación con el baseline de llama.cpp se limita a velocidad y arranque en la misma RTX 3090.

## Limitaciones y advertencias

- Sesgos: no disponibles en la información proporcionada; dependen del modelo base y de los datos usados originalmente por Meta.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el autor advierte explícitamente que una sola ejecución por motor "no dice nada sobre la calidad de la página".
- El proceso no es sin pérdidas: la caché KV está cuantizada y la atención INT8 es aproximada; la divergencia KL a 128K es de 0,0553 (frente a 0,0715 con kernels antiguos), es decir, hay error numérico respecto a atención exacta.
- Contexto de 1M: recuperación de códigos de 14/16 con la configuración nueva frente a 15/16 con la antigua en una prueba; 5/6 con --spec-draft-n-max 7 y 6/6 con 15 en otra. El soporte de 1M no es completo ni equivalente en robustez al de 128K.
- Mejora reducida en JSON: -1 % a 512, +8 % a 8K y +12 % a 32K; no se generaliza la ganancia de velocidad a todas las tareas.
- Hardware y sistema: probado únicamente en una RTX 3090 bajo Linux; Windows, otras GPU, vídeo y peticiones concurrentes no han sido probadas.
- La comparación de rendimiento no es equivalente: el baseline usa KV en F16 y -ub 512; Glimmer-3090 usa KV Q4_1 y -ub 2048, por lo que parte de la mejora en prefill se debe al micro-batch mayor.
- Licencia: Apache 2.0 heredada del modelo base, pero se aplica además la política de uso de Meta; conviene revisar sus restricciones antes de uso comercial.
- Los ficheros GGUF están replicados sin modificar; la estrategia de cuantización y calidad de pesos depende de Unsloth y Meta, no de OrtariaCore.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OrtariaCore/GlimmerChonk-3090-GGUF
- Motor Glimmer-3090 (GitHub): https://github.com/OrtariaCore/Glimmer-3090
- Resultados completos de páginas (JSONL): https://github.com/OrtariaCore/Glimmer-3090/blob/main/glimmer/results/pages.jsonl
- Instrucciones de compilación y arranque: https://github.com/OrtariaCore/Glimmer-3090#quick-start
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Política de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- GGUF del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Pesos y drafter originales (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Proyecto Strata (gracias): https://github.com/Niko1221/Strata
