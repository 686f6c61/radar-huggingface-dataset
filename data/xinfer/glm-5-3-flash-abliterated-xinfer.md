# Xinfer/GLM-5.3-Flash-abliterated-Xinfer

## Resumen

GLM-5.3-Flash-abliterated-Xinfer es un artefacto nativo `.xinfer` v1 preconvertido y empaquetado por el usuario Xinfer a partir de `mrfakename/GLM-5.3-Flash-abliterated`, que a su vez deriva de `nvidia/GLM-5.3-Flash-NVFP4`. Se trata de un modelo de lenguaje multimodal (pipeline `image-text-to-text`) con arquitectura MoE (Mixture of Experts) y componentes adicionales de prediccion multi-token (MTP) y un cabezal borrador `dflash2` para decodificacion especulativa. Sobre el modelo base se ha aplicado una edicion de "abliteration" (eliminacion de subespacios de rechazo mediante una matriz ortogonal de rango 2) en 90 matrices objetivo.

La relevancia de esta ficha radica en su enfoque de despliegue: el artefacto, de 188,65 GB (175,70 GiB) repartidos en 88 shards de menos de 4 GB, esta disenado para ejecutarse en una GPU consumer de 16 GB (RTX 5080) mediante offload en capas (VRAM, RAM del host y NVMe via DirectStorage 1.4.0). Esto permite ejecutar un modelo MoE de gran tamano con expertos enrutados en NVFP4 sin requerir 160+ GiB de RAM del sistema, a costa de un throughput reducido (9,8 tok/s verificados en decodificacion).

La licencia declarada es MIT, aunque el modelo base y los pesos originales pueden tener condiciones adicionales que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes MTP y dflash2 (borrador especulativo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens recomendados (--max-context 8192); ~13,6k tokens de KV cache FP8 en 904 MiB |
| Tipos de cuantizacion | Q4/Q5 en proyecciones densas y de atencion, Q5 en cabezal de salida, NVFP4 sin comprimir en expertos MoE enrutados, FP8 en KV cache |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.xinfer` v1 (88 shards, 188,65 GB / 175,70 GiB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE (Mixture of Experts) con atencion transformer, complementada con un modulo MTP (multi-token prediction) y un cabezal borrador `dflash2` para decodificacion especulativa. El pipeline es `image-text-to-text`, lo que indica soporte multimodal (texto e imagen). Los expertos enrutados se almacenan en formato NVFP4 sin comprimir y se transmiten en streaming entre una cache de VRAM por niveles (~5,94 GiB en RTX 5080), una cache L2 en RAM del host y almacenamiento NVMe mediante Microsoft DirectStorage 1.4.0 (`MappedHost`).

La receta de conversion `glm5next_5080` aplica cuantizacion Q4/Q5 a proyecciones densas y de atencion, Q5 al cabezal de salida, cuantiza el cabezal borrador `dflash2` y deja los expertos MoE enrutados en NVFP4 sin comprimir. Sobre el modelo base se aplica una edicion de abliteration (`abliteration-edit.npz`, matriz ortogonal de rango 2) que elimina subespacios de rechazo en 90 matrices objetivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Decodificacion especulativa mediante el cabezal `dflash2` y n-gram drafting (aceptacion verificada del 63,0% en RTX 5080).
- Prediccion multi-token (MTP) integrada en la arquitectura.
- Comportamiento "uncensored" / abliterated: se han eliminado subespacios de rechazo en 90 matrices, lo que reduce las negativas del modelo ante ciertas solicitudes.
- Soporte de contexto extendido hasta ~13,6k tokens con KV cache FP8 en 904 MiB (limite practico recomendado de 8192 tokens en configuracion RTX 5080).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- **Investigacion sobre alineacion y seguridad**: el modelo permite estudiar el efecto de la abliteration (eliminacion de subespacios de rechazo) en el comportamiento del modelo, comparando respuestas antes y despues de la edicion en 90 matrices objetivo.
- **Despliegue de modelos MoE grandes en hardware consumer**: gracias al streaming por niveles (VRAM + RAM + NVMe via DirectStorage), es posible ejecutar un modelo de 175,70 GiB en una RTX 5080 de 16 GB, util para prototipado y evaluacion local sin acceso a clusters.
- **Analisis de imagenes con descripcion textual**: el pipeline `image-text-to-text` permite tareas de captioning, VQA y descripcion detallada de imagenes en entornos con GPU consumer.
- **Generacion de codigo en local con decodificacion especulativa**: el modelo reporta 9,8 tok/s en decodificacion "cold coding" en RTX 5080 con `--spec dflash2`, adecuado para asistencia de codigo offline en equipos Windows 11 con NVMe.
- **Evaluacion de recetas de cuantizacion**: la receta `glm5next_5080` (Q4/Q5 en densas, NVFP4 en expertos) sirve como referencia para comparar calidad y throughput frente a otras configuraciones de cuantizacion del mismo modelo base.
- **Prototipado de pipelines multimodales en Windows**: el uso de DirectStorage 1.4.0 y el runtime Xinfer permiten integrar el modelo en aplicaciones nativas de Windows sin depender de Linux ni de infraestructura cloud.
- **Benchmarking de decodificacion especulativa**: el cabezal `dflash2` con n-gram drafting (7 tokens, match minimo 6) y route-prior 0.75 permite medir el impacto de la decodificacion especulativa en modelos MoE con expertos offloaded.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de inferencia en RTX 5080 16 GB:

| Metrica | Valor |
|---|---|
| Decodificacion (cold coding) | 9,8 tok/s |
| Prefill | 9,2 tok/s |
| Aceptacion DFlash2 | 63,0% |
| VRAM de pesos en GPU | 6,65 GiB |
| Cache de expertos en VRAM | 5,94 GiB |
| KV cache FP8 | 904,0 MiB (~13,6k tokens) |

## Requisitos de hardware

- **VRAM estimada**: minimo 16 GB en GPU (verificado en RTX 5080 16 GB con 6,65 GiB de pesos + 5,94 GiB de cache de expertos + 904 MiB de KV cache FP8).
- **GPU recomendadas**: NVIDIA Blackwell o Ada con >= 16 GB de VRAM (RTX 5080 verificado; se menciona compatibilidad con CUDA y Blackwell). No se especifican A100/H100.
- **RAM del sistema**: 32 GB+ recomendados (`HostExperts` + cache L2 de MoE en host).
- **Almacenamiento**: ~180 GiB libres en SSD NVMe (`--expert-stripe` soporta multiples unidades NVMe).
- **Sistema operativo / runtime**: Windows 11 x64 + Xinfer (repositorio en GitHub: Judge-M/Xinfer).
- **Opciones de despliegue**: exclusivamente el runtime Xinfer (formato `.xinfer` v1). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 9,8 tok/s en decodificacion y 9,2 tok/s en prefill en RTX 5080 con la configuracion recomendada (`--spec dflash2 --draft-tokens 1 --ngram-draft-tokens 7 --ngram-min-match 6 --route-prior 0.75 --route-tail-skip 2`).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de parametros para establecer una comparativa rigurosa con alternativas. Los modelos directamente relacionados en la informacion proporcionada son:

| Modelo | Relacion | Licencia | Formato | Notas |
|---|---|---|---|---|
| `nvidia/GLM-5.3-Flash-NVFP4` | Modelo base original | no disponible | NVFP4 | Fuente de los pesos sobre los que se aplica la conversion |
| `mrfakename/GLM-5.3-Flash-abliterated` | Modelo base con abliteration | no disponible | no disponible | Version abliterated sin empaquetar |
| `mrfakename/GLM-5.3-Flash-abliterated-GGUF` | Version GGUF del modelo abliterated | no disponible | GGUF | Aporta `abliteration-edit.npz` |
| `Xinfer/GLM-5.3-Flash-abliterated-Xinfer` | Este modelo | MIT | `.xinfer` v1 | Empaquetado para Xinfer en Windows |

No se identifican alternativas de la misma categoria (mismo tamano o misma tarea) con datos comparables en la informacion disponible.

## Limitaciones y advertencias

- **Abliteration**: la eliminacion de subespacios de rechazo en 90 matrices puede incrementar la probabilidad de generar contenido sensible, danino o no alineado con politicas de seguridad. No es apta para produccion sin filtros adicionales.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de fidelidad; al ser un modelo abliterated, la calibracion de rechazo y la prudencia ante incertidumbre pueden estar degradadas.
- **Contexto limitado en configuracion RTX 5080**: el limite practico es ~13,6k tokens con KV cache FP8 en 904 MiB; el comando recomendado usa `--max-context 8192`.
- **Idiomas**: no se especifican los idiomas soportados; no se puede garantizar un rendimiento multilingue adecuado.
- **Licencia**: el artefacto declara MIT, pero el modelo base (`nvidia/GLM-5.3-Flash-NVFP4`) y los modelos intermedios pueden tener condiciones adicionales no reflejadas en esta ficha; verificar antes de uso comercial.
- **Dependencia de plataforma**: requiere Windows 11 x64, DirectStorage 1.4.0 y el runtime Xinfer; no hay soporte documentado para Linux, macOS ni runtimes estandar (vLLM, llama.cpp, Ollama, TGI).
- **Almacenamiento y RAM**: requiere ~180 GiB de NVMe libre y 32 GB+ de RAM; sin `--expert-stripe` en multiples NVMe el rendimiento puede degradarse.
- **Throughput bajo**: 9,8 tok/s en decodificacion es insuficiente para muchas cargas interactivas en produccion; es adecuado para prototipado y evaluacion, no para serving de alta concurrencia.
- **Formato propietario**: `.xinfer` v1 no es un formato estandar; la portabilidad a otros runtimes no esta documentada.
- **Tamano del repo**: 571,0 GB en Hugging Face, con 88 shards; la descarga y el almacenamiento son costosos.

## Enlaces

- Hugging Face: https://huggingface.co/Xinfer/GLM-5.3-Flash-abliterated-Xinfer
- Modelo base abliterated: https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated
- Version GGUF del modelo abliterated: https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated-GGUF
- Modelo base NVFP4: https://huggingface.co/nvidia/GLM-5.3-Flash-NVFP4
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
