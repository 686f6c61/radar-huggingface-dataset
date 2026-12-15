# sergei23090/Qwen4-35B-A3B-NVFP4-Russian-Fix-BF16ngram

## Resumen

Este repositorio es una re-cuantizacion del modelo Qwen4-35B-A3B (variante MoE de Qwen4) realizada por el usuario sergei23090 a partir de `RadixArk/Qwen4-35B-A3B-NVFP4`, orientada a tarjetas graficas de consumo de 24 GB (SM86/SM89). Incorpora dos modificaciones respecto al checkpoint base: una cabeza `lm_head` en BF16 con el parche "Russian-Fix" (LoRA de rango 1 fusionada) y la tabla n-gram en BF16 en lugar de FP8, lo que anade unos 20,5 GB de uso de RAM de host.

El modelo esta pensado para ejecutarse en el fork de vLLM denominado HyperQwen, que aplica parches para SM86/SM89. Los expertos enrutados se mantienen en NVFP4 sin tocar, las capas densas pasan a int8 (ModelOpt `INT8_PB_WO`, grupo 128) y la embedding de tokens a NVFP4. El modelo soporta generacion de texto y vision (con `vision.safetensors`), y esta orientado a ruso e ingles; las filas CJK de la cabeza estan desactivadas.

Es relevante porque demuestra una via practica para llevar un MoE de 35B parametros totales a GPU de consumo mediante cuantizacion agresiva combinada con precision recuperada en los componentes criticos (cabeza y tabla n-gram), a costa de mayor consumo de RAM de host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer Qwen4 (`qwen4_moe`, `Qwen4MoeForConditionalGeneration`), con atencion lineal (GDN), expertos enrutados y modulo n-gram (`ple`) |
| Parametros totales | 35B (segun el nombre del modelo; el autor no indica recuento verificado) |
| Parametros activos | A3B (~3B activos, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, embedding, expertos MTP), INT8_PB_WO grupo 128 (lineales densas), BF16 (routers, gates de shared-expert, conv1d, hyper-connections, `lm_head`, tabla n-gram) |
| Idiomas soportados | Ruso e ingles (CJK desactivado en la cabeza) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards de modelo + `vision.safetensors` + `ple-ngram.safetensors`) |

Datos adicionales de tamano: repositorio de 64,01 GB; pesos residentes en GPU (sin tabla n-gram) 23,05 GB (21,47 GiB); tabla n-gram en RAM de host 40,96 GB; 127.610 tensores.

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 con atencion lineal (GDN) y un modulo de n-gram (`ple`) de gran tamano. La configuracion de cuantizacion incluye 272 capas `INT8_PB_WO` y 42 capas NVFP4 (las 40 capas de expertos, la embedding y los expertos MTP). `lm_head` y el modulo n-gram estan en la lista `ignore` de la configuracion de cuantizacion.

La cabeza `lm_head.weight` es BF16 de forma `[248320, 2048]`, no cuantizada, con SHA-256 `f34f1543ab842020d933352993b111a259e2897dd6ac293a21d2d07b29c91c7c`. Procede del checkpoint `Qwen4-35B-A3B-Ungarbled-RU-EN-FP8` (base voves con arreglo CJK) y se le fusiono una LoRA "Russian-Fix" de rango 1 mediante `W += scale·(B @ A)`, con `scale = alpha/rank = 1`, acumulacion en F32 y redondeo BF16 (RNE). Como consecuencia, las filas de la cabeza correspondientes a chino, japones y coreano estan bloqueadas.

La tabla n-gram son 128 tensores BF16 de forma `[1250028, 128]` almacenados en `ple-ngram.safetensors` (40,96 GB), identicos bit a bit a los del checkpoint oficial `Qwen/Qwen4-35B-A3B` (verificado en los shards 0 y 63). El checkpoint base de RadixArk la guardaba en FP8, con correlacion por fila de aproximadamente 0,87 respecto a la original BF16. Los expertos MTP estan en NVFP4 por experto, con gate y up compartiendo un `scale_2` por par fusionado. Los expertos enrutados son copia byte a byte de la release de RadixArk.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO. Tampoco se documentan innovaciones de decodificacion especulativa mas alla de la mencion a los expertos MTP (multi-token prediction).

## Capacidades

- Generacion de texto en ruso e ingles.
- Capacidades multimodales: incluye torre de vision (`vision.safetensors`, 0,89 GB, BF16, se activa con `VISION=1`).
- Razonamiento y generacion de codigo: no documentado de forma especifica en la informacion disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues limitadas a ru y en; CJK desactivado en la cabeza.
- Modulo n-gram (`ple`) para modelado de secuencias largas a nivel de tokens, en BF16.
- No se menciona un modo "thinking" ni etiquetas think en la informacion disponible.

## Casos de uso

- Inferencia en GPU de consumo de 24 GB: el modelo esta cuantizado para caber en tarjetas SM86/SM89 con 23,05 GB de pesos residentes en GPU, lo que permite ejecutar un MoE de 35B en una RTX 4090 o similar con el stack HyperQwen.
- Generacion de texto en ruso: la cabeza con el parche Russian-Fix corrige la calidad del ruso respecto al checkpoint base, por lo que es adecuado para tareas de redaccion, traduccion o chat en ruso.
- Procesamiento multimodal: con `VISION=1` y la torre de vision incluida, puede usarse para tareas de descripcion de imagenes o preguntas sobre imagenes en ruso e ingles.
- Investigacion sobre cuantizacion: sirve como caso de estudio de re-cuantizacion selectiva (NVFP4 en expertos, int8 en densas, BF16 en cabeza y tabla n-gram) y de su impacto en memoria y precision.
- Entornos con gran RAM de host: la tabla n-gram de 40,96 GB se mantiene en RAM de host, por lo que el despliegue requiere ~45 GB de RAM libre; adecuado para servidores con memoria abundante.
- Experimentacion con vLLM y el fork HyperQwen: util para validar rutas de carga de pesos cuantizados en SM86/SM89 y para comparar con el checkpoint oficial en BF16.
- Evaluacion de precision recuperada: permite comparar la calidad de la tabla n-gram BF16 frente a la version FP8 del checkpoint de RadixArk en tareas que dependan de modelado de secuencias largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecutaron mediciones de velocidad ni de calidad sobre esta build, y que el modelo nunca se ha arrancado en una GPU; la verificacion es a nivel de bytes (integridad del indice, dtype y forma de cada tensor, SHA-256 de la cabeza, tabla n-gram identica bit a bit a la oficial y passthrough byte a byte de los expertos enrutados).

## Requisitos de hardware

- VRAM: al menos 24 GB para los pesos residentes en GPU (23,05 GB, 21,47 GiB).
- RAM de host: aproximadamente 45 GB libres para la tabla n-gram BF16 (40,96 GB); el stack puede leerla de disco si la RAM es insuficiente.
- GPU recomendadas: tarjetas SM86/SM89 de 24 GB (por ejemplo, RTX 4090) con el stack HyperQwen; en Hopper/Blackwell se espera que vLLM stock cargue los pesos, aunque no se ha probado.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB SM86/SM89 con los parches de HyperQwen.
- Opciones de despliegue: vLLM (fork HyperQwen, Linux o WSL2, driver CUDA 13); vLLM stock no probado; SGLang no soportado (no implementa `INT8_PB_WO`).
- Latencia y throughput: no disponibles (no se han medido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sergei23090/Qwen4-35B-A3B-NVFP4-Russian-Fix-BF16ngram (este) | 35B totales / ~3B activos | no disponible | NVFP4 + INT8_PB_WO + BF16 en cabeza y n-gram | Apache-2.0 | Hugging Face, 39 descargas |
| syvai/Qwen4-35B-A3B-HyperQwen | 35B totales / ~3B activos | no disponible | NVFP4 + INT8_PB_WO; `lm_head` INT8, n-gram FP8, GDN int4 GPTQ, sin vision | no disponible en esta ficha | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / ~3B activos | no disponible | NVFP4; n-gram FP8 | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen4-35B-A3B (oficial) | 35B totales / ~3B activos | no disponible | BF16 (tabla n-gram BF16) | no disponible en esta ficha | Hugging Face |

Diferencias clave frente a `syvai/Qwen4-35B-A3B-HyperQwen`: este repositorio usa `lm_head` en BF16 con parche RU/CJK (frente a INT8_PB_WO), tabla n-gram en BF16 (frente a FP8), proyecciones GDN en int8 (frente a int4 GPTQ en sidecar) e incluye la torre de vision (frente a no incluirla).

## Limitaciones y advertencias

- No hay benchmarks ni mediciones de velocidad o calidad sobre esta build.
- El modelo nunca se ha arrancado en una GPU; la verificacion es solo a nivel de bytes.
- La carga de la tabla n-gram BF16 a traves de la ruta del stack no se ha ejercitado en hardware.
- Requiere el stack HyperQwen (fork de vLLM con parches para SM86/SM89) para funcionar en tarjetas de consumo; no es un reemplazo directo de la receta oficial de Qwen4.
- SGLang no esta soportado porque no implementa `INT8_PB_WO`.
- La carga con vLLM stock en Hopper/Blackwell no se ha probado.
- Consumo elevado de RAM de host (~45 GB) por la tabla n-gram en BF16.
- El modelo no responde en chino, japones ni coreano: las filas CJK de la cabeza estan bloqueadas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0, sin restricciones adicionales conocidas para uso comercial; conviene revisar los terminos del modelo base (RadixArk) y del modelo oficial de Qwen.
- El recuento de parametros del nombre (35B-A3B) no esta verificado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/sergei23090/Qwen4-35B-A3B-NVFP4-Russian-Fix-BF16ngram
- Modelo base (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo oficial Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork HyperQwen: https://github.com/syv-ai/HyperQwen
- Modelo HyperQwen de syvai: https://huggingface.co/syvai/Qwen4-35B-A3B-HyperQwen
- LoRA Russian-Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Modelo Ungarbled RU-EN FP8: https://huggingface.co/sergei23090/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8
