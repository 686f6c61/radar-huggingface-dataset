# OrtariaCore/Glimmer-3090-GGUF

## Resumen

Glimmer-3090-GGUF es un repositorio de cuantizaciones GGUF del modelo Muse-Glimmer-1.5-30B de Meta, publicado por OrtariaCore para ejecutar un modelo de 30.000 millones de parametros en una unica RTX 3090. El repositorio no contiene cuantizaciones propias: aloja copias sin modificar de los ficheros GGUF de unsloth/Muse-Glimmer-1.5-30B-GGUF para garantizar la disponibilidad de los ficheros empleados en sus mediciones.

El valor anadido reside en el motor de inferencia asociado, Glimmer-3090 (repositorio GitHub de OrtariaCore), que combina decodificacion especulativa con un drafter DFlash2, una cache KV cuantizada a Q4_1 en las capas globales y kernels de atencion INT8 aproximada. Segun las mediciones del autor en una sola RTX 3090 bajo Linux, este stack mejora entre un 14 % y un 26 % la generacion y entre un 41 % y un 69 % el prefill frente a llama.cpp estandar, manteniendo contexto de hasta 1M tokens con ligeras perdidas de recuperacion.

La relevancia actual es practica: demuestra que un modelo de 30B en Q4_K_XL (15,7 GB) cabe en los 24 GB de una GPU de consumo y que la decodificacion especulativa con un drafter de 1,9 GB permite ganancias de velocidad sustanciales sin cambiar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; el nombre del modelo indica 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (segun las pruebas del autor; no se especifica el maximo nativo del modelo base) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL) para el modelo principal; Q4_K_M para el drafter DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso adicional de Meta) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de atencion, capas, composicion del dataset o fases de entrenamiento como RLHF o DPO). El repositorio se limita a distribuir dos ficheros GGUF: el modelo principal en cuantizacion UD-Q4_K_XL (15.686.273.120 bytes) y un drafter DFlash2 en Q4_K_M (1.883.987.232 bytes) empleado para decodificacion especulativa.

La innovacion tecnica documentada corresponde al motor Glimmer-3090, no a los pesos: decodificacion especulativa con el drafter DFlash2, cache KV cuantizada a Q4_1 en las capas globales, kernels de atencion INT8 aproximada para contextos largos, micro-batch de prefill de 2048 tokens y un cargador con hasta 4 hilos lectores que reduce el tiempo de arranque de 25,4 s a 12,3 s en frio. El autor advierte que la comparativa frente a llama.cpp no usa los mismos ajustes (el baseline emplea cache KV F16 y micro-batch de 512), por lo que parte de la ganancia de prefill procede del micro-batch mayor.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento, codigo, prosa, JSON y matematicas: el autor evaluo 12 textos de estas categorias en sus pruebas de rendimiento.
- Contexto largo: recuperacion de codigos en ventanas de hasta 1M tokens (14/16 y 5/6 o 6/6 segun configuracion en las pruebas descritas).
- Decodificacion especulativa mediante drafter DFlash2, con parametros de muestreo recomendados por Meta: temperature 1, top_p 0.95, top_k 64.
- Compatible con endpoints (etiqueta endpoints_compatible) y con llama.cpp.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada; el autor indica explicitamente que vision y peticiones paralelas no han sido probadas.

## Casos de uso

- Asistente de codigo local en una RTX 3090: el modelo en Q4_K_XL ocupa 15,7 GB y deja margen para la cache KV; con el drafter DFlash2 se obtienen 111-124 tok/s de generacion y 1.982-2.408 tok/s de prefill, adecuado para autocompletado y edicion interactiva en estaciones de trabajo con una sola GPU de consumo.
- Analisis de documentos extensos: el soporte de hasta 1M tokens con recuperacion de codigos verificada (14/16 en un test) permite procesar contratos, informes o bases de codigo completas en una unica pasada, aunque con divergencia KL de 0,0553 frente a atencion exacta a 128K.
- Generacion de JSON estructurado en pipelines de datos: el modelo produce JSON (aunque la ganancia del motor es menor, entre -1 % y +12 %), util para extraccion de campos en procesos batch donde el throughput de prefill de 2.321 tok/s a 32K reduce el coste por documento.
- Prototipado de agentes conversacionales multietapa: la etiqueta conversational y la ventana larga permiten mantener historiales extensos de interaccion; el autor no ha probado tool calling ni peticiones paralelas, por lo que requiere validacion propia.
- Evaluacion e investigacion de decodificacion especulativa: el repositorio incluye hashes SHA-256 de ambos GGUF y un benchmark reproducible (12 textos, 2 muestreos, 384 tokens generados) que sirve como referencia para comparar drafter y configuraciones de cache KV.
- Despliegue de inferencia en servidor con llama.cpp: el motor expone un servidor compatible con endpoints; el arranque en caliente es de 3,9 s con 4 hilos lectores, lo que facilita reinicios frecuentes en entornos de desarrollo.
- Razonamiento y matematicas en local sin conexion: al ser pesos abiertos bajo Apache 2.0 y caber en 24 GB, es viable en entornos con requisitos de privacidad donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

| Generacion (tok/s) | llama.cpp baseline | Glimmer-3090 | Ganancia mediana por ejecucion |
|---|---:|---:|---:|
| 512 tokens | 96,7 | 111,3 | +26 % |
| 8K | 86,7 | 107,9 | +26 % |
| 32K | 79,5 | 112,4 | +21 % |
| 128K (un texto, 2 muestreos) | 108,7 | 124,4 | +14 % |

| Prefill (tok/s) | llama.cpp baseline | Glimmer-3090 | Ganancia |
|---|---:|---:|---:|
| 512 tokens | 1.407 | 1.988 | +41 % |
| 8K | 1.537 | 2.408 | +57 % |
| 32K | 1.458 | 2.321 | +59 % |
| 128K | 1.176 | 1.982 | +69 % |

| Arranque hasta servidor listo | Memoria mapeada (anterior) | 4 hilos lectores |
|---|---:|---:|
| Fichero fuera de la cache de paginas (2 ejecuciones) | 25,4 s | 12,3 s |
| Fichero en cache de paginas (3 ejecuciones, mediana) | 4,6 s | 3,9 s |

Condiciones: mismos GGUF y misma sesion en una RTX 3090; DFlash2 en ambos lados; hasta 32K con 12 textos (codigo, prosa, JSON, matematicas), 2 muestreos de 384 tokens, con Glimmer-3090 mas rapido en 68 de 72 ejecuciones. El baseline usa llama.cpp `79513e8`, cache KV F16 y `-ub 512`; Glimmer-3090 usa cache KV Q4_1 en capas globales y `-ub 2048`. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF principal Q4_K_XL ocupa 15,7 GB; el drafter DFlash2, 1,9 GB; con cache KV cuantizada Q4_1 el conjunto cabe en los 24 GB de una RTX 3090 segun las pruebas del autor.
- GPU recomendadas: RTX 3090 (unica GPU probada). Otras GPU, Windows, vision y peticiones paralelas no han sido probadas.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB; no hay datos para tarjetas con menos VRAM.
- Despliegue: llama.cpp con el motor Glimmer-3090 (repositorio GitHub); el repositorio declara compatibilidad con endpoints.
- Latencia y throughput: 111,3-124,4 tok/s de generacion y 1.988-2.408 tok/s de prefill segun longitud de contexto; arranque en frio de 12,3 s y en caliente de 3,9 s con 4 hilos lectores.
- Ajustes relevantes: `LLAMA_LOAD_THREADS` para limitar hilos de carga; `GGML_CUDA_G256_MAX_KV=262144` y `GGML_CUDA_FATTN_INT8_MAX_KV=262144` para usar kernels antiguos por encima de 262.144 tokens; `--spec-draft-n-max 15` en el script de lanzamiento para recuperacion a 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer-3090-GGUF (copia de Muse-Glimmer-1.5-30B) | 27,85B (metadatos) | Hasta 1M (probado) | 111-124 tok/s gen; 1.988-2.408 tok/s prefill en RTX 3090 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | Mismo modelo base | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face; origen de los GGUF |
| meta-models/Muse-Glimmer-1.5-30B | 30B (segun nombre) | No disponible | No disponible | Apache 2.0 + politica de uso | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es sin perdidas: la cache KV esta cuantizada y la atencion INT8 es aproximada; a 128K la divergencia KL frente a atencion exacta fue de 0,0553 (0,0715 con los kernels nuevos desactivados).
- Contexto de 1M con recuperacion imperfecta: 14/16 codigos frente a 15/16 con ajustes anteriores en un test; 5/6 con `--spec-draft-n-max 7` y 6/6 con 15 en otro.
- La ganancia en JSON es escasa: -1 % a 512, +8 % a 8K y +12 % a 32K.
- La comparativa con llama.cpp no usa ajustes identicos (cache KV F16 y `-ub 512` en el baseline frente a Q4_1 y `-ub 2048`), por lo que las ganancias de prefill no son atribuibles solo a los kernels.
- Solo probado en una RTX 3090 bajo Linux; otras GPU, Windows, vision y peticiones paralelas no estan validadas.
- Los tiempos de arranque en frio se midieron en una VM con disco virtual y dependen del almacenamiento.
- Riesgo de alucinacion y sesgos: no hay informacion disponible; al ser un modelo de 30B en cuantizacion de 4 bits, conviene validar salidas en produccion.
- Licencia: Apache 2.0, pero el modelo base remite a la politica de uso de Meta, que debe revisarse antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de adopcion ni mantenimiento continuado por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrtariaCore/Glimmer-3090-GGUF
- Motor de inferencia (GitHub): https://github.com/OrtariaCore/Glimmer-3090
- Instrucciones de compilacion y lanzamiento: https://github.com/OrtariaCore/Glimmer-3090#quick-start
- GGUF de origen (unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Politica de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Proyecto Strata: https://github.com/Niko1221/Strata
