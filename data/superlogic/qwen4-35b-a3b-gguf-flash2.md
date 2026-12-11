# SuperLogic/Qwen4-35B-A3B-GGUF-Flash2

## Resumen

Qwen4-35B-A3B-GGUF-Flash2 es un reempaquetado del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario SuperLogic en Hugging Face. No se trata de un modelo nuevo ni de una cuantización original: los pesos proceden de la cuantización GSQ-RCO IQ3_XXS de ISTA-DASLab, y este repositorio los reorganiza en un formato propietario ("trunk-40") para un motor de inferencia específico llamado Strata/Flash2, además de añadir una cabeza de borrador DFlash2 para decodificación especulativa. Su relevancia radica en que promete ejecutar un modelo MoE de 35.000 millones de parámetros con 3.000 millones activos en una GPU de 8 GB de VRAM, algo que los runtimes convencionales no consiguen.

El modelo base es un transformer de mezcla de expertos (MoE) con 35.037.607.040 parámetros totales y 3.000 millones activos por token (según la nomenclatura A3B), con soporte declarado para inglés y chino. Este repositorio ofrece dos vías de uso: los ficheros GGUF estándar, compatibles con llama.cpp, y los ficheros propietarios del motor Strata/Flash2, que es donde se obtienen las cifras de rendimiento publicadas.

La propuesta del autor es fundamentalmente de ingeniería de inferencia: decodificación especulativa en dos niveles, caché de expertos por capa, cuerpo K/V en RAM fijada y un umbral de confianza de borrador calibrado. El resultado medido es de aproximadamente 91,5 tok/s en 8 GB de VRAM, con perfiles de contexto de 307.200 y 524.288 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35.037.607.040 |
| Parametros activos | 3.000 millones (nomenclatura A3B) |
| Longitud de contexto | 307.200 tokens (perfil por defecto) / 524.288 tokens (perfil extendido) |
| Tipos de cuantizacion | IQ3_XXS (tronco), IQ4_NL (tabla de memoria n-gram/PLE), Q4_0 (cabeza DFlash2), BF16 (proyector de vision) |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (estandar y propietario trunk40), safetensors (checkpoint fuente del drafter) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Segun la model card del repositorio, la arquitectura incorpora una capa MTP (multi-token prediction) y una tabla de memoria n-gram/PLE que en la version original ocupa 40,96 GB en BF16 y aqui se recuantiza a IQ4_NL para dejarla en 11,5 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion de este repositorio no esta en el entrenamiento sino en la inferencia. El autor reempaqueta los pesos en un layout "trunk-40" que el motor Strata/Flash2 carga directamente, y anade una cabeza de borrador DFlash2 (213 MB en formato de runtime) junto con un perfil de enrutamiento de expertos de 40x256 que alimenta la cache por capa. Sobre esa base aplica decodificacion especulativa en dos niveles (DFlash2 mas suffix drafting con lookup), cache de expertos por capa, cuerpo K/V en RAM fijada con atencion en fp16 y un umbral de confianza de borrador fijado en 0,7. El autor declara que la numerica de los pesos no cambia respecto al IQ3_XXS original: es un release de layout y drafter, no una nueva cuantizacion.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con pipeline declarado de text-generation.
- Razonamiento configurable mediante el parametro `--reasoning-effort` (el ejemplo de la model card usa el valor `xhigh`).
- Prediccion multi-token (capa MTP) integrada en el modelo base.
- Decodificacion especulativa con aceptacion medida del 60-68% gracias a la cabeza DFlash2 y al suffix drafting.
- Soporte de vision opcional mediante el proyector `mmproj-BF16.gguf` (861 MB).
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling ni de flujos de agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en equipos de gama media: el perfil por defecto permite ejecutar un MoE de 35.000 millones de parametros con 8 GB de VRAM y alrededor de 100 tok/s, adecuado para estaciones de trabajo sin GPU de datacenter.
- Procesamiento de documentos extensos: el perfil de 524.288 tokens admite introducir libros completos, expedientes o bases de codigo en una sola pasada; la model card documenta una prueba con 464.177 tokens en contexto (88% de ocupacion) a 51,5 tok/s.
- Asistentes conversacionales en ingles o chino: el modelo cubre generacion de texto multi-turno con contexto largo, util para chat de soporte o documentacion tecnica en esos dos idiomas.
- Analisis de imagenes con el proyector de vision: tareas de descripcion, extraccion de texto o interpretacion de capturas en local, sin depender de APIs externas.
- Experimentacion en investigacion de inferencia: el repositorio documenta flags, tasas de acierto de cache y calibracion del drafter, lo que lo convierte en una base practica para estudiar decodificacion especulativa y caching de expertos.
- Despliegue con llama.cpp en maquinas de 32 GB de RAM: los shards estandar (15,5 GB + 11,5 GB) caben en un equipo convencional y se cargan automaticamente como split de dos ficheros.
- Prototipado de aplicaciones con requisitos de privacidad: al ejecutarse integramente en local, evita enviar datos a servicios en la nube, relevante para entornos con datos sensibles.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento disponibles son mediciones de inferencia del propio autor:

| Metrica | Perfil 300K | Perfil 512K |
|---|---|---|
| Contexto maximo | 307.200 tokens | 524.288 tokens |
| Velocidad de decodificacion | ~100 tok/s | 51,5 tok/s |
| Tokens en contexto medidos | no disponible | 464.177 (88%) |
| Velocidad de prefill | no disponible | 261,3 tok/s |
| Aceptacion del drafter | 60-68% | 60-68% |
| VRAM objetivo | 8 GB | 8 GB |

El autor reporta ademas que mantener el K/V en fp16 rinde mejor que int8 (59,7 frente a 49,0 en el mismo prompt) y que la cache de expertos por capa eleva la tasa de acierto del 46% al 87%.

## Requisitos de hardware

- VRAM: 8 GB es el objetivo declarado del motor Strata/Flash2; el autor reserva unos 300 MiB libres (`--vram-reserve-mib 812`) para evitar paginacion en WDDM.
- RAM del sistema: el flag `--ram-experts-gb 12` mantiene 11,3 GiB de expertos residentes en RAM; el cuerpo K/V usa 2,5 GiB en RAM fijada y 173 MiB en VRAM. Los shards estandar requieren un equipo de unos 32 GB de RAM.
- GPU: no se especifican modelos concretos; el objetivo de 8 GB sugiere GPUs de consumo como la RTX 4060 Ti de 8 GB o superiores. Para los shards estandar con `-ngl 99` se necesita capacidad suficiente para el tronco de 15,5 GB, lo que apunta a GPUs de 24 GB o a offloading parcial.
- Despliegue: llama.cpp (build con soporte Qwen4, PR #33626) para los ficheros estandar; motor Strata/Flash2 compilado con CUDA para la ruta optimizada.
- Latencia y throughput: ~100 tok/s en el perfil de 307.200 tokens y 51,5 tok/s en el de 524.288, con prefill de 261,3 tok/s en este ultimo.
- La cabeza MTP consume 1.991 MiB de VRAM adicionales segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF-Flash2 | 35.000 M | 3.000 M | 307.200 / 524.288 | Apache 2.0 | Reempaquetado con motor propio para 8 GB de VRAM |
| Qwen4-35B-A3B (base) | 35.000 M | 3.000 M | no disponible | Apache 2.0 | Modelo original de Alibaba Qwen; sin optimizaciones de runtime |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | 35.000 M | 3.000 M | no disponible | Apache 2.0 | Cuantizacion IQ3_XXS original, sin drafter ni layout propietario |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas (calidad) con modelos de la misma categoria; la comparacion disponible es de formato, licencia y optimizacion de inferencia.

## Limitaciones y advertencias

- No es un modelo nuevo: la calidad de las respuestas depende enteramente de Qwen4-35B-A3B y de la cuantizacion IQ3_XXS, que introduce perdida de precision frente a BF16.
- Los ficheros del motor Strata/Flash2 (trunk40, packs, dflash2) no son intercambiables con los shards GGUF estandar; usar el formato equivocado con el runtime equivocado no funcionara.
- El rendimiento medido (91,5-100 tok/s en 8 GB) corresponde a la ruta del motor propietario; con llama.cpp y los shards estandar las cifras seran distintas y no se documentan.
- El autor advierte de que el drafter DFlash2 "deriva" en Qwen4 y recomienda un umbral de confianza de 0,7; sin ese ajuste la aceptacion puede degradarse.
- Combinaciones de flags incompatibles: `--kv-grow` no coexiste con `--ram-experts-gb`, y la cabeza MTP consume 1.991 MiB de VRAM.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- No se documentan evaluaciones de sesgo, alucinacion o seguridad; al ser un reempaquetado, hereda los riesgos del modelo base sin analisis adicional.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de la cuantizacion upstream.
- El repositorio principal es un espejo; el canonico es SuperLogic/Qwen4-35B-A3B-Dflash2-GGUF, lo que puede afectar a la estabilidad de enlaces y descargas.
- El ecosistema es muy reciente (creado en diciembre de 2026) y con pocas descargas (2.113) y likes (5), por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SuperLogic/Qwen4-35B-A3B-GGUF-Flash2
- Repositorio canonico: https://huggingface.co/SuperLogic/Qwen4-35B-A3B-Dflash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion upstream: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor y pasos de reproduccion: https://github.com/zgsndzq/qwen4-35b-flash2
- Soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
