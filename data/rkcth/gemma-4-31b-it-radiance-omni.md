# rkcth/Gemma-4-31B-it-Radiance-Omni

## Resumen

Gemma-4-31B-it-Radiance-Omni es una cuantizacion y empaquetado del modelo multimodal `google/gemma-4-31b-it` para el runtime Radiance Omni v3.2.0. Lo publica el usuario rkcth en Hugging Face como primer lanzamiento publico del formato `.omni` v1.0, y combina cuantizacion W4A8, decodificacion especulativa DFlash con `d=15` y soporte de entrada de imagen junto con texto (`image-text-to-text`). El bundle pesa 23,5 GB (21,90 GiB) y agrupa dos perfiles de comportamiento: `auto` y `auto_uncensored`.

El modelo base tiene 31 000 millones de parametros y el autor mantiene la cache KV en `bf16` sin cuantizar de forma predeterminada, tras medir que la V-cache de Gemma-4 es especialmente sensible a cuantizacion de baja precision. Con esa configuracion el bundle cubre hasta 349 952 tokens de contexto en `TP=2`. La relevancia ahora es infraestructural: permite ejecutar un modelo de 31B multimodal en GPU consumer o de estacion de trabajo de 32 GB, con soporte de AMD ROCm (RDNA4) y NVIDIA Ada (sm_89) y Blackwell (sm_120), sin Docker mediante paquetes nativos de Linux.

El modelo resuelve en la practica el despliegue de Gemma-4 a 31B en hardware limitado, pero la publicacion tiene 0 descargas y 0 likes en el momento de redactar esta ficha, lo que la convierte en un artefacto nuevo y sin validacion externa. El conteo total de descargas, los idiomas declarados y los benchmarks de capacidades no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto), modelo base `google/gemma-4-31b-it`; runtime Radiance Omni (`arch/gemma4`) |
| Parametros totales | 31B (según nombre e ID del model base) |
| Parametros activos | No disponible |
| Longitud de contexto | 349 952 tokens con `TP=2` (cache KV `bf16`); no disponible para `TP=1` |
| Tipos de cuantizacion | W4A8 (4-bit pesos, 8-bit activaciones); cache KV obligatoria en `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Gemma (Google Gemma Terms of Use) |
| Formato de pesos | `.omni` v1.0 (archivo `gemma4-31b-it-w4a8-df-v3.omni`, 23 511 585 344 bytes / 21,90 GiB) |
| Tamaño del repositorio | 23,5 GB |
| Decodificacion especulativa | DFlash, `d=15` |
| Pipeline declarado | `image-text-to-text` |
| Autor | rkcth |
| Fecha de creacion | 2026-12-25 |
| Ultima actualizacion | 2026-12-26 |
| Hash SHA-256 del paquete | `c719e12cc02e8fa422486b85664bd532640869345e1d2bbd196ef9940c094b66` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion W4A8 del modelo base `google/gemma-4-31b-it`, empaquetada en el formato `.omni` v1.0 propio del proyecto Radiance Omni. El runtime está soportado por `arch/gemma4` del proyecto upstream `StillDeadcode/radiance`, y añade decodificacion especulativa DFlash con profundidad `d=15`. La cuantizacion reduce el peso total a 21,90 GiB, dentro de un presupuesto de 32 GB en `TP=1`. No se han publicado detalles sobre los datos de entrenamiento, el proceso de destilacion, su composicion ni si hubo RLHF o DPO. Tampoco se indica el numero de tokens de entrenamiento.

La contribucion tecnica principal es la politica de cache KV. En pruebas KLD de cinco brazos sobre 2× R9700 (Radeon PRO), el autor observo que la V-cache de Gemma-4 tiene valores atipicos que se degradan mucho con baja precision (KLD de `i6-4r` de 0,1747 y `PPL× 1,0802`), por lo que fija la cache KV en `bf16` sin cuantizar como comportamiento obligatorio. Se comprobaron 6 de 6 pruebas NIAH en 32K, 64K y 128K.

El paquete incluye dos perfiles de comportamiento bloqueados. El perfil `auto` utiliza control de salida `think_exit` y `think_exit_by_effort` con una etiqueta de control `channel`, sin refused predefinidos; en `dev_swe_multilib_60` obtiene 42/60 (70,00 %) frente a 39/60 (65,00 %) del modelo original, y en `dev_hard_if_60` obtiene 58/60 (96,67 %) frente a 57/60 (95,00 %). El perfil `auto_uncensored` es una opcion por peticion (`control_vector: auto_uncensored`) que aplica una proyeccion Winsorizada de rango 1 en las capas `L25..36` y logra una elevacion de rechazo de 9/10 (90 %) sin rechazos falsos en 10 de 10 peticiones benignas.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagen y texto (pipeline `image-text-to-text`).
- Procesamiento de imagenes y respuestas sobre ellas, por el modelo base Gemma-4 multimodal.
- Control de nivel de esfuerzo de pensamiento (`think_exit_by_effort`) mediante etiquetas think y el canal de salida.
- Decodificacion especulativa DFlash para aumentar el throughput, configurable con `d=15`.
- Modo de respuesta sin censura opt-in por peticion (`auto_uncensored`).
- Contexto largo con pruebas de recuperacion NIAH a 32K, 64K y 128K.
- Ejecucion en AMD ROCm y NVIDIA CUDA (Ada y Blackwell) mediante el runtime Radiance Omni.
- No se dispone de informacion sobre soporte de tool calling, seleccion de funciones, agentes o multi-step reasoning.
- No se dispone de informacion sobre capacidades multilingues concretas ni sobre audio.

## Casos de uso

- Despliegue en estacion de trabajo de 32 GB: el paquete `.omni` cuantizado a W4A8 ocupa 21,90 GiB y cabe en una GPU de 32 GB con `TP=1`, lo que permite ejecutar un modelo de 31B multimodal en hardware sin centros de datos.
- Inferencia prolongada con contexto largo: la ventana de 349 952 tokens con cache KV en `bf16` y las pruebas NIAH 6/6 a 32K/64K/128K permiten tareas de recuperacion sobre documentos extensos con menor riesgo de perdida por cuantizacion de KV.
- Servidor local de chat multimodal: se levanta con `radiance /models/gemma4-31b-it-w4a8-df-v3.omni --port 8000`, asi que encaja en entornos auto-hospedados de atencion a usuario con imagen y texto.
- Despliegue sin Docker en Linux: los paquetes nativos del instalador (`install.sh --native`) permiten instalar en servidores donde Docker no esta permitido o no es deseable.
- Integracion en entornos mixtos AMD/NVIDIA: el soporte de ROCm/RDNA4 y CUDA Ada/Blackwell permite reutilizar infraestructura heterogenea sin reenseriar el modelo.
- Laboratorio de seguridad y evaluacion de rechazo: el perfil `auto_uncensored` como opcion por peticion, con 90 % de rechazo y 0 falsos positivos, permite estudiar el comportamiento de seguridad del modelo original.
- Desarrollo con requisitos de latencia: la decodificacion especulativa DFlash deja al modelo capacitado para respuestas interactivas, con un presupuesto de memoria controlado.

## Benchmarks y rendimiento

Los resultados publicados se refieren a la calidad y al perfil de seguridad del bundle frente al modelo original, no a benchmarks academicos de capacidades.

| Benchmark | Stock | Radiance v3.2.0 `auto` | Diferencia |
|---|---|---|---|
| `dev_swe_multilib_60` | 39/60 (65,00 %) | 42/60 (70,00 %) | +5,00 pp |
| `dev_hard_if_60` | 57/60 (95,00 %) | 58/60 (96,67 %) | +1,67 pp |
| Exactitud de restricciones | no disponible | 98,04 % | no disponible |
| Respuestas `vis_empty` | 2 | 0 | -2 |
| Truncamientos / garble / fugas | no disponible | 0 / 0 / 0 | no disponible |
| NIAH 32K / 64K / 128K | no disponible | 6/6 | no disponible |
| KLD KV `i6-4r` (pruebas 5 brazos) | no disponible | 0,1747 | no disponible |
| PPL× KV `i6-4r` | no disponible | 1,0802 | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor menciona un "BetterBench 26.12.2.2 Speed Shootout", pero no se proporcionan cifras en la model card.

## Requisitos de hardware

- VRAM: 32 GB en `TP=1`, 2× 32 GB en `TP=2` o 96 GB en `TP=1`, con el paquete `.omni` de 21,90 GiB y la cache KV en `bf16`.
- GPU compatibles: AMD ROCm (tag `:v3.2.0`, con soporte RDNA4), NVIDIA Ada `sm_89` (`:cuda-v3.2.0`) y NVIDIA Blackwell `sm_120`.
- GPU consumer: el perfil `TP=1` de 32 GB permite ejecuciones en tarjetas de ese tamano; no esta documentado el comportamiento en tarjetas de 16 GB ni en consumer de gama media.
- Despliegue: runtime Radiance Omni v3.2.0 (Docker CLI con tags `:v3.2.0` / `:cuda-v3.2.0` y paquetes nativos Zero-Docker de Linux); compatible con el script de instalacion `install.sh --native --version v3.2.0`.
- Latencia y throughput: no disponibles; el autor alude a una comparativa de velocidad, pero no publica cifras en la model card.
- Pruebas realizadas en 2× Radeon PRO R9700 para los estudios KLD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|---|
| `google/gemma-4-31b-it` | 31B | no disponible | safetensors / pesos originales | Gemma | Hugging Face (modelo base) | Modelo de referencia sin cuantizar; mayor uso de memoria |
| `rkcth/Gemma-4-31B-it-Radiance-Omni` | 31B (W4A8) | 349 952 tokens (`TP=2`) | `.omni` v1.0 | Gemma | Hugging Face | 21,90 GiB; perfiles `auto` y `auto_uncensored` |
| Otros modelos cuantizados de Gemma-4 (GGUF, AWQ, GPTQ) | 31B | no disponible | GGUF / safetensors | Gemma | no disponible en esta ficha | No hay datos verificados en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento entre alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y fidelidad: no se documentan evaluaciones, y el bundle reporta 98,04 % de exactitud de restricciones en `dev_hard_if_60`, no un 100 %.
- Sesgos conocidos: no se han documentado sesgos del modelo base ni del empaquetado en la model card.
- Idiomas: no se declara la lista de idiomas soportados; solo existe un benchmark `dev_swe_multilib_60` sin detalle de cobertura lingüistica.
- Restricciones de licencia: la licencia es la Gemma Terms of Use, no una licencia permisiva; conviene revisar restricciones de uso comercial del modelo base antes de prod.
- La cuantizacion W4A8 modifica la precision y los benchmarks contra el modelo original solo cubren dos conjuntos reducidos de 60 casos.
- La cache KV en `bf16` es obligatoria; cuantizarla reduce la calidad de forma medible segun las pruebas KLD del autor, lo que limita el ahorro de memoria.
- El perfil `auto_uncensored` elimina rechazos en un 90 % de casos de prueba, con implicaciones legales y de seguridad si se activa en produccion; ademas es opt-in por peticion.
- Artefacto muy reciente (creado el 25 y actualizado el 26 de diciembre de 2026) con 0 descargas y 0 likes: sin validacion externa ni certificacion de integridad por terceros; la verificacion queda en el SHA-256 publicado.
- El formato `.omni` v1.0 y el runtime Radiance Omni estan fuera de los ecosistemas habituales (vLLM, llama.cpp, Ollama); no hay informacion sobre soporte de esos backends.
- No hay compatibilidad confirmada con GPU consumer de menos de 32 GB.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Gemma-4-31B-it-Radiance-Omni
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Repositorio Radiance Omni: https://github.com/rkcth/radiance-omni
- Release v3.2.0: https://github.com/rkcth/radiance-omni/releases/tag/v3.2.0
- Notas de release: https://github.com/rkcth/radiance-omni/blob/v3.2.0/docs/RELEASE_NOTES_v3.2.0.md
- Proyecto upstream Radiance: https://codeberg.org/StillDeadcode/radiance
- Script de instalacion: https://raw.githubusercontent.com/rkcth/radiance-omni/main/install.sh
- Fichero del paquete: https://huggingface.co/rkcth/Gemma-4-31B-it-Radiance-Omni/resolve/main/gemma4-31b-it-w4a8-df-v3.omni
- Imagen del benchmark de velocidad: `assets/v320_betterbench_speed_shootout.jpg`
