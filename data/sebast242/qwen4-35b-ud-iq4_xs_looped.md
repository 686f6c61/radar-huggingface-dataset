# sebast242/Qwen4-35b-ud-iq4_xs_Looped

## Resumen

Qwen4-35b-ud-iq4_xs_Looped es un paquete de despliegue local publicado por el usuario sebast242 que combina los pesos cuantizados UD-IQ4_XS del modelo Qwen/Qwen4-35B-A3B (cuantizacion de Unsloth) con un adaptador denominado Strata Loop que aplica tres pasadas recurrentes de razonamiento sobre el mismo modelo base. No es un modelo entrenado desde cero, sino una distribucion lista para ejecutar en Windows con GPU NVIDIA, orientada a inferencia local con contexto largo.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B del identificador), lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La ficha del autor no documenta la arquitectura interna, la longitud de contexto nativa ni los datos de entrenamiento del modelo base; la configuracion de referencia del mantenedor usa una ventana de 133K tokens.

La relevancia de esta publicacion es practica: ofrece un kit reproducible (instalador, verificacion SHA-256, perfil de servidor local y conexion a un cliente compatible) para ejecutar un modelo de 35B en una GPU de consumo de 16 GB de VRAM, con una velocidad reportada de unos 60 tokens/s en modo de tres pasadas. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada de Qwen/Qwen4-35B-A3B; detalles internos no disponibles) |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | ~3B (segun la nomenclatura A3B del identificador) |
| Longitud de contexto | 133K configurados en la configuracion de referencia del mantenedor; 121.856 tokens (119K) en el perfil inicial del kit v1.0 |
| Tipos de cuantizacion | UD-IQ4_XS (GGUF, cuantizacion de Unsloth); el kit tambien existe en variante Q5_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos shards (32,0 GB / 29,8 GiB en total) mas adaptador Loop en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de 35B parametros totales con unos 3B activos por token. Sobre esos pesos, esta publicacion anade un adaptador Loop (Qwen4-35B-A3B-Loop.safetensors, revision fijada e41f3637...) que ejecuta tres pasadas recurrentes cuando el razonamiento esta activado; si el razonamiento se desactiva, el kit realiza una sola pasada. El adaptador y el motor de inferencia (Strata, con motor CUDA q4-lite 0.1.74 y soporte CUDA 13) se distribuyen por separado del modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan innovaciones tecnicas del modelo base mas alla del esquema MoE y del mecanismo de pasadas multiples del adaptador Loop. Los pesos cuantizados provienen de Unsloth (revision 85a51187...) y no han sido reentrenados por el autor de esta ficha.

## Capacidades

- Generacion de texto en modo conversacional y de un solo turno, servida mediante una API local compatible con el formato OpenAI en http://127.0.0.1:8185/v1 con el identificador de modelo qwen4-35b-a3b-ud-iq4_xs.
- Razonamiento en modo extendido mediante tres pasadas recurrentes del adaptador Loop, con presupuestos de razonamiento y de respuesta configurables desde START-OPTIONS.cmd.
- Modo de inferencia estandar de una sola pasada cuando el razonamiento esta desactivado.
- Procesamiento de contexto largo: el perfil del kit arranca en 121.856 tokens y el mantenedor reporta el uso de 133K.
- Compatibilidad con clientes que hablen la API OpenAI local (ShaetherLm 1.6.1 y otros clientes compatibles).
- Capacidades de codigo, matematicas, tool calling o agentes: no documentadas en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles; la pipeline declarada es text-generation.

## Casos de uso

- Asistente local de contexto largo en estacion de trabajo: con 133K tokens de ventana se pueden cargar repositorios completos, documentacion tecnica extensa o transcripciones largas y consultarlos en una sola sesion, sin enviar datos a servicios externos.
- Analisis de documentos extensos en entornos con requisitos de privacidad: al ejecutarse integramente en local sobre una RTX 5070 Ti de 16 GB, el modelo es adecuado para contratos, informes o expedientes que no pueden salir de la organizacion.
- Razonamiento reforzado en tareas de varios pasos: las tres pasadas del adaptador Loop permiten obtener respuestas mas elaboradas en problemas de logica o planificacion cuando el presupuesto de razonamiento esta activado, a costa de mayor latencia.
- Integracion en herramientas de desarrollo con API compatible OpenAI: el endpoint local en 127.0.0.1:8185/v1 permite conectar editores, notebooks o scripts existentes sin reescribir el cliente, cambiando solo la base URL y el model ID.
- Prototipado de agentes y flujos multi-turno en local: el servidor persistente y la ventana de 119K-133K tokens facilitan mantener estado conversacional largo durante sesiones de desarrollo, aunque el soporte de tool calling no esta documentado.
- Evaluacion comparativa de tecnicas de razonamiento: el kit permite alternar entre 1, 2 y 3 pasadas desde START-OPTIONS.cmd, lo que sirve para medir el compromiso entre calidad de respuesta y velocidad (el mantenedor reporta unos 60 tokens/s en tres pasadas).
- Uso educativo y de investigacion sobre cuantizacion GGUF: el paquete documenta revisiones fijadas de pesos, adaptador y motor, con verificacion SHA-256, lo que facilita reproducir experimentos de cuantizacion IQ4_XS en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es una observacion local del mantenedor: aproximadamente 60 tokens/s en una RTX 5070 Ti de 16 GB con tres pasadas de Loop y contexto configurado en 133K, que el propio autor advierte que no constituye un benchmark estandarizado.

## Requisitos de hardware

- VRAM: el mantenedor ejecuta el modelo en una NVIDIA GeForce RTX 5070 Ti con 16 GB de VRAM; los pesos IQ4_XS ocupan 32,0 GB en disco en dos shards, por lo que parte de los pesos se gestiona fuera de la VRAM dedicada.
- Memoria del sistema y almacenamiento: 32 GB de RAM y SSD; se recomiendan unos 60 GB de espacio libre en SSD para una instalacion nueva (pesos, motor, adaptador y ficheros preparados).
- GPU recomendadas: el kit exige GPU NVIDIA con driver compatible con CUDA 13; el motor distribuido es q4-lite CUDA 13 engine 0.1.74. No se documentan otros modelos de GPU probados.
- Cabe en GPU de consumo: si, segun la configuracion de referencia (RTX 5070 Ti, 16 GB).
- Opciones de despliegue: kit de Windows con Strata Terminal 0.2.28, Strata Control 0.1.75.0 y motor CUDA 0.1.74; servidor local compatible OpenAI en http://127.0.0.1:8185/v1; cliente ShaetherLm 1.6.1. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 60 tokens/s reportados en tres pasadas; el tiempo de arranque, el procesamiento del prompt y la reutilizacion de cache afectan al tiempo total de respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35b-ud-iq4_xs_Looped (esta ficha) | 35B totales / ~3B activos | 119K-133K configurados | ~60 tokens/s reportados en RTX 5070 Ti (3 pasadas) | Apache 2.0 | Hugging Face y kit de Windows en GitHub |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Unsloth Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | 35B totales / ~3B activos | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA | 35B totales / ~3B activos | no disponible | no disponible | no disponible en esta ficha | Hugging Face (variante abliterada del mismo autor) |

Los datos de rendimiento de las alternativas no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo base y el adaptador Loop no documentan sesgos conocidos, pero al tratarse de una variante cuantizada a IQ4_XS es esperable cierta perdida de precision frente a los pesos originales; no se han publicado mediciones de esa degradacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modo de tres pasadas con razonamiento puede aumentar la latencia y no garantiza mayor veracidad.
- El modelo no declara idiomas soportados; no hay evidencia de calidad multilingue en esta ficha.
- Restricciones de licencia: se declara Apache 2.0, pero no se detallan las condiciones del modelo base Qwen/Qwen4-35B-A3B ni de los componentes de terceros (adaptador Strata, motor CUDA), que se distribuyen con revisiones fijadas y podrian tener terminos propios.
- Dependencia fuerte de Windows de 64 bits, GPU NVIDIA con CUDA 13 y SSD; no hay soporte documentado para Linux, macOS ni CPU.
- El kit v1.0 arranca con 121.856 tokens de contexto y el mantenedor usa 133K; configurar contextos mayores no esta documentado ni garantizado.
- Los pesos originales suman 32,0 GB y el kit requiere unos 60 GB libres; en GPUs de 16 GB parte de los pesos no reside en VRAM, lo que puede afectar a la latencia segun el contexto.
- La velocidad de ~60 tokens/s es una observacion local no estandarizada; no debe tomarse como rendimiento garantizado en otro hardware.
- El modelo se sirve mediante un motor propietario (Strata) con API compatible OpenAI; no se documenta compatibilidad con ecosistemas de inferencia habituales como vLLM o llama.cpp.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sebast242/Qwen4-35b-ud-iq4_xs_Looped
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos cuantizados Unsloth (UD-IQ4_XS): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-IQ4_XS
- Adaptador Loop: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/blob/e41f3637798568c4e0f7844bf14c217bbbe0f69e/Qwen4-35B-A3B-Loop.safetensors
- Kit de Windows (release 1.6.1 de ShaetherLm): https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.6.1
- SHA-256 del kit: https://github.com/sebast242-creator/ShaetherLm/releases/download/1.6.1/ShaetherLm_Strata_Qwen4_35B_IQ4_XS_Loop_Windows_Kit_v1.0.zip.sha256
- Demo de ShaetherLm en Hugging Face Spaces: https://huggingface.co/spaces/sebast242/ShaetherLm
- Variante abliterada Loop: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA
- Repositorio de kits IQ4_XS Loop y Q5_K_XL para Windows: https://github.com/sebast242-creator/Qwen4-35B-IQ4-LOOP-Q5-Strata-Kits-for-Windows
- Strata release 0.2.26 (motor CUDA 0.1.74): https://github.com/Niko1221/Strata/releases/tag/v0.2.26
- Strata release 0.2.28 (Terminal 0.2.28 / Control 0.1.75.0): https://github.com/Niko1221/Strata/releases/tag/v0.2.28
