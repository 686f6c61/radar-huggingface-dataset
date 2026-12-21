# pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4 es un drafter de decodificacion especulativa DFlash-2 cuantizado con FITQ 1.0, derivado del modelo base `meta-models/Muse-Glimmer-1.5-30B-assistant` y publicado por el usuario `pora1245`. No es un modelo generativo completo, sino un componente auxiliar que propone tokens candidatos que el modelo principal verifica de forma greedy y exacta, acelerando la inferencia sin alterar la salida resultante.

El artefacto ocupa 1.496.082.624 bytes (1,496 GB / 1,393 GiB) en disco y contiene 81 tensores fuente con 724.608 escalas FP16 finitas. Su configuracion se describe como `FITQ 1.0 (drafter)` con `TP=1`, sin matmuls 2D en BF16 y sin dependencia de `cuBLASLt`, y esta pensada para convivir en VRAM con el modelo verificado `t3` (9,424 GiB) en GPUs de 12 GB o superiores.

La relevancia actual reside en que demuestra una via de aceleracion con huella minima: el motor HDLab Lightning ocupa 61,4 MiB en disco frente a los 6-8 GB tipicos de un stack PyTorch/vLLM, y el overhead GPU no asociado a pesos ni KV es de 78-205 MiB de arena `F`. El autor recomienda, no obstante, la variante `t2-ldlq` (0,798 GiB) para GPUs de 12 y 16 GB, y reserva esta `t4` para entornos con VRAM abundante (24 GB o mas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash-2 (5 capas + `fc`, 36 tensores empaquetados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el drafter; el modelo base asociado se referencia como `Muse-Glimmer-1.5-30B-assistant` |
| Tipos de cuantizacion | FITQ 1.0 (`packed:t4`, `plain8`, `exact:BF16` para normas y sesgos) |
| Idiomas soportados | no disponibles (se menciona chat interactivo en coreano y razonamiento en las mediciones) |
| Licencia | Apache-2.0 |
| Formato de pesos | `drafter.fitq` (FITQ 1.0), con `drafter.fitq.sha256` para verificacion |

Datos adicionales del artefacto:

| Campo | Valor |
|---|---|
| Tamano en disco | 1.496.082.624 bytes (1,496 GB / 1,393 GiB) |
| Pesos activos en GPU | 1.426,8 MiB (1,393 GiB) |
| Desglose de pesos | `packed:t4` 1.219,3 MiB (5L + `fc`, 36 tensores), `plain8` 206,7 MiB (13 tensores, `rot=(1,1)`), `exact:BF16` 0,7 MiB (32 normas/sesgos) |
| Tensores / escalas | 81 fuente / 117 payloads verificados / 724.608 escalas FP16 finitas |
| Tipos de almacenamiento | `exact:32`, `packed:36 (t4)`, `plain8:13`, `signs:36` |
| SHA-256 | `67df2b7552c681ba6f85c99d345ed8c1f03b63ed6f3f4f3a0a3babc5d9f7ff7c` |
| `weights_sha256` | `a4169939342e9dae318ee4f2c6254eefdb6e6d305a23f8dc19a3e5cc15481989` |
| Verificacion | `fitq verify PASS` (`TP=1`) |
| Emparejamiento con el base | `muse_glimmer` (`config_sha256=31b40c168a3f00c9`, generico) |

## Arquitectura y entrenamiento

El drafter DFlash-2 es un modelo auxiliar de decodificacion especulativa que propone secuencias de tokens candidatos para que el modelo principal las valide con verificacion greedy exacta por coincidencia de token-ID. La arquitectura interna consta de 5 capas mas una proyeccion `fc`, con 36 tensores empaquetados en formato `packed:t4` y 13 tensores en `plain8` con rotacion `(1,1)`. Los 32 tensores restantes (normas y sesgos) se conservan en `exact:BF16`.

La cuantizacion FITQ 1.0 aplica un esquema de almacenamiento mixto (`exact`, `packed:t4`, `plain8` y `signs`) con 724.608 escalas FP16. El autor publica metricas de calidad de los tensores auxiliares `plain8` frente a la linea base BF16: los codebooks `predecessor_codebook` y `successor_codebook` (forma `[202048, 256]`) alcanzan SQNR de 41,73 y 38,53 dB con coseno 0,999966 y 0,999930 respectivamente; los 10 tensores `conv.kernel_projection.weight` (`[1664, 6656]`) quedan en 38,24-39,56 dB; y `hidden_projection.weight` (`[256, 6656]`) en 36,62 dB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El diseno destaca por eliminar por completo las matmuls 2D en BF16 y la dependencia de `cuBLASLt`, lo que permite un runtime minimo basado solo en `libcudart` y `libcublasLt`.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos verificados de forma greedy exacta, con tasas de aceptacion medidas de 6,875 / 6,412 / 6,269 / 6,000 tokens por paso en regimen greedy sintetico.
- Aceleracion de inferencia: rendimiento medido de hasta 466,05 tok/s con `C=4` en una RTX 5080 16 GB y 195,67 tok/s con `C=3` en una RTX 3060 12 GB.
- Compatibilidad con el modelo base `Muse-Glimmer-1.5-30B-assistant`, al que acompana como drafter.
- Integracion con el motor HDLab Lightning mediante las variables de entorno `HDLAB_GLIMMER_HOST_EMBED=1` y `HDLAB_GLIMMER_GRAPH=1`.
- Soporte de cuantizacion de KV en `RhtInt8Kv`.
- Chat interactivo con temperatura mayor que cero, con tasas de aceptacion observadas de 1,18-1,37 tok/step (~18-23%).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Servicio de chat en produccion con latencia reducida: el drafter se acopla al modelo `t3` y verifica candidatos de forma greedy exacta, de modo que la salida es identica a la del modelo sin especulacion pero con hasta 5,47x de aceleracion en una RTX 3060 12 GB (`C=1`, 159,89 tok/s).
- Despliegue en GPUs de gama media con VRAM ajustada: en una RTX 5080 16 GB el drafter alcanza 466,05 tok/s con `C=4` y 423,32 tok/s con `C=2`, adecuado para servir peticiones concurrentes en un unico nodo.
- Inferencia en entornos sin stack PyTorch: al no depender de `cuBLASLt` ni de frameworks ML externos (0 componentes frente a Python, PyTorch, Triton, cuDNN y NCCL), encaja en imagenes de contenedor pequenas de 61,4 MiB.
- Investigacion sobre decodificacion especulativa: el repositorio publica tablas comparativas entre `t2`, `t2-ldlq` y `t4` con `mean_acc` y tok/s por configuracion `C`, utiles para reproducir experimentos de aceptacion y profundidad de draft.
- Evaluacion de cuantizacion FITQ: las metricas SQNR, coseno y relRMSE de los grupos auxiliares permiten auditar la perdida de calidad de la cuantizacion frente a BF16 en cada tensor.
- Verificacion de integridad en pipelines de despliegue: el artefacto incluye `drafter.fitq.sha256` y el comando `fitq verify PASS` para validar los pesos antes de cargarlos en produccion.
- Prototipado de asistentes multilingues con razonamiento: las mediciones en chat interactivo en coreano y razonamiento muestran el comportamiento real con temperatura mayor que cero, aunque con aceptacion inferior a la de los benchmarks greedy.

## Benchmarks y rendimiento

Calidad de los tensores auxiliares `plain8` frente a BF16:

| Grupo de tensores | Cantidad | Forma | SQNR (dB) | Coseno | relRMSE |
|---|---:|---|---:|---:|---:|
| `predecessor_codebook` | 1 | `[202048, 256]` | 41,73 | 0,999966 | 0,00819 |
| `successor_codebook` | 1 | `[202048, 256]` | 38,53 | 0,999930 | 0,01185 |
| `conv.kernel_projection.weight` | 10 | `[1664, 6656]` | 38,24-39,56 | 0,999925-0,999945 | 0,01052-0,01225 |
| `hidden_projection.weight` | 1 | `[256, 6656]` | 36,62 | 0,999891 | 0,01475 |

Comparativa de aceptacion en RTX 3060 12 GB (`t3`, `RhtInt8Kv`, `HDLAB_GLIMMER_HOST_EMBED=1`, `HDLAB_GLIMMER_GRAPH=1`, profundidad de draft 15, greedy 64 tokens/usuario, `post_seal_alloc_calls = 0`):

| Drafter | Tamano | Tokens KV (12 GB) | `C=1` tok/s (`mean_acc`) | `C=2` tok/s (`mean_acc`) | `C=3` tok/s (`mean_acc`) | `C=4` tok/s (`mean_acc`) |
|---|---:|---:|---:|---:|---:|---:|
| `t2-ldlq` (recomendado) | 0,798 GiB | 107.776 | 166,70 (6,875) | 222,68 (6,412) | 228,90 (6,269) | 267,63 (6,000) |
| `t2` (sin LDLQ, ref) | 0,798 GiB | 100.416 | 122,30 (5,300) | 157,85 (5,000) | 170,46 (4,906) | 199,82 (4,727) |
| `t4` (este repo) | 1,393 GiB | 13.952 (`C=1`) / 2.368 (`C=3`) | 159,89 (6,875) | 193,03 (6,412) | 195,67 (6,269) | OOM (rechazado) |

Rendimiento medido emparejado con `t3` en verificacion greedy sin perdida (profundidad de draft 15, 64 tokens generados por usuario):

| GPU / SO | `C=1` | `C=2` | `C=3` | `C=4` | `C=8` | `C=12` |
|---|---|---|---|---|---|---|
| RTX 3060 12 GB (Linux, `sm_86`) | 159,89 (5,47x, `mean_acc=6,875`) | 193,03 (96,52/u) | 195,67 (65,22/u, 192/192, maximo en 12 GB) | — | — | — |
| RTX 5080 16 GB (WSL2, `sm_120`) | 288,93 (`mean_acc=6,875`) | 423,32 (211,66/u) | — | 466,05 (116,51/u) | 382,49 (47,81/u) | 348,21 (29,02/u, 768/768) |

En chat interactivo en vivo (coreano y razonamiento, `temperature > 0`), el `ema_accept` observado es de 1,18-1,37 tok/step para `t4` y de 2,17-3,25 tok/step para `t3` (~18-23% de aceptacion), por debajo de los benchmarks greedy sinteticos (6,0-6,9 tok/step).

## Requisitos de hardware

- VRAM estimada para inferencia: pesos activos de 1.426,8 MiB (1,393 GiB) para el drafter; el autor indica co-localizacion con `t3` (9,424 GiB) en 12 GB de VRAM.
- Overhead GPU no asociado a pesos ni KV: 78-205 MiB de arena `F` (~200-350 MiB incluyendo contexto CUDA, con `post_seal_calls = 0`).
- GPU recomendadas para esta variante `t4`: 24 GB o superiores, segun la indicacion del autor de usar `t4` cuando la VRAM es abundante.
- GPUs verificadas en las mediciones: RTX 3060 12 GB (Linux, `sm_86`) y RTX 5080 16 GB (WSL2, `sm_120`).
- GPUs de 12 y 16 GB: el autor recomienda la variante `t2-ldlq` (0,798 GiB, 107.776 tokens KV y `C=4` sin perdida en RTX 3060 12 GB).
- Despliegue: motor HDLab Lightning (`TP=1`), con `HDLAB_GLIMMER_HOST_EMBED=1` y `HDLAB_GLIMMER_GRAPH=1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Instalacion: 61,4 MiB en disco frente a ~6-8 GB de un stack PyTorch/vLLM tipico (~99% menos), sin frameworks ML externos.
- Latencia y throughput: 159,89 tok/s (`C=1`) y 195,67 tok/s (`C=3`) en RTX 3060 12 GB; 288,93 tok/s (`C=1`), 423,32 tok/s (`C=2`) y 466,05 tok/s (`C=4`) en RTX 5080 16 GB.

## Comparativa con modelos similares

| Drafter | Tamano | Tokens KV en 12 GB | `C=1` tok/s | `C=3` tok/s | `C=4` tok/s | Licencia |
|---|---:|---:|---:|---:|---:|---|
| `t4` (este repo) | 1,393 GiB | 13.952 / 2.368 | 159,89 | 195,67 | OOM | Apache-2.0 |
| `t2-ldlq` | 0,798 GiB | 107.776 | 166,70 | 228,90 | 267,63 | no disponible en la informacion |
| `t2` (sin LDLQ) | 0,798 GiB | 100.416 | 122,30 | 170,46 | 199,82 | no disponible en la informacion |

No se dispone de comparativas con drafters de otros proyectos en la informacion proporcionada.

## Limitaciones y advertencias

- El drafter `t4` provoca OOM en `C=4` sobre RTX 3060 12 GB y reduce drasticamente los tokens KV disponibles (13.952 en `C=1` y 2.368 en `C=3`, frente a 107.776 de `t2-ldlq`), por lo que no es adecuado para contextos largos en GPUs de 12 GB.
- Para GPUs de 12 y 16 GB el autor recomienda explicitamente `t2-ldlq`; usar `t4` en esos entornos penaliza el contexto y el rendimiento.
- La aceptacion en chat interactivo con `temperature > 0` cae a 1,18-1,37 tok/step (~18-23%), muy por debajo de los 6,0-6,9 tok/step de los benchmarks greedy sinteticos.
- La verificacion actual comprueba coincidencia exacta de token-ID en lugar de rechazo-resampleo probabilistico, lo que limita la aceleracion en generacion no greedy.
- No es un modelo autonomo: requiere el modelo base `Muse-Glimmer-1.5-30B-assistant` y su runtime compatible; no genera texto por si mismo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del drafter; estas propiedades dependen del modelo base.
- La licencia Apache-2.0 cubre el drafter original y el motor HDLab Lightning, pero existe una politica de uso adicional en `USAGE_POLICY.md` de la release upstream que debe revisarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de terceros mas alla de la verificacion `fitq verify PASS` del propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante recomendada para 12/16 GB (`t2`): https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Motor de inferencia HDLab Lightning: https://github.com/pora1245/hdlab-lightning
- Politica de uso: `USAGE_POLICY.md` en el repositorio de la release upstream
