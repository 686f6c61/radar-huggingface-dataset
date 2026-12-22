# schlambo/Mistral-5-Nano-95B-A7B-Unbound-NInfer

## Resumen

Mistral-5-Nano-95B-A7B-Unbound-NInfer es una conversion de formato de la comunidad del checkpoint Mistral-5-Nano-95B-A7B-Unbound (publicado por nokeep.ai, a su vez derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview) empaquetado como un unico archivo para el motor de inferencia NInfer. No es un fine-tune nuevo: los pesos son los del checkpoint Unbound de nokeep, reempaquetados en un archivo NInfer v4 con expertos MXFP4 y una cabeza draft Q4_0 separada. El modelo pertenece a la familia Mistral 5 Nano, de arquitectura MoE con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos, y una ventana de contexto declarada de 262.144 tokens.

Su relevancia practica es acotada pero especifica: permite ejecutar un MoE de 95B/7B activos en una unica GPU de consumo (RTX 3090 de 24 GB) apoyandose en RAM del sistema para residencia de expertos, gracias a cuantizacion MXFP4 y a la gestion de cache de expertos del motor NInfer. El archivo pesa 57,8 GiB y el autor solo reporta una verificacion de carga y generacion de texto, no benchmarks de rendimiento ni de perplexidad.

La licencia es la Mistral 5 Ecosystem Open-Weight License, con el motor NInfer licenciado aparte (Apache-2.0). El repositorio no tiene descargas ni likes en el momento de la consulta y no aporta informacion sobre idiomas soportados ni sobre la composicion exacta del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) en formato NInfer v4; arquitectura base no detallada en la informacion disponible |
| Parametros totales | 95B (segun nombre del modelo) |
| Parametros activos | 7B (segun nombre del modelo) |
| Longitud de contexto | 262.144 tokens (limite configurado en la configuracion probada) |
| Tipos de cuantizacion | MXFP4 en expertos; cabeza draft Q4_0; dense-bits mixtos; lm-head Q6 (segun flags de ejecucion) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (motor NInfer: Apache-2.0) |
| Formato de pesos | NInfer v4 (`.ninfer`); no es Transformers ni GGUF |
| Tamano del archivo | 62.048.771.328 bytes (57,8 GiB) |
| SHA-256 | `921f87e31f72d734dd719bda947467079b28edc9813cd43c98148ccc1908db03` |
| Modelo base | nokeepai/Mistral-5-Nano-95B-A7B-Unbound (preview: mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| Libreria | ninfer |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia Mistral 5 Nano, con 95B parametros totales y 7B activos por token. En esta version, los expertos estan empaquetados en MXFP4 y la cabeza draft se cuantiza en Q4_0, lo que reduce el peso total a 57,8 GiB. La conversion se hizo con la receta estandar `mistral5_mxfp4` del motor NInfer (commit `df6139ffd`, integrado en `65244c2dc`), y la configuracion probada tenia MTP (multi-token prediction) desactivado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se detalla si la arquitectura incorpora innovaciones como atencion lineal o decodificacion especulativa: la cabeza draft Q4_0 sugiere soporte de decodificacion especulativa en el motor, pero el autor no lo confirma en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva, verificada con un prompt de texto en la configuracion probada.
- Razonamiento y generacion de codigo: esperables por la familia base, aunque no verificados en la informacion disponible.
- Soporte de contexto largo: limite configurado de 262.144 tokens; el autor advierte que no se ha hecho un benchmark a contexto completo.
- Salida estructurada: la configuracion de servidor activa `--structured-output`.
- Compatibilidad con API OpenAI: el servidor NInfer expone `http://127.0.0.1:8080/v1` con el model ID `Mistral-5-Nano-95B-A7B-Unbound`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 95B en hardware de gama de consumo: con una RTX 3090 de 24 GB y 32 GB de RAM del sistema, el motor NInfer coloca los expertos en host (`--expert-residency host --expert-host-mib 26500`) y ejecuta el modelo con contexto de 262.144 tokens. Es adecuado para entornos donde no hay acceso a GPUs de datacenter.
- Procesamiento de documentos largos: el limite de contexto de 262.144 tokens permite pasar contratos, informes o bases de codigo completas en una sola peticion, siempre que se asuma que no hay benchmark publicado de rendimiento a contexto completo.
- Servicio local compatible con OpenAI: el servidor NInfer responde en `/v1`, de modo que clientes y frameworks que hablan el protocolo OpenAI pueden apuntar a `127.0.0.1:8080` sin cambios de codigo.
- Generacion con salida estructurada: la flag `--structured-output` habilita respuestas en formatos restringidos (JSON, esquemas), util para extraccion de datos y pipelines de automatizacion.
- Evaluacion y experimentacion con cuantizacion MXFP4: el repo sirve como referencia reproducible (SHA-256 incluido) para medir el impacto de MXFP4 en expertos y Q4_0 en la cabeza draft frente al checkpoint original.
- Pruebas de concurrencia limitada: la configuracion probada usa `--max-concurrency 1`, adecuada para uso personal, prototipado o tareas por lotes secuenciales, no para servir a muchos usuarios simultaneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la prueba realizada fue una verificacion de carga y generacion de texto, no un benchmark de contexto completo, y que no se reclaman cifras de rendimiento ni de perplexidad del modelo Preview para Unbound.

## Requisitos de hardware

- VRAM: no se indica una cifra exacta; la configuracion probada usa una RTX 3090 de 24 GB con residencia de expertos en host.
- RAM del sistema: 32 GB en la configuracion probada; el autor advierte que el servidor solo ya consume la mayor parte de esa RAM y recomienda detener otros servidores de modelos antes de descargar y ejecutar.
- GPU recomendadas: RTX 3090 (24 GB) es la unica verificada; el binario probado es `build-sm86`, orientado a arquitecturas Ampere (sm_86).
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB con 32 GB de RAM del sistema, segun la configuracion del autor.
- Opciones de despliegue: exclusivamente el motor NInfer (`ninfer-serve`), con compilacion previa segun las instrucciones del repositorio `ninfer-nemochonk-3090`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque el formato `.ninfer` no es GGUF ni safetensors.
- Latencia y throughput: no disponibles. La configuracion probada fija `--max-concurrency 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Unbound-NInfer (este) | 95B totales / 7B activos | 262.144 tokens | NInfer v4 | Mistral 5 Ecosystem Open-Weight License | Solo motor NInfer; conversion comunitaria |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound | 95B totales / 7B activos | no disponible | checkpoint original | Mistral 5 Ecosystem Open-Weight License | Checkpoint fuente del que deriva esta conversion |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | no disponible | Base Preview de Mistral sobre la que se construye Unbound |

No se dispone de datos de rendimiento comparativos entre estos tres modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: el archivo `.ninfer` solo funciona con el motor NInfer; no se puede cargar con Transformers, llama.cpp, vLLM ni Ollama.
- Sin benchmarks: no hay cifras de perplexidad, MMLU, HumanEval ni throughput; la unica verificacion es una carga y una generacion de texto.
- Contexto no verificado: el limite de 262.144 tokens esta configurado, pero no se ha medido el rendimiento real a contexto completo.
- Concurrencia limitada: la configuracion probada usa `--max-concurrency 1`; no hay datos de escalado con varias peticiones simultaneas.
- Consumo de RAM: en hosts de 32 GB de RAM el servidor consume la mayor parte del sistema; hay que detener otros procesos antes de ejecutar.
- MTP desactivado: la configuracion probada no usa multi-token prediction, por lo que no se aprovecha esa posible aceleracion.
- Licencia: los pesos estan bajo la Mistral 5 Ecosystem Open-Weight License, con restricciones que deben revisarse en `LICENSE.md` y `NOTICE` antes de uso comercial; la licencia Apache-2.0 del motor NInfer no cubre los pesos.
- Idiomas y sesgos: no hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; es una conversion comunitaria sin soporte formal de Mistral ni de nokeep.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/schlambo/Mistral-5-Nano-95B-A7B-Unbound-NInfer
- Checkpoint base (nokeepai): https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound/tree/920aa506d787b770c6d009807108a75e3861f3f4
- Base Preview de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Instrucciones de compilacion y lanzamiento del motor NInfer: https://github.com/schlambos/ninfer-nemochonk-3090/blob/18766a51b8da73ec691581473dea8b5d795d2f8f/README.md
- Sitio de nokeep: https://nokeep.ai
