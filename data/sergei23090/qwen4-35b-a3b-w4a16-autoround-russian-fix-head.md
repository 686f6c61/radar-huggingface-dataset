# sergei23090/Qwen4-35B-A3B-W4A16-AutoRound-Russian-Fix-Head

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound-Russian-Fix-Head es una cuantizacion comunitaria del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario sergei23090. Parte del checkpoint ya cuantizado de Intel (intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound) y sustituye un unico tensor, `lm_head.weight`, por una cabeza BF16 que incorpora el arreglo CJK de voves y un LoRA rank-1 de correccion para ruso (Russian-Fix) fusionado. El resto del checkpoint —expertos en int4, atencion, routers, MTP, torre de vision y tabla n-gram— es byte a byte el de Intel.

El modelo es un MoE de 35B parametros totales con aproximadamente 3B activos por token, disenado para inferencia en GPUs de 48 GB (las matrices de expertos en la tarjeta ocupan 24,87 GB con MTP y vision). La arquitectura combina Gated DeltaNet, atencion QSA con indexer, hyper-connections y una tabla n-gram BF16 de 20,48B parametros mantenida en RAM de host, orientada a decodificacion especulativa n-gram.

Su relevancia es doble: por un lado demuestra un flujo de cuantizacion W4A16 con AutoRound sobre 30.720 matrices de expertos sin perdida de calibracion en expertos raros; por otro, corrige dos problemas practicos del modelo base (deriva a caracteres CJK y calidad en ruso) mediante una sustitucion quirurgica de la cabeza y unos defaults de muestreo mas conservadores. Esta pensado para el fork HyperQwen de vLLM, aunque deberia funcionar en vLLM stock reciente con soporte Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido (Gated DeltaNet + atencion QSA con indexer + hyper-connections), con MTP drafter y torre de vision |
| Parametros totales | 35B (según denominacion del modelo; alcance no verificado por el autor de la ficha) |
| Parametros activos | ~3B (segun denominacion A3B) |
| Longitud de contexto | no disponible (la model card cita KV cache de 20 KiB/token en BF16 y 2,7 GB por 128k tokens, sin fijar maximo oficial) |
| Tipos de cuantizacion | W4A16 int4 group 128 simetrico, AutoRound (200 iteraciones sign-round, 128 x 2048 secuencias de calibracion) en expertos enrutados; resto en BF16 |
| Idiomas soportados | ru, en (CJK desactivado por diseno) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 14 archivos, 94.312 tensores |

## Arquitectura y entrenamiento

El backbone es un transformer MoE con 40 capas y 256 expertos por capa, tres proyecciones por experto (30.720 matrices en total), que en esta version llevan `weight_packed` int32 (ocho int4 por palabra), `weight_scale` F16 por grupo y `weight_shape`. No se usan zero points ni act-order. Los expertos se cuantizaron con AutoRound, una eleccion justificada por el autor: con 256 expertos cada uno ve aproximadamente el 3% de los tokens enrutados y un pase GPTQ basado en Hessiana tiende a caer en redondeo sin calibrar en los expertos raros. Todo lo demas —Gated DeltaNet, atencion QSA y su indexer, routers y gates de expertos compartidos, hyper-connections, proyecciones PLE, MTP drafter y torre de vision— permanece en BF16 bit-exacto respecto al modelo oficial.

La innovacion principal de esta ficha no esta en el entrenamiento sino en la sustitucion de la cabeza: `lm_head.weight` es BF16 `[248320, 2048]` con SHA-256 `f34f1543...c91c7c`, tomada de la variante Ungarbled-RU-EN-FP8 del mismo autor. Incorpora el arreglo CJK de voves y un LoRA rank-1 Russian-Fix fusionado como `W += scale·(B @ A)` con `scale = alpha/rank = 1`, acumulacion F32 y redondeo BF16 (RNE). La tabla n-gram es la oficial BF16: 128 shards de `[1250028, 128]`, 20,48B parametros, verificada por hash contra los shards 0 y 63 de Qwen/Qwen4-35B-A3B. El autor no reporta entrenamiento adicional mas alla de la fusion del LoRA; tampoco se documenta RLHF o DPO especifico para este checkpoint.

## Capacidades

- Generacion de texto en ruso e ingles con cabeza corregida para evitar deriva a caracteres CJK.
- Razonamiento multi-paso y matemáticas, heredado del modelo base (el autor cita GSM8K 92,95 en el informe de calidad de Intel).
- Generacion de codigo, con soporte de tool calling y function calling heredado de Qwen4 (no verificado en este checkpoint concreto).
- Capacidades de agente y razonamiento multi-paso gracias a la ventana de contexto larga y al MTP drafter.
- Vision: la torre de vision se mantiene en BF16 y esta incluida en los 24,87 GB de pesos en GPU.
- Decodificacion especulativa n-gram mediante tabla BF16 de 20,48B parametros en RAM de host.
- Multilingue limitado a ru/en; el autor indica explicitamente que el modelo no responde en chino, japones ni coreano.
- Modo thinking y etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en ruso: el modelo puede mantener conversaciones multi-turno con contexto largo (KV cache de 20 KiB/token, 2,7 GB por 128k tokens) y la cabeza Russian-Fix reduce la deriva a caracteres extranos, un fallo tipico del base en produccion.
- Generacion de codigo en pipelines CI/CD: el soporte de tool calling y el formato compressed-tensors W4A16 permiten desplegarlo en vLLM con `--moe-backend marlin`, integrable en revisiones automatizadas de PRs.
- Asistentes de documentacion tecnica bilingue ru/en: la tabla n-gram acelera la decodificacion en textos con alta repeticion de plantillas, habitual en manuales y FAQs.
- Procesamiento de documentos con vision: al conservar la torre de vision en BF16, puede extraer informacion de imagenes y PDFs escaneados en flujos de digitalizacion.
- Razonamiento matematico asistido: GSM8K 92,95 segun el informe de Intel citado, adecuado para tutoria o validacion de calculos en entornos educativos.
- Despliegue en una unica GPU de 48 GB: los 24,87 GB de pesos con MTP y vision dejan mas de 20 GB para contexto, lo que permite servir un agente con historial largo en una sola tarjeta profesional.
- Traduccion ru-en con control de longitud: los defaults de muestreo conservadores (temperature 0.7, top_p 0.8, top_k 20) reducen la generacion de caracteres sueltos en textos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de este checkpoint en la informacion disponible. El autor cita el informe de calidad de Intel para el modelo base: MMLU 82,02 frente a 81,85 en BF16, y GSM8K 92,95 (el dato de comparacion BF16 queda truncado en la model card). No se aportan mediciones sobre esta variante int4 con cabeza Russian-Fix; el propio autor advierte que la cabeza se midio sobre los cuerpos FP8 y NVFP4, no sobre este int4.

| Benchmark | Este checkpoint | Base Intel (citado) |
|---|---|---|
| MMLU | no disponible | 82,02 (vs 81,85 BF16) |
| GSM8K | no disponible | 92,95 (comparativa BF16 truncada) |

## Requisitos de hardware

- VRAM para pesos en GPU: 24,87 GB con MTP y vision; 22,26 GB en modo solo texto sin el drafter MTP.
- RAM de host: aproximadamente 38 GiB para la tabla n-gram, con opcion `LOW_RAM=1` para leerla desde disco.
- KV cache: 20 KiB por token en BF16 (2,7 GB por 128k tokens); estado GDN de unos 30 MiB por secuencia.
- GPU recomendadas: tarjetas de 48 GB (A6000, L40S, RTX 6000 Ada) para servir con contexto amplio; A100/H100 si se necesita mayor throughput o batch.
- Cabe en consumer GPU: no en 24 GB por los 24,87 GB de pesos; en 48 GB si, con mas de 20 GB libres para contexto.
- Despliegue: fork HyperQwen (objetivo principal) y vLLM stock >= 0.35 con PR #71659 (Marlin/Cutlass W4A16); SGLang via PR #55220 (no probado por el autor).
- Ajustes de HyperQwen recomendados en primer arranque: `HQ_EMBED_HOST=0`, `HQ_LM_SCREEN=0`, `HQ_HC_INT8=0`; las rutas int8 y NVFP4 no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (sergei23090) | 35B totales / ~3B activos | no disponible | W4A16 AutoRound + BF16 | apache-2.0 | Hugging Face, 0 descargas |
| intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 35B / ~3B | no disponible | W4A16 AutoRound | apache-2.0 | Hugging Face (base de este) |
| sergei23090/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8 | 35B / ~3B | no disponible | FP8 | apache-2.0 | Hugging Face |
| sergei23090/Qwen4-35B-A3B-NVFP4-Russian-Fix-BF16ngram | 35B / ~3B | no disponible | NVFP4 | apache-2.0 | Hugging Face |

La diferencia frente al checkpoint de Intel es exclusivamente la cabeza y el `generation_config.json`; frente a las variantes FP8 y NVFP4 del mismo autor, este checkpoint ofrece menor huella de VRAM (24,87 GB) a costa de no haber sido validado en inferencia real por el autor.

## Limitaciones y advertencias

- El autor declara explicitamente que no ha ejecutado el modelo ni realizado benchmarks sobre este checkpoint; solo verifico integridad byte a byte (SHA-256 de la cabeza, tamanos de archivo, indice de 94.312 tensores, conjunto int4 de 30.720 matrices, 1.503 modulos ignorados en alta precision y tres shards n-gram contra la tabla oficial).
- La cabeza Russian-Fix se midio sobre los cuerpos FP8 y NVFP4, no sobre este int4; el comportamiento en ruso puede diferir.
- El modelo no responde en chino, japones ni coreano por diseno (filas CJK desactivadas en la cabeza); no apto para aplicaciones multilingues fuera de ru/en.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de factualidad especificas.
- Los defaults de muestreo son deliberadamente conservadores (temperature 0.7, top_p 0.8, top_k 20, presence_penalty 0); subirlos a 1.0/0.95 sin mantener top_k 20 reintroduce la deriva a caracteres CJK segun las pruebas del autor.
- El fork HyperQwen aplica parches que asumen su propio layout NVFP4/int8; es necesario desactivarlos en el primer arranque o el modelo no cargara correctamente.
- Requiere aproximadamente 38 GiB de RAM de host para la tabla n-gram, lo que puede ser un cuello de botella en servidores con poca memoria.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y la cadena de derivaciones (Intel, voves, LoRA Russian-Fix) deberian revisarse individualmente antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sergei23090/Qwen4-35B-A3B-W4A16-AutoRound-Russian-Fix-Head
- Modelo base en Hugging Face: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Variante Ungarbled-RU-EN-FP8: https://huggingface.co/sergei23090/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8
- LoRA Russian-Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Fork HyperQwen: https://github.com/syv-ai/HyperQwen
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio SGLang: https://github.com/sgl-project/sglang
