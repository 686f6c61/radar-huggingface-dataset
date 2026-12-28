# Xylolabs/Ministral-3-14B-Instruct-2512-GGUF

## Resumen

Ministral-3-14B-Instruct-2512-GGUF es una cuantizacion en formato GGUF publicada por Xylolabs del modelo Ministral-3-14B-Instruct-2512-BF16 desarrollado por Mistral AI. El modelo base cuenta con 13.506.073.600 parametros y esta orientado a generacion de texto conversacional, con soporte explicito para los idiomas ingles y coreano. Esta pensada para ejecutarse con `llama.cpp` en hardware de consumo y semi-profesional.

El artefacto principal es un unico fichero de 7.411 GB en cuantizacion IQ4_XS con calibracion imatrix, disenado para conservar la fidelidad del modelo BF16: segun la model card, elige el mismo siguiente token que el BF16 un 94,5% de las veces en WikiText-2 y un 94,8% en texto de validacion. La divergencia KL media frente al BF16 es de 0,0117 en WikiText-2 y 0,0112 en el conjunto de validacion.

Su relevancia radica en que permite desplegar un modelo de aproximadamente 13,5 mil millones de parametros en una GPU de 16 GB con contexto de 32K, o de 12 GB para contexto de 64K, manteniendo una licencia Apache 2.0 que permite uso comercial. El repositorio acumula 3.401 descargas desde su creacion el 15 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Ministral-3-14B-Instruct-2512-BF16; la model card no detalla variantes) |
| Parametros totales | 13.506.073.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K recomendado en 16 GB de VRAM; 64K con 12 GB de memoria GPU (flag `-c` configurable en llama.cpp) |
| Tipos de cuantizacion | IQ4_XS con imatrix (unico fichero publicado; 7,411 GB) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base de Mistral AI, Ministral-3-14B-Instruct-2512-BF16, un transformer de 13.506.073.600 parametros. La model card de esta cuantizacion no aporta detalles sobre la composicion del dataset de entrenamiento, el numero de tokens procesados ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO en el modelo original. Tampoco menciona innovaciones arquitectonicas especificas (atencion lineal, decodificacion especulativa, mezcla de expertos o modelos de estado) que no se deduzcan del nombre del modelo.

El trabajo tecnico de Xylolabs consiste en la conversion a GGUF y la cuantizacion IQ4_XS calibrada con matriz de importancia (imatrix). La model card documenta una comparacion frente al BF16: KL media de 0,0117 en WikiText-2 y 0,0112 en texto de validacion, con acuerdo top-1 del 94,5% y 94,8% respectivamente. El 27 de diciembre de 2026 se reemplazo el fichero para incorporar la plantilla de chat vigente de Mistral AI, que antes incluia el literal `{today}` en el texto de sistema por defecto en lugar de la fecha; los pesos no cambiaron.

## Capacidades

- Generacion de texto conversacional multilingue en ingles y coreano.
- Modo instructivo (Instruct) con plantilla de chat jinja compatible con `--jinja` de `llama.cpp`.
- Inferencia mediante `llama-cli` y `llama-server` en el ecosistema llama.cpp.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Modelo text-only: no se documentan capacidades de vision, audio ni multimodalidad.
- Compatibilidad con agentes y tool calling: no documentado en la model card de esta cuantizacion.
- Modo de razonamiento explicito (etiquetas think): no documentado.
- Capacidades concretas de codigo o matematicas: dependen del modelo base y no se detallan aqui.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con ventanas de 32K a 64K tokens, suficientes para historiales extensos y documentos de contexto recuperados via RAG, ejecutando en una GPU de 16 GB con llama-server.
- Generacion de codigo asistida en entornos con GPU limitada: el GGUF IQ4_XS cabe en tarjetas de 16 GB y permite integrar un asistente de codigo autoalojado sin depender de APIs externas, usando `llama-server` como backend compatible con clientes tipo OpenAI.
- Analisis de documentos largos en ingles y coreano: la combinacion de contexto de 32K-64K y soporte de ambos idiomas permite resumir informes, contratos o articulos tecnicos bilingues en una sola pasada.
- Prototipado rapido de aplicaciones conversacionales: el descargado en un solo fichero de 7,411 GB con `hf download` y un unico comando `llama-cli` reduce el tiempo de puesta en marcha; adecuado para pruebas de concepto con presupuesto de hardware acotado.
- Traduccion y adaptacion de contenido entre ingles y coreano: el modelo esta etiquetado explicitamente para ambos idiomas, lo que lo hace util para pipelines de localizacion de documentacion tecnica.
- Despliegue en el borde o en estaciones de trabajo individuales: con 12 GB de VRAM para 64K de contexto, puede ejecutarse en una estacion con una RTX 4080/4090 o equivalente, sin infraestructura cloud.
- Evaluacion de modelos antes de decidir licencia: al ser Apache 2.0, puede usarse como referencia cuantizada para comparar fidelidad frente al BF16 en pipelines de validacion internos antes de adoptar el modelo base.

## Benchmarks y rendimiento

La model card publica datos de fidelidad frente al modelo BF16 (divergencia KL y acuerdo top-1), no benchmarks estandar de capacidades:

| Metric | Valor |
|---|---|
| Tamano del fichero | 7,411 GB |
| WikiText-2 KL | 0,0117 |
| WikiText-2 top-1 | 94,5% |
| Held-out KL | 0,0112 |
| Held-out top-1 | 94,8% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a una comparativa con ficheros de otros editores en `BENCHMARKS.md`, sin detallarla en el texto proporcionado.

## Requisitos de hardware

- VRAM para contexto de 32K: cabe en una GPU de 16 GB (segun la model card, `IQ4_XS-imat` encaja en 16 GB con 32K de contexto).
- VRAM para contexto de 64K: aproximadamente 12 GB de memoria GPU.
- GPU recomendadas: no especificadas en la model card; por el rango de VRAM necesario, encajan tarjetas de 16 GB o mas (por ejemplo, RTX 4090, RTX 4080, A100 40/80 GB, L40S). Es una inferencia razonables a partir de los requisitos documentados, no una recomendacion del autor.
- Consumer GPU: si, cabe en GPUs de consumo de 16 GB o mas de VRAM.
- Opciones de despliegue: `llama.cpp` en commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; `llama-cli` y `llama-server` con flags `--jinja -c 8192 -ngl 99`.
- Throughput y latencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Idiomas |
|---|---|---|---|---|---|
| Xylolabs Ministral-3-14B-Instruct-2512 GGUF (este) | 13,5 B | 32K (16 GB) / 64K (12 GB) | IQ4_XS-imat, 7,411 GB | Apache 2.0 | en, ko |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 (modelo base) | 13,5 B | no disponible en la info | BF16 (pesos completos) | Apache 2.0 | en, ko |
| Otros GGUF de otros editores | 13,5 B | no disponible | mencionados en BENCHMARKS.md | Apache 2.0 | en, ko |

No se dispone de datos sobre modelos alternativos de terceros comparables (por ejemplo, otras familias de 13-14B) en la informacion proporcionada. Las filas de la table reflejan unicamente referencias presentes en la model card o en los metadatos del Hub.

## Limitaciones y advertencias

- Modelo text-only: no soporta vision, audio ni modalidades adicionales.
- Idiomas limitados a ingles y coreano de forma explicita; no se garantiza calidad en castellano u otros idiomas.
- Al ser una cuantizacion IQ4_XS, existe una perdida de fidelidad frente al BF16: aproximadamente 5,2-5,5% de discrepancias top-1 y divergencia KL de ~0,011 en los conjuntos evaluados; en tareas sensibles a precision conviene validar frente al modelo base.
- No se documentan capacidades de tool calling o agentes en esta cuantizacion; no asumirlas sin verificar.
- La plantilla de chat fue corregida el 27 de diciembre de 2026; descartar ficheros previos a esa fecha.
- Requiere `llama.cpp` en commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; versiones anteriores pueden no interpretar correctamente la plantilla Jinja.
- Riesgo de alucinacion: no documentado especificamente, pero inherente a modelos de lenguaje de este tamano; aplicar verificacion en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial siempre que se cumplan las conditions de la licencia (atribucion y avisos).
- El repositorio registra 0 likes en el momento de la consulta; popularidad limitada, conviene evaluar la fidelidad en el caso de uso propio.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-gguf/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF/blob/main/LICENSE
