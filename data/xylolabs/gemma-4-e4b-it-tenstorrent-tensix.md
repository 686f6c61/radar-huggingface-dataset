# Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix es una exportacion cuantizada de google/gemma-4-E4B-it empaquetada en formato de baldosas (tiles) para las NPU Tensix de Tenstorrent, publicada por Xylolabs (proyecto comunitario independiente no afiliado a Tenstorrent Inc.). El modelo conserva la naturaleza multimodal "any-to-any" del original (texto, imagen y audio) y sustituye los pesos de atencion y MLP por representaciones de coma flotante en bloque (BFP) `bfloat8_b` o `bfloat4_b`, dejando cabeza, embeddings, audio, vision y el resto en `bf16`.

Resuelve un problema concreto de despliegue: ejecutar un modelo de la familia Gemma 4 en aceleradores Tenstorrent (Blackhole/Wormhole) mediante el stack `tt-metal`, `ttnn` y `tt-forge`, algo que el checkpoint original en safetensors para GPU no permite de forma directa. El repositorio ofrece dos variantes empaquetadas (`bfp8-packed/` de 13,720 GB y `bfp4-packed/` de 11,775 GB) con distintas compensaciones entre fidelidad y velocidad.

Es relevante ahora porque amplia el ecosistema de hardware alternativo a GPU en un modelo de 4B, con datos medidos de perplejidad (KL) y rendimiento en Blackhole p300c, y porque la licencia Apache 2.0 (segun la model card) elimina las restricciones que suelen acompanar a la familia Gemma. La ficha no tiene datos de arquitectura publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de google/gemma-4-E4B-it; pesos empaquetados en tiles para Tensix (BFP en atencion y MLP, `bf16` en cabeza, embeddings, audio y vision). Arquitectura interna no detallada |
| Parametros totales | No disponible (el sufijo E4B indica 4B efectivos en el modelo base; no se publica el total) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en atencion y MLP; `bf16` en el resto de modulos |
| Idiomas soportados | No disponible (los benchmarks de fidelidad cubren ingles y coreano) |
| Licencia | Apache 2.0 (segun model card y `LICENSE`; el modelo base Gemma tiene, en general, terminos propios, valorar en produccion) |
| Formato de pesos | Safetensors empaquetados en tiles BFP (`bfp4-packed/`, `bfp8-packed/`), descompactables a `bf16` con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La ficha describe una distribucion cuantizada, no un entrenamiento nuevo: los pesos de `google/gemma-4-E4B-it` se reempaquetan en baldosas Tensix y se cuantizan en formato de coma flotante en bloque con los formatos `bfloat4_b` y `bfloat8_b` de `ttnn`, aplicando la cuantizacion unicamente a las matrices de atencion y MLP. El resto de componentes (cabeza de salida, embeddings, torre de audio, torre de vision y capas residuales) permanecen en `bf16` para limitar la degradacion. El repositorio incluye el script `tensix_bfp.packed unpack` para reconstruir una version `bf16`.

No se publica informacion sobre datos de entrenamiento, uso de RLHF o DPO, ni innovaciones de arquitectura propia; tampoco sobre metodologia de calibracion o de regularizacion de la cuantizacion mas alla de los valores de KL reportados. La ejecucion requiere `tensix-runner` v0.4.0 o superior y kernels `tensix-kernels` compilados para la version de `ttnn` indicada. Los benchmarks se han validado trazando los kernels y comparando contra `transformers` con coincidencia 32/32 y una PCC minimum por capa de 0,999973 o superior.

## Capacidades

- Generacion de texto multimodal en modalidad any-to-any: la pipeline declarada es `any-to-any` e incluye torres de vision y audio (soportadas con `--image` y `--audio` en `tensix-runner` v0.4.0 o superior).
- Razonamiento y chat instructivo, heredados del modelo base `gemma-4-E4B-it-it` (etiquetado como `-it`).
- Procesamiento de imagen a partir del modulo de vision empaquetado en `bf16`.
- Procesamiento de audio a partir del modulo de audio empaquetado en `bf16`.
- Ejecucion en NPU Tensix mediante `ttnn` y, segun la descripcion, `tt-forge`.
- Descompactacion a `bf16` para depuracion o ejecucion fuera de Tensix.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.
- No se documenta thinking mode ni refinamiento razonamiento adicional en la model card.

## Casos de uso

- Investigacion sobre cuantizacion en coma flotante en bloque: el modelo permite comparar directamente `bfloat4_b` frente a `bfloat8_b` sobre el mismo checkpoint base, usando las metricas KL y top-1 publicadas en 7.968 posiciones de chat en ingles y coreano.
- Evaluacion y benchmarks de NPU Tenstorrent: util como referencia reproducible para medir `pp512`, `tg128` y `tg4096` en Blackhole p300c y en configuraciones de 1, 2 y 4 chips.
- Prototipos on-premise sin GPU NVIDIA: integrable en entornos que ya dispongan de TT-QuietBox 2 o tarjetas Wormhole/Blackhole, con consumo medido entre 61 W y 196 W segun el numero de chips.
- Pipeline multimodal ligero en el borde: la combinacion de 4B efectivos con entrada de imagen y audio permite clasificacion y resumen de contenido audiovisual en centros de datos de baja potencia.
- Desarrollo de aplicaciones con `tensix-runner`: el flujo de quickstart y las diferencias entre `bfp4-packed/` y `bfp8-packed/` permiten elegir la variante que mejor equilibra velocidad de decodificacion (hasta un 19 % mas rapido con BFP4 en un chip) y calidad.
- Reproduccion y auditoria de checkpoints comunitarios: al incluirse `NOTICE` con los cambios y estandares de licencia Apache 2.0, resulta adecuado para entornos que requieran trazabilidad de artefactos derivados.

## Benchmarks y rendimiento

Tabla de fidelidad y tamano publicada en la model card:

| Carpeta | Formatos | Tamano (GB) | Mean KL | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; cabeza, embeddings, audio, vision y resto `bf16` | 11,775 | 0,09700 | 86,56 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; cabeza, embeddings, audio, vision y resto `bf16` | 13,720 | 0,00169 | 98,12 |

Los valores KL y top-1 cubren 7.968 posiciones de chat en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.605 | 57,03 | 59,19 | 72,56 | 65,8 | 0,907 |
| `bfp4-packed/` | 2 | 2.527 | 66,64 | 65,79 | 84,38 | 104,6 | 1,240 |
| `bfp4-packed/` | 4 | 3.869 | 76,58 | 74,81 | 89,26 | 192,4 | 2,156 |
| `bfp8-packed/` | 1 | 3.089 | 54,67 | 54,12 | 61,17 | 61,6 | 1,006 |
| `bfp8-packed/` | 2 | 3.637 | 68,46 | 67,44 | 76,77 | 112,5 | 1,466 |
| `bfp8-packed/` | 4 | 2.976 | 68,21 | 67,97 | 83,13 | 196,6 | 2,364 |

Todas las filas coinciden con `transformers` en 32/32 y con una PCC minima por capa de 0,999973 o superior.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c y, por el etiquetado, Wormhole). No es un checkpoint ejecutable en GPU NVIDIA/AMD sin pasar por la descompactacion a `bf16` y un flujo alternativo.
- Tamano en disco de los artefactos: 11,775 GB para `bfp4-packed/` y 13,720 GB para `bfp8-packed/`; el repositorio completo ocupa 16,0 GB.
- Consumo medido: de 61,6 W (1 chip, BFP8) a 196,6 W (4 chips, BFP8); el rango BFP4 va de 65,8 W a 192,4 W.
- Eficiencia energetica: 0,907 J/tok (1 chip BFP4) frente a 2,364 J/tok (4 chips BFP8).
- Escalado multi-chip disponible en configuraciones de 1, 2 y 4 chips, con mejor rendimiento `pp512` en 4 chips BFP4 (3.869 t/s) y `tg128` en 4 chips BFP4 (76,58 t/s).
- Software necesario: `tensix-runner` v0.4.0 o superior y kernels `tensix-kernels` (rama `v0.4.0`); la primera ejecucion compila kernels y es mas lenta.
- VRAM estimada para GPU: no disponible.
- Opciones de despliegue: `tensix-runner` (principal); descompactacion a `bf16` con `tensix_bfp.packed unpack` para otros entornos; no se documentan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad/fidelidad | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix (BFP8) | 4B efectivos, total no disponible | No disponible | Mean KL 0,00169; top-1 98,12 % | Tensix (Blackhole/Wormhole) | Apache 2.0 (model card) | HF, 0 descargas |
| Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix (BFP4) | 4B efectivos, total no disponible | No disponible | Mean KL 0,09700; top-1 86,56 % | Tensix (Blackhole/Wormhole) | Apache 2.0 (model card) | HF, 0 descargas |
| google/gemma-4-E4B-it (original) | 4B efectivos | No disponible | Referencia (fidelidad 100 %) | GPU estandar | Terminos de Gemma (no detallados) | HF |
| Otros cuantizados comunitarios de Gemma 4 E4B en formatos GGUF o AWQ | No disponible | No disponible | No disponible | CPU/GPU | Variable | No disponible |

La comparacion con terceros no puede cerrarse con datos de la informacion disponible; unicamente se dispone de la relacion directa entre las dos variantes BFP y el checkpoint base.

## Limitaciones y advertencias

- La variante BFP4 multiplica por 57 el error de KL respecto a BFP8 (0,097 frente a 0,00169) y pierde mas de 11 puntos de top-1 (86,56 % frente a 98,12 %); no es apta para tareas sensibles a fidelidad sin evaluacion previa.
- La cuantizacion solo se aplica a atencion y MLP; el resto permanece en `bf16`, por lo que el tamaño final (11,8-13,7 GB) no es equiparable a un cuantizado de 4 bits completo.
- El modelo base es Gemma 4, originalmente publicado con terminos propios de Google; la model card declara Apache 2.0 en la derivada, pero conviene verificar la compatibilidad de uso comercial y de distribucion con el modelo original y con su `LICENSE`.
- Requiere `tensix-runner` v0.4.0 o superior y la compilacion de kernels `tensix-kernels`; la primera ejecucion es lenta por dicha compilacion.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de esa empresa.
- No hay informacion publicada sobre sesgos, idiomas soportados completos, riesgo de alucinacion ni sobre el comportamiento con contextos largos; los benchmarks de cualidad solo cubren ingles y coreano.
- No se documenta compatibilidad con tool calling, agentes ni modos de razonamiento adicionales; no es posible asumir estas funciones sin verificarlas en el modelo base.
- El repositorio registra 0 descargas y 0 likes en la informacion disponible, sin evidencia de uso en produccion.
- Escalar a 4 chips multiplica el consumo (hasta 196,6 W) sin mejorar las metricas de `tg128` en BFP8 (68,21 frente a 68,46 t/s en 2 chips), con peor `pp512` (2.976 frente a 3.637 t/s).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels (rama `v0.4.0`): https://github.com/XylolabsInc/tensix-kernels
- Tabla completa de benchmarks: BENCHMARKS.md en el repositorio del modelo (enlace relativo a la raiz del repositorio de Hugging Face)
- Licencia: LICENSE en el repositorio de Hugging Face
- Cambios respecto al modelo base: NOTICE en el repositorio de Hugging Face
