# zenlm/zen5-pro-gguf

## Resumen

Zen 5 Pro (repositorio `zenlm/zen5-pro-gguf`) es la ficha técnica en formato GGUF publicada por Zen LM, marca de Hanzo AI, Inc. (San Francisco) en colaboración con Zoo Labs Foundation. Segun la propia model card, el repositorio es un "shell" de documentacion con 0 GB de pesos: no contiene archivos de pesos GGUF ni resultados de evaluacion, y la certificacion de formato emparejado figura como no verificada (0/12 gates). El catalogo de modelos de Hanzo describe Zen5 Pro como un modelo de 284B parametros totales con 37B activos y contexto de 1M tokens, aunque esa cifra no se confirma en la model card ni en los archivos del repo.

La especificacion original nombra `DeepSeek-V4-Flash` como referencia upstream. Para el modelo operativo de la familia, la propia documentacion apunta a Zen 5 (9B) en formato MLX 4-bit, publicado en `zenlm/zen5`. Un tercer listado sugiere pesos GGUF IQ2_XXS-imatrix de 81 GB bajo el identificador `zenlm/zen-5-pro-gguf` (con guion), lo que induce a confusion y no coincide con el repositorio etiquetado `zen5-pro-gguf`.

A pesar de que el repositorio ocupa 604,1 GB, la ausencia de pesos verificables y de recibos de evaluacion implica que, a fecha de esta ficha, no es un artefacto listo para despliegue. Quien necesite un modelo de la familia deberia recurrir al Zen 5 (9B) MLX o consultar el catálogo de Hanzo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE segun el catalogo de Hanzo; no detallada en la model card |
| Parametros totales | 284B (cifra del catalogo de Hanzo, no confirmada en el repositorio); no disponible en la model card |
| Parametros activos | 37B (cifra del catalogo de Hanzo); no disponible en la model card |
| Longitud de contexto | 1M tokens (cifra del catalogo de Hanzo); no disponible en la model card |
| Tipos de cuantizacion | GGUF (repositorio sin pesos); un listado menciona IQ2_XXS-imatrix de 81 GB, no verificado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF declarado por el nombre del repositorio, pero no hay archivos de pesos presentes |

## Arquitectura y entrenamiento

La model card no documenta arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni proceso de alineacion (RLHF, DPO u otro). El catalogo de Hanzo describe un esquema Mixture-of-Experts con 284B parametros totales y 37B activos, y la especificacion original señala `DeepSeek-V4-Flash` como referencia upstream, pero no se aporta ni la configuracion de expertos ni el detalle de atencion.

El estado del repositorio es de "documentation / pending specification shell": contiene ficheros de administrativos (NOTICE, LICENSE, SHA256SUMS) pero ninguna actualizacion de pesos ni evaluaciones. La certificacion de formato emparejado se declara no verificada (0/12 gates).

## Capacidades

- Generacion de texto: no verificable, al no haber pesos publicados en este repositorio.
- Razonamiento y matematicas: no verificable.
- Generacion de codigo: no verificable en este repositorio; el catalogo menciona un Zen5 Coder separado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de modelo MoE de 284B activando 37B: solo seria viable tras publicarse pesos reales; el repositorio no los contiene, por lo que no es utilizable en produccion.
- Comparativa frente a DeepSeek-V4-Flash: se podria usar la carpeta administrativos (NOTICE, SHA256SUMS) para rastrear la referencia upstream, pero no para ejecutar benchmarks.
- Integracion en pipelines GGUF: no aplicable, al no existir ficheros de pesos que cargar con llama.cpp u Ollama.
- Documentacion de referencia para la familia Zen 5: util como indice para localizar el modelo activo Zen 5 (9B) MLX 4-bit o el catalogo de Hanzo.
- Auditoria de licencia: la carpeta Apache-2.0 y NOTICE permiten verificar condiciones de redistribucion de la familia Zen 5.
- Prototipos de cuantizacion IQ2_XXS: el listado de terceros menciona pesos de 81 GB bajo otro identificador (`zenlm/zen-5-pro-gguf`), que habria que validar antes de usar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente la ausencia de "evaluation receipts".

## Requisitos de hardware

- VRAM estimada: no calculable para este repositorio, al no haber pesos.
- GPU recomendadas: no disponible. El catalogo de Hanzo sugiere que un MoE de 284B/37B y contexto de 1M requeriria acumulaciones de memvoria de multiples H100/H200 o similar; no se ha confirmado oficialmente.
- Compatibilidad con GPU de consumo: improbable para los 284B, tanto en caso de existir; el modelo activo Zen 5 (9B) MLX 4-bit es la alternativa apta para Apple silicon.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte GGUF) y similares, como teoria; ninguno funcionara con este repositorio hasta que se publiquen pesos.
- Latencia y throughput: no disponible.
- Nota operativa: el repositorio ocupa 604,1 GB aunque declara 0 GB de pesos, lo que sugiere contenido auxiliar (LFS, ficheros obsoletos o artefactos no documentados) que conviene inspeccionar antes de clonar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 5 Pro GGUF (este repo) | 284B / 37B activos (catalogo) | 1M (catalogo) | Apache-2.0 | Repo sin pesos (0 GB) |
| Zen 5 (9B) MLX 4-bit | 9B denso | no disponible | Apache-2.0 | Pesos activos en `zenlm/zen5` |
| DeepSeek-V4-Flash | no disponible | no disponible | no disponible | Referencia upstream citada |
| Zen 5 (35B-A3B) | 35B / no disponible activos | no disponible | Apache-2.0 | Listado con pesos en staging |

## Limitaciones y advertencias

- El repositorio no contiene pesos: cualquier descarga no permitira ejecutar el modelo.
- Sin evaluaciones ("evaluation receipts"), no hay evidencia de rendimiento frente a MMLU, HumanEval, GSM8K u otros.
- Inconsistencia de identificadores: el catalogo cita `zenlm/zen-5-pro-gguf` (con guion) y este repositorio es `zenlm/zen5-pro-gguf`; el primero podria contener los IQ2_XXS de 81 GB, no verificado.
- La cifra de 284B/37B y contexto de 1M solo aparece en el catalogo comercial de Hanzo, no en la documentacion tecnica del modelo.
- Idiomas no declarados: no hay garantia de cobertura multilingue.
- Sesgo y riesgo de alucinacion: no evaluables sin pesos ni informes.
- Licencia Apache-2.0 favorable para uso comercial siempre que se respeten NOTICE y atribuciones a Zen LM, Hanzo AI y Zoo Labs Foundation.
- El tamaño de 604,1 GB con 0 GB declarados invita a precaucion en clonacion (posible descarga masiva de ficheros LFS o auxiliares).

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen5-pro-gguf
- NOTICE: https://huggingface.co/zenlm/zen5-pro-gguf/raw/main/NOTICE
- LICENSE: https://huggingface.co/zenlm/zen5-pro-gguf/raw/main/LICENSE
- SHA256SUMS: https://huggingface.co/zenlm/zen5-pro-gguf/raw/main/SHA256SUMS
- Zen 5 (9B) MLX 4-bit: https://huggingface.co/zenlm/zen5
- Catalogo de modelos Zen (Hanzo AI): https://hanzo.ai/zen/models
- Catalogo de modelos Zen (Zen LM): https://zenlm.io/models/
- Sitio del desarrollador: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
