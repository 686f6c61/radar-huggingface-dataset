# onemunanoyo/Qwen4-35B-A3B-Huihui-Abliterated-MelC

## Resumen

Qwen4-35B-A3B-Huihui-Abliterated-MelC es un pack de pesos derivado de Qwen/Qwen4-35B-A3B (un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos) que combina la cuantizacion y el formato de ejecucion del pack Melc-L de Sync-Strata con las modificaciones de pesos en BF16 del modelo abliterado de huihui-ai. Lo publica el usuario onemunanoyo en Hugging Face el 12 de diciembre de 2026 y lo actualiza el 31 de diciembre del mismo ano. No es un conjunto de variantes GGUF independientes: es un unico pack multifichero que mezcla ficheros `.bin` propietarios de MelC con componentes GGUF.

El problema que resuelve es disponer de una version "abliterada" (con los mecanismos de rechazo suprimidos mediante edicion de pesos) del modelo Qwen4-35B-A3B dentro del ecosistema de inferencia Sync-Strata/Melc, con un consumo de disco de unos 28,8 GB (26,84 GiB). La edicion afecta a las capas 3-31 (ambas inclusive, indexacion desde cero): proyecciones de salida de atencion o SSM, proyecciones down de expertos compartidos y proyecciones down de 7.424 expertos enrutados. El resto de pesos, escalas de cuantizacion, PLE, MTP, tokenizador y proyector de vision se mantienen intactos respecto al pack original.

Su relevancia es acotada: esta pensado para ejecutarse con el motor Sync-Strata 0.2.0 sobre CUDA 13 en modo `q4_lite`, y no como un modelo generalista que funcione en llama.cpp u Ollama. Con 1.551 descargas y 0 likes en el momento de redactar la ficha, su adopcion es marginal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (base Qwen/Qwen4-35B-A3B), con componentes de atencion/SSM, expertos enrutados, MTP (multi-token prediction) y proyector de vision |
| Parametros totales | 35.000 millones (nombre del modelo); los metadatos del Hub sobre los tensores efectivamente almacenados en este pack indican 2.825.352.320 parametros en los ficheros publicados |
| Parametros activos | 3.000 millones (segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q4_lite` (motor Sync-Strata 0.2.0); el shard PLE es `UD-Q4_K_XL` en GGUF; pesos BF16 editados en origen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack MelC (`.bin` propietarios) + GGUF (`Melc-L-trunk40.gguf`, shard PLE, `mmproj` BF16, MTP en `.bin`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. El pack anade y conserva componentes propios del ecosistema Sync-Strata/Melc: un "Trunk" (`Melc-L-trunk40.gguf`, 2,57 GB), un bloque de expertos enrutados (`experts.v2.bin`, 12,08 GB), pesos densos (`dense.bin`, 0,81 GB), un shard PLE cuantizado en `UD-Q4_K_XL` (11,52 GB), un proyector de vision `mmproj` en BF16 (0,90 GB) y pesos MTP para decodificacion especulativa (experts, dense y vocabulario borrador, ~0,93 GB en conjunto).

La intervencion de este repositorio consiste en trasladar los cambios de pesos BF16 de huihui-ai/Huihui-Qwen4-35B-A3B-abliterated al Trunk y a los expertos. Segun la model card, los tensores editados son las proyecciones de salida de atencion o SSM, las proyecciones down de expertos compartidos y las down projections de 7.424 expertos enrutados, en las capas 3 a 31 inclusive (base 0). Las escalas de cuantizacion originales no se modifican. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; no consta proceso de entrenamiento nuevo en este repositorio, solo una transferencia de pesos.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (`pipeline_tag: text-generation`).
- Razonamiento y codigo heredados del modelo base Qwen4-35B-A3B (sin detalle en la model card).
- Entrada de imagen declarada por el proyector de vision incluido, aunque la model card indica explicitamente que la entrada de imagen no ha sido probada.
- Decodificacion especulativa mediante MTP (multi-token prediction) con pesos dedicados de expertos densos y vocabulario borrador.
- Ejecucion de mezcla de expertos con 7.424 expertos enrutados editados.
- Modulo PLE (probable capa de embedding/parameter-efficient de Sync-Strata) mantenido del pack original.
- Compatibilidad con endpoints compatibles (`endpoints_compatible` en los tags del Hub).
- Tool calling, uso de agentes, capacidades multilingues y modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con modelos abliterados en local: uso en laboratorio para comparar el comportamiento de rechazo frente al Qwen4-35B-A3B original, ejecutando el pack con Sync-Strata 0.2.0 en CUDA 13 y `q4_lite`.
- Investigacion sobre edicion de pesos en MoE: el repositorio conserva intactas las escalas de cuantizacion y permite auditar que tensorres concretos cambian (capas 3-31) frente al pack Melc-L original, lo que sirve para estudiar el efecto de la abliteracion sobre expertos enrutados.
- Despliegue de un asistente conversacional sin filtros en entornos de investigacion aislados, donde se acepte el riesgo asociado a un modelo abliterado.
- Generacion de texto largo con decodificacion especulativa MTP para reducir latencia en el motor Sync-Strata, aprovechando los pesos MTP incluidos.
- Base para evaluaciones comparativas propias: la model card remite a `EVALUATION.md` para tablas de evaluacion registradas, util como plantilla para replicar pruebas con el pack cuantizado.
- Actualizacion incremental de instalaciones existentes de Melc-L: los usuarios con el pack original pueden aplicar un parche de unos 489 MB en lugar de descargar los 28,8 GB completos, segun `USAGE.md`.
- Referencia de empaquetado: el repositorio incluye `MANIFEST.json` y `SHA256SUMS`, lo que permite verificar integridad en pipelines automatizados de descarga y validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un fichero `EVALUATION.md` con tablas completas y condiciones de evaluacion, pero los numeros no se han incluido en los datos proporcionados.

## Requisitos de hardware

- El repositorio ocupa unos 28,8 GB (26,84 GiB); la model card advierte de que ese tamano no equivale a requisitos de RAM ni de VRAM.
- Motor probado: Sync-Strata (Melc) 0.2.0 con CUDA 13 y modo `q4_lite`, para inferencia de texto.
- GPU recomendadas: no disponible. No se especifican ni A100, ni H100, ni RTX 4090 en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: unicamente Sync-Strata/Melc, con lanzadores `Start-Melc.sh` (Linux) y `Start-Melc.bat` (Windows) y `launch_melc.py`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI; el formato `.bin` de MelC y el Trunk no son independientes.
- AMD/ROCm: hay que instalar tanto el motor base como el de `q4_lite` para la GPU detectada por Sync-Strata; la inferencia en AMD no ha sido probada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Huihui-Abliterated-MelC | 35B totales / 3B activos | no disponible | MelC `.bin` + GGUF | Apache 2.0 | Pack editado y cuantizado en `q4_lite`; requiere Sync-Strata |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Modelo original del que derivan todos los demas |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | no disponible | no disponible | Fuente de los pesos BF16 abliterados transferidos |
| sync-strata/Melc-L | no disponible | no disponible | MelC `.bin` + GGUF | no disponible | Pack Melc-L original sin la edicion de capas 3-31 |

## Limitaciones y advertencias

- Modelo abliterado: se han suprimido los mecanismos de rechazo editando pesos en capas 3-31; es esperable mayor facilidad para generar contenido que el modelo base rechazaria. Conviene no desplegarlo en produccion orientada al publico sin capas de moderacion externas.
- La entrada de imagen esta declarada (proyector de vision BF16 incluido) pero la model card indica que no se ha probado; no debe asumirse funcionalidad multimodal fiable.
- El Trunk editado (`Melc-L-trunk40.gguf`) no puede ejecutarse de forma independiente: requiere el pack correspondiente de la misma revision. Mezclar ficheros de revisiones distintas puede romper la ejecucion.
- Las carpetas `melc-l-sb` y `melc-shared` deben mantenerse juntas y separadas de una instalacion oficial de Melc-L.
- La inferencia en AMD/ROCm no esta probada.
- Dependencia de un runtime concreto (Sync-Strata 0.2.0, CUDA 13, `q4_lite`); no hay compatibilidad documentada con otras pilas de inferencia.
- La model card no aporta datos de idiomas soportados, sesgos conocidos, riesgo de alucinacion ni longitud de contexto; la evaluacion existe en `EVALUATION.md` pero no esta en la informacion disponible.
- Aunque la licencia es Apache 2.0, la model card no detalla restricciones adicionales de uso comercial especificas para el pack abliterado.
- El numero de parametros de los metadatos del Hub (2.825.352.320) no coincide con los 35B del nombre: el pack esta cuantizado, por lo que el recuento de parametros almacenados es menor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Huihui-Abliterated-MelC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Melc-L original: https://huggingface.co/sync-strata/Melc-L/tree/65fb70169ffd86042db1c57ee135f94460e6c072
- Componentes compartidos (Trunk y PLE): https://huggingface.co/hiru2005/Melc-shared/tree/604e3ee5967b35631fde6b07164d0fa5172514db
- GGUF de Unsloth (origen de los shards PLE y del proyector de vision): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo abliterado de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Ficheros de referencia del repositorio: `SHA256SUMS`, `MANIFEST.json`, `EVALUATION.md`, `USAGE.md` (referenciados en la model card, no enlazados de forma directa).
