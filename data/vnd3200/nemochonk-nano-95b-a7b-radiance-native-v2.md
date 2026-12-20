# VND3200/NemoChonk-Nano-95B-A7B-Radiance-Native-v2

## Resumen

NemoChonk-Nano-95B-A7B-Radiance-Native-v2 es un contenedor de inferencia en formato `.rad` para el motor Radiance, construido a partir del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (conocido como Mistral 5 Nano). Lo publica el usuario VND3200 en Hugging Face y no es un modelo nuevo: es una reconversion del checkpoint original de Mistral para corregir un fallo de carga de la cabeza de prediccion multi-token (MTP) que impedia arrancar el contenedor previo en Radiance 2.11.0.

El modelo subyacente es una arquitectura MoE de 95.000 millones de parametros totales con 7.000 millones activos, disenada para tareas de imagen-texto a texto (pipeline `image-text-to-text`) y con soporte de decodificacion especulativa mediante MTP. El contenedor ocupa 58,79 GiB y conserva los expertos en MXFP4 bit-exactos y el resto de pesos en BF16, sin recuantizacion.

Su relevancia es acotada pero practica: permite ejecutar el modelo en GPUs AMD RDNA4 (Radeon AI PRO R9700) con Radiance 2.11.0 o superior, con un pool de KV cache de 12,4 GiB por tarjeta que habilita hasta 2.048.032 tokens en 5 secuencias de 409.600 tokens. No tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistrallarge5` (MoE con cabeza MTP de prediccion multi-token) |
| Parametros totales | 95B (según nombre del modelo) |
| Parametros activos | 7B (según nombre del modelo) |
| Longitud de contexto | Hasta 409.600 tokens por secuencia en la configuracion medida (5 secuencias x 409.600 tokens con 12,4 GiB de KV por tarjeta); maximo nativo no disponible |
| Tipos de cuantizacion | MXFP4 para expertos (bit-exacto del release), BF16 para el resto; KV cache en FP8 nativo |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta `other`) |
| Formato de pesos | Contenedor `.rad` (Radiance); checkpoint original en safetensors (`consolidated-0000X-of-00004.safetensors`) |
| Tamano del contenedor | 63.139.196.928 bytes (58,79 GiB) |
| Numero de pesos | 30.744 tensores (30.835 nombres en `rad-info -v`) |
| Vocabulario | 262.144 tokens |
| SHA-256 | `be8177c69a52540b2807b4026001b4ae4bfde8dcb633230e0e48da7a391156f4` |
| Motor de inferencia | Radiance 2.11.0 o superior |

## Arquitectura y entrenamiento

La arquitectura declarada es `mistrallarge5`, una variante MoE del linaje Mistral 5 con 95B de parametros totales y 7B activos. El checkpoint incorpora una cabeza de prediccion multi-token (MTP) que actua como draft head para decodificacion especulativa: el servidor Radiance registra `speculation: 'mtp' drafts 3 token(s) a step`, es decir, propone 3 tokens por paso de especulacion. La cabeza MTP incluye pesos de atencion (`attn_qkv`, `attn_output`, `attn_idx_wq_b`, `attn_idx_wkw`), capas FFN latentes (`ffn_latent_in`, `ffn_latent_out`, `ffn_up_shexp`, `ffn_down_shexp`) y dos pesos `glm_router`.

El contenedor no aplica cuantizacion adicional: los expertos mantienen los bytes MXFP4 del release oficial y el resto de pesos permanece en BF16. La conversion se realizo con `rad-convert` de la imagen Docker `stilldeadcode/radiance:2.11.0` usando la receta `nemochonk-nano-native`, sin calibracion, en aproximadamente un minuto sobre NVMe. La correccion respecto al contenedor anterior (`1337Hero/nemochonk-nano-native-radiance`) consiste en renombrar ocho pesos del draft head que estaban bajo el prefijo duplicado `mtp.mtp.blk.72.*` para que coincidan con el prefijo `mtp.blk.72.*` que declara el plugin fusionado en Radiance 2.11.0. Los dos pesos `glm_router` conservan el prefijo duplicado porque asi lo espera el plugin.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Mistral 5 Nano (capacidades concretas no detalladas en la informacion disponible).
- Procesamiento de imagen y texto como entrada (`image-text-to-text`), segun el pipeline declarado.
- Decodificacion especulativa con cabeza MTP: 3 tokens draft por paso, activada por defecto en Radiance 2.11.0.
- Soporte de contexto largo: hasta 409.600 tokens por secuencia en la configuracion medida con 5 slots.
- Ejecucion multi-GPU con tensor parallelism (`tp: 2` verificado en 2x R9700).
- KV cache en FP8 nativo del checkpoint.
- Capacidades de tool calling, agentes, multilingues y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware AMD RDNA4: el contenedor esta verificado en 2x Radeon AI PRO R9700 con `tp: 2` y KV cache FP8, lo que permite desplegar un MoE de 95B en 64 GiB de VRAM sin depender de CUDA.
- Procesamiento de documentos largos con vision: con hasta 409.600 tokens por secuencia y entrada imagen-texto, el modelo puede analizar documentos extensos con imagenes intercaladas en una sola pasada.
- Servicio de chat multi-turno de alta concurrencia: la configuracion medida soporta 5 secuencias concurrentes con 340-351 tok/s agregados, adecuada para atencion al cliente o asistentes internos con varios usuarios simultaneos.
- Pipelines de razonamiento con prompts largos: el prefill de 7.000-8.300 tok/s en prompts de 37k tokens permite alimentar contextos extensos (informes, codebases, historiales) con latencia de primer token contenida.
- Generacion acelerada por especulacion: la cabeza MTP activa reduce el coste de decodificacion, util en tareas de generacion larga como resumenes o redaccion asistida.
- Reproduccion de builds de inferencia: el README documenta el proceso completo de conversion con `rad-convert`, util para equipos que necesitan reconstruir el contenedor o auditar la correspondencia de nombres de pesos.
- Evaluacion de modelos Mistral 5 Nano en entornos sin GPU NVIDIA: al estar empaquetado para Radiance sobre ROCm/HIP, sirve para validar el modelo en infraestructura AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El README solo incluye mediciones de rendimiento de inferencia en 2x R9700 (64 GiB VRAM), `tp: 2`, KV cache FP8, MTP activo, 409,6k x 5 slots, ejecuciones unicas de un benchmark fijo:

| Metrica | Valor |
|---|---|
| Decode, un stream | 103-109 tok/s |
| Decode, 5 streams concurrentes | 340-351 tok/s agregados (68-79 tok/s por stream) |
| Prefill, prompt de 37k tokens | 7.000-8.300 tok/s |
| Arranque hasta `server: listening` | ~24 s |
| Pool de KV cache | 12,4 GiB por tarjeta = 2.048.032 tokens |

El propio autor advierte que la velocidad de decode depende del contenido generado: texto de razonamiento entre 80 y 109 tok/s, prosa conectada con cifras no disponibles en el extracto.

## Requisitos de hardware

- VRAM estimada: 58,79 GiB de pesos; en la configuracion verificada, 2x R9700 (64 GiB totales) con `tp: 2` y 12,4 GiB de KV cache por tarjeta.
- GPU recomendadas: 2x AMD Radeon AI PRO R9700 (RDNA4) es la unica configuracion verificada. No hay datos para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el tamano del contenedor (58,79 GiB) excede la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: exclusivamente Radiance 2.11.0 o superior mediante imagen Docker `stilldeadcode/radiance:2.11.0`, con `/model.rad` y `config.yml` montados. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Requisitos del contenedor: dispositivos `/dev/kfd` y `/dev/dri`, grupos video y render, `ipc: host`, `shm_size: 32g`, `seccomp=unconfined`, `SYS_PTRACE`, `memlock: -1` y `HIP_VISIBLE_DEVICES`.
- Latencia y throughput: arranque ~24 s; decode 103-109 tok/s con un stream y 340-351 tok/s agregados con 5 streams; prefill 7.000-8.300 tok/s en 37k tokens.
- Alternativa sin draft head: `num-speculative-tokens: 0` permite arrancar contenedores antiguos con MTP roto, a costa de un decode mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Estado |
|---|---|---|---|---|---|
| VND3200/NemoChonk-Nano-95B-A7B-Radiance-Native-v2 | 95B totales / 7B activos | Hasta 409.600 tokens por secuencia en la config medida | `.rad` / Radiance 2.11.0+ | mistral-5-ecosystem-open-weight-license | Publicado, 0 descargas |
| 1337Hero/nemochonk-nano-native-radiance | 95B totales / 7B activos | No disponible | `.rad` / Radiance (plugin pre-merge) | mistral-5-ecosystem-open-weight-license | Contenedor previo con MTP roto en 2.11.0 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | safetensors / sin motor especificado | mistral-5-ecosystem-open-weight-license | Modelo base oficial |

No se dispone de datos de rendimiento comparativo entre estos tres artefactos mas alla de la correccion de nombres de pesos y la activacion del draft head.

## Limitaciones y advertencias

- El contenedor solo funciona en Radiance 2.11.0 o superior; imagenes anteriores no incluyen la arquitectura `mistrallarge5`.
- La verificacion de la correccion se hizo comparando nombres de pesos con `rad-info -v` (30.835 nombres en ambos contenedores, diferencia exacta de 8 pesos); los bytes de los tensores no se compararon.
- El contenedor IQ8R del mismo repositorio de origen no fue probado.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo `other`; las condiciones exactas de uso comercial deben consultarse en el enlace de licencia del modelo base.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base.
- El rendimiento medido corresponde a una unica configuracion de hardware (2x R9700) y ejecuciones unicas de un benchmark fijo; no hay datos de otras GPUs ni de latencia en carga sostenida.
- El proceso de build depende de descargar el tokenizer y la plantilla de chat (`mistrallarge5.jinja`) desde repositorios de terceros (`gostar77/NemoChonk-Nano-95B-A7B-Preview-radiance` y `1337Hero/nemochonk-nano-native-radiance`), no del repositorio oficial de Mistral.
- El contenedor tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/VND3200/NemoChonk-Nano-95B-A7B-Radiance-Native-v2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- PR del plugin `mistrallarge5`: https://codeberg.org/StillDeadcode/radiance/pulls/1394
- Contenedor previo: https://huggingface.co/1337Hero/nemochonk-nano-native-radiance
- Tokenizer y plantilla de chat: https://huggingface.co/gostar77/NemoChonk-Nano-95B-A7B-Preview-radiance
