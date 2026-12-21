# pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2 es un drafter cuantizado para decodificacion especulativa, no un modelo de lenguaje completo. Lo publica el usuario pora1245 en Hugging Face y se deriva del modelo base `meta-models/Muse-Glimmer-1.5-30B-assistant` (Apache-2.0), especializado en generar borradores de tokens que luego verifica el modelo principal. Su proposito es acelerar la inferencia del modelo de 30B en GPUs de consumo de 12 GB y 16 GB sin perder la tasa de aceptacion de variantes mas grandes.

La pieza clave es la cuantizacion FITQ 1.0 en formato `t2` con calibracion LDLQ, que reduce el artefacto a 857.106.816 bytes (0,798 GiB), un 43 % menos que la variante `t4` (1,393 GiB). Segun la model card, mantiene exactamente la misma tasa de aceptacion greedy que `t4` (6,875 / 6,412 / 6,269 / 6,000 tokens por paso para C=1..4) y libera VRAM suficiente para alojar hasta 107.776 tokens de KV cache junto al drafter `t3` en una RTX 3060 de 12 GB.

El modelo esta pensado para ejecutarse con el motor HDLab Lightning (Apache-2.0), un runtime minimo de 61,4 MiB que evita el stack PyTorch/vLLM. Es relevante ahora porque demuestra que la decodificacion especulativa de un modelo de 30B puede caber en GPUs consumer con un overhead de runtime muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash-2 (formato FITQ 1.0, TP=1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limitada por la KV cache disponible: hasta 107.776 tokens en 12 GB con `t3`) |
| Tipos de cuantizacion | FITQ 1.0 `t2` trellis con calibracion LDLQ y tensores auxiliares 2D `plain8` sin rotar |
| Idiomas soportados | no disponible (la model card menciona pruebas con chat en coreano e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | `drafter.fitq` (formato propietario FITQ 1.0), 857.106.816 bytes / 0,798 GiB |

## Arquitectura y entrenamiento

El artefacto es un drafter DFlash-2 cuantizado con FITQ 1.0 en configuracion `t2` (trellis de 2 bits) y calibracion LDLQ. Los tensores auxiliares 2D se almacenan en `plain8` sin rotar, de modo que la ejecucion no requiere ninguna matmul 2D en BF16 ni llamadas a cuBLASLt. El drafter se empareja con el modelo base `muse_glimmer` (`config_sha256=31b40c168a3f00c9`, generico) y se ejecuta con profundidad de borrador 15 y verificacion greedy sin perdidas.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la calibracion LDLQ: sin ella, el `t2` plano pierde entre 1,3 y 1,6 tokens aceptados por paso en C=1..4; con LDLQ, el `t2-ldlq` iguala la aceptacion del `t4` (6,875 / 6,412 / 6,269 / 6,000 tokens/step, equivalentes a 7,875 / 7,412 / 7,269 / 7,000 tokens totales por paso) con verificacion 100 % sin perdidas (64/64, 128/128, 192/192, 256/256).

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre el modelo base Muse-Glimmer-1.5-30B-assistant.
- Verificacion greedy sin perdidas: la aceptacion se comprueba por coincidencia exacta de token-ID.
- Soporte de profundidad de borrador configurable (medido con draft depth 15).
- Compatibilidad con KV cache cuantizada `RhtInt8Kv` y con el motor HDLab Lightning (`HDLAB_GLIMMER_HOST_EMBED=1`, `HDLAB_GLIMMER_GRAPH=1`).
- Mapeo de codebooks en RAM del host (`host_codebooks=1`, 100,20 MiB) para liberar VRAM.
- No es un modelo de chat ni de generacion autonoma: no se le atribuyen capacidades de razonamiento, codigo, matematicas, vision, tool calling ni agentes por si mismo.
- Capacidades multilingues: no disponibles como caracteristica del drafter; la model card solo menciona chat interactivo en coreano e ingles durante las pruebas.

## Casos de uso

- Aceleracion de inferencia de Muse-Glimmer-1.5-30B en RTX 3060 de 12 GB: el drafter ocupa 0,798 GiB y permite co-alojar `t3` (9,424 GiB) con hasta 107.776 tokens de KV cache, logrando 166,70 tok/s en C=1 y 267,63 tok/s en C=4.
- Despliegue en GPUs de 16 GB: el tamano reducido frente a `t4` deja margen para contextos largos y mayor concurrencia sin OOM.
- Servidores de chat interactivo con verificacion greedy: util para escenarios donde se exige salida determinista y sin perdidas (64/64, 128/128, 192/192, 256/256 tokens verificados).
- Pipelines de inferencia de bajo overhead: al ejecutarse con HDLab Lightning (61,4 MiB de instalacion, sin PyTorch ni vLLM), encaja en entornos con restricciones de disco y memoria.
- Evaluacion de tecnicas de cuantizacion trellis con calibracion LDLQ: sirve como referencia reproducible para comparar `t2-ldlq`, `t2` plano y `t4`.
- Prototipado de decodificacion especulativa en investigacion: permite medir tasas de aceptacion y throughput con distintas profundidades de borrador (C=1..4) en hardware consumer.
- Integracion en entornos edge o embebidos con GPU: el runtime minimo (solo `libcudart` y `libcublasLt`) facilita el empaquetado en contenedores pequenos.

## Benchmarks y rendimiento

Datos medidos en RTX 3060 12 GB con `t3`, `RhtInt8Kv`, `HDLAB_GLIMMER_HOST_EMBED=1`, `HDLAB_GLIMMER_GRAPH=1`, `post_seal_alloc_calls = 0`, greedy 64 tokens/usuario y draft depth 15:

| Drafter | Tamano | KV tokens (12 GB) | C=1 tok/s (mean_acc) | C=2 tok/s (mean_acc) | C=3 tok/s (mean_acc) | C=4 tok/s (mean_acc) |
|---|---:|---:|---:|---:|---:|---:|
| `t2-ldlq` (este repo) | 0,798 GiB | 107.776 | 166,70 (6,875) | 222,68 (6,412) | 228,90 (6,269) | 267,63 (6,000) |
| `t2` sin LDLQ (ref) | 0,798 GiB | 100.416 | 122,30 (5,300) | 157,85 (5,000) | 170,46 (4,906) | 199,82 (4,727) |
| `t4` | 1,393 GiB | 13.952 (C=1) / 2.368 (C=3) | 159,89 (6,875) | 193,03 (6,412) | 195,67 (6,269) | OOM (rechazado) |

En la ruta base (`F = 290,00 MiB`, `KV = 100.416 tok`), la aceptacion es identica con 152,72 / 198,36 / 200,84 / 235,99 tok/s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el drafter ocupa 0,798 GiB; junto a `t3` (9,424 GiB) cabe en una GPU de 12 GB con 107.776 tokens de KV cache.
- GPU recomendadas: RTX 3060 de 12 GB (medida de referencia), GPUs de 16 GB; no se especifican A100 ni H100.
- Cabe en GPU consumer: si, en RTX 3060 12 GB y superiores.
- Opciones de despliegue: exclusivamente HDLab Lightning (runtime de 61,4 MiB, solo `libcudart` y `libcublasLt`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 166,70 tok/s en C=1 hasta 267,63 tok/s en C=4 en RTX 3060 12 GB con `t3` y verificacion greedy.
- Overhead de runtime: 78-205 MiB de arena `F` (aproximadamente 200-350 MiB incluyendo contexto CUDA), frente a 1,0-4,0 GiB de un stack PyTorch/vLLM tipico.

## Comparativa con modelos similares

| Modelo | Tamano | KV tokens (12 GB) | C=1 tok/s (mean_acc) | C=4 tok/s (mean_acc) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `t2-ldlq` (este repo) | 0,798 GiB | 107.776 | 166,70 (6,875) | 267,63 (6,000) | Apache-2.0 | Hugging Face |
| `t2` sin LDLQ | 0,798 GiB | 100.416 | 122,30 (5,300) | 199,82 (4,727) | no disponible | referencia en la model card |
| `t4` | 1,393 GiB | 13.952 (C=1) / 2.368 (C=3) | 159,89 (6,875) | OOM (rechazado) | no disponible | Hugging Face (`hadeok/...`) |

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: solo genera borradores para decodificacion especulativa y depende del modelo base Muse-Glimmer-1.5-30B-assistant y del motor HDLab Lightning.
- En chat interactivo real (temperatura > 0, coreano y razonamiento), la aceptacion es inferior a la de los benchmarks greedy sinteticos porque la verificacion comprueba coincidencia exacta de token-ID en lugar de rechazo-remuestreo probabilistico.
- La cuantizacion `t2` sin calibracion LDLQ pierde entre 1,3 y 1,6 tokens aceptados por paso; es imprescindible usar la variante `t2-ldlq`.
- La licencia Apache-2.0 se hereda del modelo base y del motor, pero existe un `USAGE_POLICY.md` adicional en el repositorio que debe revisarse antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.
- No se dispone de datos sobre sesgos, composicion del dataset de entrenamiento ni rendimiento multilingue fuera del coreano e ingles.
- El formato `drafter.fitq` es propietario y no es compatible con formatos estandar como safetensors o GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante `t4`: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4
- Variante `t3`: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-FITQ-t3
- Motor de inferencia HDLab Lightning: https://github.com/pora1245/hdlab-lightning
- Politica de uso: USAGE_POLICY.md (en el repositorio de Hugging Face)
