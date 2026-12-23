# YourHighnessLA/L0xRE-Qwen3.8-27B-Low-QSA

## Resumen

L0xRE-Qwen3.8-27B-Low-QSA es una cuantización GGUF de tipo denso QSA (quantized sparse attention, segun la nomenclatura del autor) del modelo Qwen3.8-27B, publicada por el usuario YourHighnessLA dentro del proyecto L0xRE-NEXT v0.2.0 RC1. El artefacto principal ocupa 11.553.493.024 bytes (unos 10,8 GiB) y esta pensado para encajar en el escalon de 12 GB de VRAM, con un cuerpo y cabeza de modelo que ocupan aproximadamente 8,38 GiB en GPU.

El paquete incluye tres ficheros GGUF: el modelo principal, un borrador Qwen3.8-27B-DFlash2-Q4_K_M para decodificacion especulativa con `n_max=7` y un proyector de vision `mmproj-Qwen3.8-27B-Q8_0` que se carga bajo demanda. La etiqueta de contexto indica 256k tokens y la licencia es Apache 2.0.

Su relevancia practica es la de un modelo de 27B de parametros nominales ejecutable en GPU de consumo (el autor reporta 11.395 MiB de pico en una RTX 3060 de 12 GB), algo poco habitual en esa clase de tamano. No obstante, el repositorio tiene cero descargas y cero likes, no publica resultados de benchmarks estandar y depende de un runtime propietario del autor (L0xRE-NEXT), por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con QSA (quantized sparse attention, segun el autor); modelo base Qwen3.8-27B |
| Parametros totales | 6.514.593.296 (metadatos del Hub); el nombre del modelo indica 27B, discrepancia no aclarada por el autor |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 256k tokens (segun tag `256k-context`) |
| Tipos de cuantizacion | GGUF QSA de nivel 12 GB; borrador DFlash2 en Q4_K_M; proyector de vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (3 ficheros) + SHA256SUMS |

## Arquitectura y entrenamiento

La model card describe el artefacto como una cuantizacion GGUF de Qwen3.8-27B con atencion dispersa cuantizada (QSA) y un esquema de decodificacion especulativa mediante un borrador DFlash2 en Q4_K_M con `n_max=7`. Se incluye ademas un proyector multimodal `mmproj-Qwen3.8-27B-Q8_0.gguf` que se carga bajo demanda, lo que implica soporte de vision en el modelo base. El cuerpo y la cabeza del modelo pesan unos 8,38 GiB en GPU y el fichero completo 11.553.493.024 bytes.

No se publican datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla la innovacion QSA mas alla de la nomenclatura, ni se documenta la arquitectura interna del modelo base Qwen3.8-27B. El autor reporta metricas de rendimiento en una RTX 3060 de 12 GB a 212 W con los ajustes `HOT=64, SPLIT=1536, GROUPS=1`: 48,4 t/s de generacion y 89,7 t/s de prompt processing en ensayo/codigo con 16 semillas y temperatura 1.0, y 854,3 t/s de prefill a 10K y 810,8 t/s a 90K en `bench.sh`, con una caida del 5,5% a 90K frente a la version R7.

## Capacidades

- Generacion de texto conversacional (tag `conversational`, `endpoints_compatible`).
- Razonamiento y generacion de codigo: el autor mide velocidad con tareas de ensayo y codigo.
- Procesamiento de contexto largo: ventana declarada de 256k tokens, con benchmarks de prefill a 10K y 90K.
- Vision: proyector `mmproj-Qwen3.8-27B-Q8_0.gguf` cargado bajo demanda.
- Decodificacion especulativa integrada mediante el borrador DFlash2 (`n_max=7`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con un pico de 11.395 MiB en una RTX 3060 de 12 GB, el modelo permite desplegar un asistente de 27B nominales en hardware de gama media sin depender de la nube, a 48,4 t/s de generacion.
- Analisis de documentos largos: la ventana de 256k tokens y un prefill medido de 810,8 t/s a 90K permiten procesar contratos, informes o bases de codigo extensas en una sola pasada, con coste de prefill acotado.
- Revision de codigo en pipelines de CI: el modelo puede insertarse como paso de revision estatica asistida sobre diffs y ficheros completos, aprovechando la ventana larga para dar contexto de repositorio.
- Descripcion y analisis de imagenes en local: el proyector Q8_0 bajo demanda habilita tareas de vision (captioning, extraccion de datos de capturas) sin cargar el componente visual cuando no se necesita, ahorrando VRAM.
- Generacion de texto de alta velocidad en servidor de un solo usuario: los 89,7 t/s de prompt processing y 48,4 t/s de generacion en ensayo/codigo lo hacen adecuado para asistentes interactivos de baja latencia en una unica GPU.
- Prototipado de investigacion sobre cuantizacion y atencion dispersa: el artefacto sirve como banco de pruebas reproducible (SHA256SUMS, ficheros separados de borrador y proyector) para evaluar QSA y decodificacion especulativa frente a cuantizaciones GGUF convencionales.
- Despliegue compatible con endpoints: la etiqueta `endpoints_compatible` sugiere integracion en servidores de inferencia con API compatible, util para entornos de desarrollo internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son de velocidad de inferencia del autor:

| Metrica | Valor | Entorno |
|---|---|---|
| Generacion (ensayo/codigo, 16 semillas, temp=1.0) | 48,4 t/s | RTX 3060 12 GB, 212 W, HOT=64, SPLIT=1536, GROUPS=1 |
| Prompt processing (ensayo/codigo) | 89,7 t/s | mismo entorno |
| Prefill real-text `bench.sh` 10K | 854,3 t/s | mismo entorno |
| Prefill real-text `bench.sh` 90K | 810,8 t/s | mismo entorno (-5,5% frente a R7) |
| VRAM pico | 11.395 MiB | mismo entorno |

## Requisitos de hardware

- VRAM estimada: 11.395 MiB de pico medidos en la configuracion del autor; cuerpo y cabeza del modelo ocupan unos 8,38 GiB en GPU, mas el proyector de vision cargado bajo demanda.
- GPU recomendadas: RTX 3060 de 12 GB (medida por el autor); cualquier GPU con 12 GB o mas de VRAM deberia poder alojar el artefacto, aunque no hay mediciones publicadas en otras tarjetas.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB como la RTX 3060; no hay datos para tarjetas de 8 GB.
- Opciones de despliegue: requiere L0xRE-NEXT v0.2.0 RC1 o superior segun el autor; no se menciona compatibilidad con llama.cpp, Ollama, vLLM o TGI. La etiqueta `endpoints_compatible` sugiere soporte de API compatible, sin detalle.
- Latencia y throughput: 48,4 t/s de generacion y 89,7 t/s de prompt processing en ensayo/codigo; 854,3 t/s y 810,8 t/s de prefill a 10K y 90K respectivamente, todo medido en RTX 3060 12 GB a 212 W.
- Almacenamiento: 13,3 GB de tamano total del repositorio; el fichero principal son 11.553.493.024 bytes, el borrador DFlash2 1.143.006.816 bytes y el proyector de vision 629.247.008 bytes.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas de los modelos base o de cuantizaciones alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| L0xRE-Qwen3.8-27B-Low-QSA | 6.514.593.296 (metadatos); 27B nominales | 256k | apache-2.0 | GGUF en Hugging Face, requiere L0xRE-NEXT |
| Qwen3.8-27B (modelo base) | 27B nominales | no disponible | no disponible | no disponible en la informacion proporcionada |
| Cuantizaciones GGUF convencionales de Qwen3.8-27B | 27B nominales | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Caveat conocido declarado por el autor: issue abierto `T325` sobre retencion de contexto de imagen reciente en conversaciones multi-turno con Qwen3.8; la vision puede perder imagenes previas en turnos sucesivos.
- Dependencia de runtime: el artefacto exige L0xRE-NEXT v0.2.0 RC1 o superior, un runtime no estandar; no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI, lo que limita su portabilidad.
- Discrepancia de parametros: los metadatos del Hub indican 6.514.593.296 parametros mientras el nombre del modelo indica 27B; el autor no aclara si se trata de parametros del fichero cuantizado o de una arquitectura distinta.
- Sin benchmarks de calidad: no hay MMLU, HumanEval, GSM8K ni evaluaciones de alucinacion publicadas, por lo que la calidad del modelo no puede verificarse frente a alternativas.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por terceros.
- Idiomas no declarados: no se especifica que idiomas soporta el modelo, lo que impide garantizar calidad fuera del ingles o el chino sin pruebas propias.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como cualquier modelo generativo de esta clase, requiere verificacion de salidas en tareas factuales.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del modelo base Qwen3.8-27B, no documentadas en la ficha.
- Integridad de ficheros: el autor recomienda verificar los digests contra `SHA256SUMS` antes de usar los GGUF.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen3.8-27B-Low-QSA
- Artefactos referenciados en la model card (sin URL directa proporcionada): `L0xRE-Qwen3.8-27B-Low-QSA.gguf`, `Qwen3.8-27B-DFlash2-Q4_K_M.gguf`, `mmproj-Qwen3.8-27B-Q8_0.gguf`, `SHA256SUMS`
- Proyecto L0xRE-NEXT v0.2.0 RC1: no disponible (sin enlace en la informacion proporcionada)
- Paper, blog o demo: no disponible
