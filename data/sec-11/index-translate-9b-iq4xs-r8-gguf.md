# sec-11/Index-Translate-9B-iq4xs-r8-GGUF

## Resumen

Index-Translate-9B es un modelo de traduccion automatica de 9.200 millones de parametros desarrollado por IndexTeam. Esta ficha corresponde a la cuantizacion `iq4_xs_r8` en formato GGUF publicada por el usuario sec-11, pensada para ejecucion en CPU mediante `ik_llama.cpp`. El modelo base esta orientado a tareas de traduccion y su informe tecnico esta disponible en arXiv (2609.40181).

La cuantizacion reduce los pesos a 4,72 bits por parametro, lo que comprime el fichero hasta 5,44 GB frente a los aproximadamente 9,8 GB del GGUF Q8_0 original, manteniendo la capa MTP (multi-token prediction) para decodificacion especulativa. Es relevante porque permite desplegar un modelo de traduccion de casi 10.000 millones de parametros en equipos sin GPU dedicada o con VRAM limitada.

La arquitectura detallada, el numero de tokens de entrenamiento y la composicion del dataset no estan disponibles en la informacion proporcionada; solo se indica que el modelo base se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa MTP (multi-token prediction); detalles no disponibles |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `--ctx-size 8192`) |
| Tipos de cuantizacion | iq4_xs_r8 (4,72 bits por peso; 257 tensores iq4_xs_r8, 1 q8_0, 184 f32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere ik_llama.cpp; no carga en llama.cpp estandar) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo base. Los metadatos indican que se trata de un transformer de 9.200 millones de parametros con una capa MTP incluida en el GGUF, lo que habilita decodificacion especulativa mediante el parametro `--spec-type mtp:n_max=2,p_min=0.3` de `ik_llama.cpp`. El ejemplo de servidor desactiva el modo de razonamiento con las etiquetas think (`enable_thinking: false`, `--reasoning-budget 0`) y fija temperatura 0, lo que sugiere un modelo conversacional con modo de pensamiento opcional.

La cuantizacion se genero a partir del GGUF oficial Q8_0 de IndexTeam, no de los pesos en precision completa. Los tensores usan un formato intercalado por filas (`iq4_xs_r8`) incompatible con llama.cpp estandar. Se incluye un fichero opcional `mtp_draft_vocab_3136.bin` con 3136 identificadores de token para reducir la cabeza de borrador MTP. No hay informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Traduccion automatica de texto, segun la tarea declarada (`pipeline_tag: translation`).
- Generacion de texto conversacional multi-turno.
- Decodificacion especulativa mediante capa MTP con `ik_llama.cpp`.
- Modo de razonamiento opcional (las etiquetas think pueden desactivarse en el template de chat).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: el modelo esta orientado a traduccion, pero la lista concreta de idiomas no esta disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Traduccion por lotes en servidores sin GPU: el modelo en iq4_xs_r8 ocupa 5,44 GB y puede ejecutarse solo con CPU mediante `ik_llama.cpp`, lo que permite procesar documentos o catalogos completos en infraestructura convencional.
- Servicio de traduccion online de baja concurrencia: `llama-server` expone una API compatible con endpoints, adecuada para traducir mensajes de usuario en una aplicacion interna con recursos modestos.
- Traduccion de contenido editorial y tecnico: la decodificacion determinista con temperatura 0 y modo de razonamiento desactivado produce salidas estables y repetibles, util para pipelines donde la consistencia entre pasadas es prioritaria.
- Traduccion dentro de pipelines de CI/CD o procesamiento documental: al ser GGUF de un solo fichero con sumas de verificacion, se integra facilmente en contenedores y flujos automatizados de localizacion de software o documentacion.
- Prototipado en portatiles o estaciones de trabajo sin GPU: con 4,72 bits por peso, desarrolladores pueden evaluar el modelo localmente antes de escalar a la version Q8_0 o a los pesos completos.
- Traduccion acelerada con MTP en CPU: el uso del fichero opcional `mtp_draft_vocab_3136.bin` y la capa MTP permite reducir la latencia de generacion en entornos con cuello de botella en CPU, util para traduccion interactiva de parrafos cortos.
- Traduccion conversacional con razonamiento desactivable: la plantilla de chat permite alternar entre traduccion directa y, si el modelo base lo soporta, un modo de razonamiento previo para segmentos ambiguos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo esta orientado a CPU y el GGUF ocupa 5,44 GB. En GPU, la cuantizacion iq4_xs_r8 no carga en llama.cpp estandar.
- GPU recomendadas: no disponible. La cuantizacion esta pensada para ejecucion en CPU con `ik_llama.cpp`.
- Equipo de CPU de referencia: la model card usa `--threads 6` y `--ctx-size 8192`, lo que indica que un procesador de seis hilos o mas es suficiente para el caso de uso previsto.
- Opciones de despliegue: exclusivamente `ik_llama.cpp` (cliente `llama-server`), con compilacion parcheada si se quiere usar `mtp_draft_vocab_3136.bin` via la variable de entorno `LLAMA_MTP_DRAFT_VOCAB`. No es compatible con llama.cpp estandar, Ollama, vLLM ni TGI en este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y ejecucion |
|---|---|---|---|---|
| sec-11/Index-Translate-9B-iq4xs-r8-GGUF | 9,2B | no disponible | Apache 2.0 | GGUF iq4_xs_r8, solo ik_llama.cpp |
| IndexTeam/Index-Translate-9B | 9,2B | no disponible | Apache 2.0 | Pesos completos |
| IndexTeam/Index-Translate-9B-GGUF (Q8_0) | 9,2B | no disponible | Apache 2.0 | GGUF Q8_0, llama.cpp compatible |

El modelo Q8_0 oficial es la alternativa natural: conserva mayor precision de pesos y es compatible con el ecosistema llama.cpp estandar, a costa de un fichero de aproximadamente 9,8 GB. La version iq4_xs_r8 reduce el tamano a 5,44 GB pero exige `ik_llama.cpp`. No se dispone de datos de rendimiento para comparar la perdida de calidad de la cuantizacion.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores `iq4_xs_r8` no cargan en llama.cpp estandar ni en herramientas derivadas (Ollama, LM Studio, TGI), solo en `ik_llama.cpp`.
- Metadatos inconsistentes: el fichero GGUF declara el tipo `Q8_0` aunque sus tensores estan cuantizados a iq4_xs_r8; algunas herramientas pueden interpretar el tipo de forma erronea.
- Perdida de calidad por cuantizacion: al derivarse del GGUF Q8_0 y no de los pesos completos, la precision es inferior a la de la version original; no hay evaluaciones publicadas que cuantifiquen esta degradacion.
- Riesgo de alucinacion en traduccion: no se han publicado analisis de fidelidad ni de tasas de error por idioma; conviene validar con corpus propios antes de uso en produccion.
- Idiomas soportados no documentados: la ficha no especifica pares de idiomas, por lo que no se puede garantizar cobertura fuera de los idiomas evaluados por el autor original.
- Uso del fichero MTP opcional: requiere una compilacion parcheada de `ik_llama.cpp`; sin el, el modelo funciona pero sin reduccion de la cabeza de borrador.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; no se han identificado restricciones adicionales en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sec-11/Index-Translate-9B-iq4xs-r8-GGUF
- Modelo base: https://huggingface.co/IndexTeam/Index-Translate-9B
- GGUF Q8_0 oficial: https://huggingface.co/IndexTeam/Index-Translate-9B-GGUF
- Informe tecnico: https://arxiv.org/abs/2609.40181
- Runtime ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
