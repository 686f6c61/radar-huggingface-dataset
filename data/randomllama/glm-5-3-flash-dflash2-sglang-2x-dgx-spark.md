# randomllama/GLM-5.3-Flash-DFlash2-SGLang-2x-DGX-Spark

## Resumen

GLM-5.3-Flash-DFlash2-SGLang-2x-DGX-Spark es una receta de despliegue publicada por el usuario randomllama en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un paquete de configuracion, parches y scripts para servir el modelo zai-org/GLM-5.3-Flash junto con un drafter especulativo (incoai/GLM-5.3-Flash-DFlash2) sobre dos nodos NVIDIA DGX Spark con GPU GB10 (arquitectura ARM aarch64, sm_121) mediante SGLang con paralelismo tensorial TP=2.

El objetivo de la receta es resolver un problema practico de ingenieria: hacer arrancar GLM-5.3-Flash en NVFP4 con cache KV en fp8, decodificacion especulativa DFlash2 y vision activa en un cluster domestico de dos DGX Spark, documentando los cuatro parches necesarios para que la pila funcione. Es relevante porque desbloquea en hardware de escritorio profesional configuraciones que hasta ahora solo funcionaban en GPU de centro de datos, y lo hace con mediciones reproducibles de throughput, latencia de primer token (TTFT) y pruebas de correctitud bajo carga.

El contexto maximo configurado en la receta es de 131 000 tokens con un pool de KV de aproximadamente 242 000 tokens, y el modelo base tiene soporte de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base zai-org/GLM-5.3-Flash; la receta no detalla la arquitectura interna) |
| Parametros totales | No disponible para el modelo base; el drafter incoai/GLM-5.3-Flash-DFlash2 tiene 1B en BF16 |
| Parametros activos | No disponible |
| Longitud de contexto | 131 000 tokens configurados en la receta (pool KV de aproximadamente 242 000 tokens) |
| Tipos de cuantizacion | NVFP4 para los pesos (LibertAIDAI/GLM-5.3-Flash-NVFP4); cache KV en fp8; drafter en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT para este repositorio; atencion: el drafter incoai/GLM-5.3-Flash-DFlash2 tiene licencia de investigacion y evaluacion, no comercial sin consentimiento escrito |
| Formato de pesos | safetensors (repositorios en Hugging Face, ~181 GiB para NVFP4 en unos 48 shards; drafter en un unico shard) |

## Arquitectura y entrenamiento

Este repositorio no contiene pesos propios ni documenta entrenamiento. Es una receta de inferencia para el modelo GLM-5.3-Flash (zai-org) combinado con un draft model de decodificacion especulativa denominado DFlash2 (incoai). La receta describe la pila de inferencia: imagen Docker lmsysorg/sglang:glm-5.3-flash-arm64 construida sobre la rama refs/pull/36507/head de SGLang, con paralelismo tensorial TP=2 entre dos nodos GB10 conectados mediante CX-7 y RoCE de doble rail con MTU 9000.

La innovacion tecnica principal que documenta la model card son cuatro parches y correcciones necesarios para ejecutar esta combinacion en GB10 (sm_121): la captura DFLASH mediante el adaptador en models/glm5_next.py (PR #36708), el soporte de cache KV en fp8 (PR #36904), la concurrencia de mas de 2 streams DFlash (issue #36889) y la ejecucion de prompts de 100 000 tokens (issue #36941). Ademas se aplica chunked prefill de 4096 tokens, draft size D=5 y block size 8 para el drafter. No se indica en la informacion disponible si el modelo base se entreno con RLHF, DPO u otras tecnicas, ni se detalla la composicion del dataset.

## Capacidades

- Generacion de texto y codigo: la receta reporta throughput medido de 28.6 tok/s en codigo y 23.6 tok/s en prosa con un solo stream.
- Vision: soporte de entrada de imagenes verificado como funcional en la configuracion de produccion.
- Decodificacion especulativa: integracion de drafter DFlash2 con tamano de bloque 8 para acelerar la generacion.
- Procesamiento de prompts largos: verificado con exito sobre prompts de 100 000 tokens (104 s).
- Concurrencia multi-stream: hasta 12 streams concurrentes con throughput agregado de 83.2 tok/s.
- Correccion bajo carga: 44 de 44 pruebas superadas en escenarios de concurrencia 1, 4 y 8.
- Idiomas especificos: no disponible.
- Tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Bring-up de cluster de dos DGX Spark: un operador que quiera desplegar GLM-5.3-Flash en dos GB10 puede seguir la receta y reducir una noche de depuracion a aproximadamente una hora, evitando los cuatro bloqueos documentados (parche de captura DFLASH, KV en fp8, concurrencia DFlash y prompts de 100k).
- Servicio de codigo asistido con latencia aceptable: el modelo mantiene 28.6 tok/s en modo codigo y puede atender hasta 8 streams simultaneos con correccion verificada de 44/44 pruebas, lo que permite usarlo en flujos de autocompletado o generacion de funciones siempre que el trafico no exceda el throughput agregado medido.
- Analisis de imagenes en entornos locales: la vision esta operativa en la configuracion de la receta, por lo que es posible ejecutar tareas de descripcion o interpretacion de imagenes sin delegar en APIs externas.
- Evaluacion experimental de decodificacion especulativa: la receta documenta LADDER.md y RESULTS.md con experimentos y comparativa frente a la alternativa EXL3+vLLM sobre el mismo hardware, lo que la convierte en referencia para medir el impacto de DFlash2 con D=5 en GB10.
- Base para migraciones controladas de pila de inferencia: el repositorio describe un porfolio con dos lanes (Qwen3.8-Flash-Next-NVFP4 y la nueva de GLM) y un procedimiento de rollback, util para operadores que quieran cambiar de modelo sin perder servicio.
- Laboratorio de KV cache cuantizada en fp8 sobre GB10: las pruebas de preflight, los probes y los parches permiten validar el comportamiento de la cache KV en fp8 en arquitecturas sm_121 con memoria unificada de 121.7 GB.

## Benchmarks y rendimiento

Metricas reportadas por el autor en la model card (cluster de 2x DGX Spark GB10, TP=2, temperatura 0, stream desactivado, medias de n=5, relojes de fabrica):

| Metrica | Valor |
|---|---:|
| Codigo, stream unico | 28.6 tok/s |
| Prosa, stream unico | 23.6 tok/s |
| Agregado c8 (8/8 concurrentes) | 77.4 tok/s |
| Agregado c12 (12/12 concurrentes) | 83.2 tok/s |
| TTFT a 16k en caliente | ~6.6 s |
| Prompt de 100 000 tokens | PASS en 104 s |
| Correctitud bajo carga | 44/44 (c1/c4/c8) |
| Vision (imagen) | funcionamiento confirmado |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- Memoria unificada: 121.7 GB por nodo DGX Spark (GB10, sm_121, aarch64), con 2.7 TB de disco libre por nodo; aproximadamente 100 GB por nodo ocupados por el lane en ejecucion.
- GPU compatibles con la receta: exclusivamente 2x DGX Spark (GB10). No se documenta soporte para A100, H100 ni RTX 4090 en este repositorio.
- Cabida en GPU de consumo: no se documenta para consumo; 2x GB10 es hardware profesional compacto y la configuracion consume ~100 GB por nodo.
- Pesos: LibertAIDAI/GLM-5.3-Flash-NVFP4 ocupa ~181 GiB en unos 48 shards; el drafter incoai/GLM-5.3-Flash-DFlash2 ocupa ~2 GiB en BF16.
- Despliegue: imagen Docker lmsysorg/sglang:glm-5.3-flash-arm64 (digest sha256:73f9294b78e38...), SGLang sobre refs/pull/36507/head con parche manual; puerto por defecto 30000; nombre de modelo servido glm-5.3-flash-dflash2.
- Red: doble rail RoCE con MTU 9000 (enp1s0f1np1 y enP2p1s0f1np1), HCA rocep1s0f1 y roceP2p1s0f1, conexion CX-7 directa entre nodos.
- Requisitos previos: flag de hotplug ausente (/etc/nvidia/cx7-hotplug-enabled), earlyoom detenido, page cache liberado antes de la carga.
- Latencia y throughput: los indicados en la tabla de benchmarks (TTFT ~6.6 s a 16k, 23.6-28.6 tok/s en stream unico, 77.4-83.2 tok/s agregados a concurrencia 8 y 12).

## Comparativa con modelos similares

| Modelo / receta | Hardware | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta receta: GLM-5.3-Flash + DFlash2 en SGLang (2x DGX Spark) | 2x GB10, 121.7 GB/nodo | 131k tokens | 28.6 tok/s codigo (c1), 83.2 tok/s (c12) | MIT (repo); drafter solo investigacion | Hugging Face, receta publica |
| Lane alternativo EXL3 + vLLM sobre el mismo rig | 2x GB10 | No disponible | Comparativa en RESULTS.md del propio repositorio (valores no proporcionados aqui) | No disponible | No disponible |
| Lane previo Qwen3.8-Flash-Next-NVFP4 sobre los mismos dos nodos | 2x GB10 | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

No se dispone en la informacion proporcionada de comparativas homogeneas frente a otros modelos de la misma categoria con resultados de benchmarks publicos.

## Limitaciones y advertencias

- La receta solo cubre 2x DGX Spark (GB10, sm_121, aarch64). No esta documentado su funcionamiento en otras GPU ni en x86.
- El drafter incoai/GLM-5.3-Flash-DFlash2 esta con gate manual y licencia de investigacion y evaluacion; no se permite uso comercial o de produccion sin consentimiento escrito (contact@inco.ai). El uso en una empresa debe revisarse antes de aceptar la licencia.
- Los dos lanes (GLM y Qwen) compiten por aproximadamente 100 GB por nodo y no pueden coexistir; para arrancar la nueva receta hay que aprobar una ventana de mantenimiento y detener el servicio existente.
- El parche DFLASH (PR #36708) es posterior a la imagen Docker publicada y hay que aplicarlo manualmente; sin el, la captura DFLASH no funciona.
- Requiere verificacion manual de digests de imagen entre nodos y probes de deteccion de parche con control negativo; un error en este paso invalida el despliegue.
- Las cifras de rendimiento corresponden a relojes de fabrica, temperatura 0, stream desactivado y medias de n=5; pueden variar con la temperatura, la concurrencia y la longitud de prompt.
- Antes de arrancar hay que comprobar que el flag de hotplug de CX-7 esta ausente y que earlyoom esta detenido; de lo contrario el proceso falla.
- No se documentan sesgos del modelo ni comportamiento multilingue concreto en la informacion disponible.
- No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) que permitan evaluar la calidad frente a modelos alternativos.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; es una receta comunitaria sin validacion externa documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/randomllama/GLM-5.3-Flash-DFlash2-SGLang-2x-DGX-Spark
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Pesos NVFP4: https://huggingface.co/LibertAIDAI/GLM-5.3-Flash-NVFP4
- Drafter DFlash2 (con gate): https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Pull request de SGLang con la rama de soporte: https://github.com/sgl-project/sglang/pull/36507
- PR #36708 (adaptador de captura DFLASH; mencionado en la model card sin URL explicita en el texto proporcionado): https://github.com/sgl-project/sglang/pull/36708
- PR #36904 (cache KV en fp8): https://github.com/sgl-project/sglang/pull/36904
- Issue #36889 (concurrencia de streams DFlash): https://github.com/sgl-project/sglang/issues/36889
- Issue #36941 (prompts de 100k tokens): https://github.com/sgl-project/sglang/issues/36941
