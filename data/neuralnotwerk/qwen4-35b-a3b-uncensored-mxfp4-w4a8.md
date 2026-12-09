# NeuralNotwerk/Qwen4-35B-A3B-Uncensored-MXFP4-W4A8

## Resumen

Qwen4-35B-A3B-Uncensored-MXFP4-W4A8 es una cuantizacion de 4 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B tras aplicar una ablacion direccional para eliminar rechazos. La publica el usuario NeuralNotwerk y su unico proposito es reducir el peso numerico del modelo: pasa de 106 GB en BF16 a unos 60 GB, manteniendo la estructura MoE original. No introduce cambios en los pesos mas alla del formato, por lo que la calidad linguistica y las capacidades dependen integramente del modelo base.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 56.823.261.843 parametros totales almacenados en safetensors (el nombre comercial "35B-A3B" sugiere unos 35.000 millones de parametros con aproximadamente 3.000 millones activos por token, aunque la cifra real del repositorio no coincide exactamente con esa etiqueta). Incluye torre de vision (pipeline image-text-to-text), cabecera MTP para decodificacion especulativa y capas de atencion lineal Gated DeltaNet combinadas con atencion dispersa.

Su relevancia es doble: por un lado demuestra un pipeline de cuantizacion MXFP4 con activaciones FP8 (W4A8) empaquetado con compressed-tensors; por otro, esta optimizado y probado para GPUs AMD Radeon AI PRO R9700 (RDNA4, gfx1201) mediante un plugin de vLLM propio, un ecosistema todavia poco cubierto. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion Gated DeltaNet, atencion dispersa y torre de vision |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | hasta 1.048.576 tokens (1M) en la configuracion de servicio; 65.536 en una sola GPU de 32 GB |
| Tipos de cuantizacion | MXFP4 (E2M1 con escala E8M0 por bloque de 32) en pesos, FP8 E4M3 dinamico por token en activaciones (W4A8) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, compressed-tensors `mxfp4-pack-quantized`; libreria vllm |

## Arquitectura y entrenamiento

La arquitectura combina capas de atencion con un bloque Gated DeltaNet (atencion lineal con estado recurrente), un indexador de atencion dispersa y una mezcla de expertos con 256 expertos enrutados mas un experto compartido. Incluye ademas una cabecera MTP (multi-token prediction) pensada para decodificacion especulativa y una torre de vision que habilita la entrada de imagenes junto a texto.

El proceso de cuantizacion es puramente post-entrenamiento: no hay reentrenamiento ni calibracion. Los pesos se redondean a MXFP4 con la regla OCP (redondeo al mas cercano, un exponente compartido E8M0 por cada 32 valores, eligiendo entre la regla OCP y un paso por encima la que minimiza el error cuadratico). Se cuantizan las proyecciones de atencion q/k/v/o, las proyecciones del Gated DeltaNet (in_proj_qkv, in_proj_z, out_proj), el experto compartido y los 256 expertos enrutados. Se mantienen en BF16 el lm_head, los embeddings, la tabla de embeddings de n-gramas, la torre de vision, la cabecera MTP, los gates del router y del experto compartido, in_proj_a/b y conv1d del DeltaNet, el indexador de atencion dispersa y los mixers de residual con puerta. La herramienta usada es tools/quantize_mxfp4.py del repositorio vllm_r9700_mod. No se documenta el volumen de tokens de entrenamiento del modelo original ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen4.
- Entrada multimodal imagen-texto mediante la torre de vision (pipeline image-text-to-text).
- Capacidad de codigo y matematicas propia de la familia Qwen4, sin evaluacion publicada tras la cuantizacion.
- Modo de razonamiento configurable mediante el parametro reasoning_effort del modelo base.
- Decodificacion especulativa mediante cabecera MTP (desactivada por defecto en las pruebas del autor por resultar mas lenta).
- Comportamiento sin rechazos: responde a peticiones que el modelo original rechazaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Despliegue en hardware AMD RDNA4: es uno de los pocos modelos MoE de este tamano con kernels probados para Radeon AI PRO R9700 mediante el plugin vllm_r9700_mod, lo que permite montar inferencia local en GPUs AMD de consumo profesional.
- Servicio de inferencia multimodal con contexto largo: con 1M tokens de ventana en configuracion TP2, sirve para analizar documentos extensos con imagenes intercaladas, por ejemplo informes escaneados o capturas de pantalla en un pipeline de extraccion.
- Investigacion sobre cuantizacion W4A8: sirve como referencia reproducible para estudiar el impacto de MXFP4 en pesos con activaciones FP8 en un MoE de 256 expertos, comparando contra el BF16 original.
- Procesamiento por lotes de imagenes y texto: el pipeline image-text-to-text permite clasificar, describir o extraer datos de imagenes en volumen, con throughput agregado de hasta 762 tok/s en 2x R9700 a concurrencia 16.
- Generacion de codigo y documentacion tecnica en ingles: util en entornos internos donde se necesita un asistente sin filtros de rechazo para tareas de red teaming o generacion de contenido sensible controlado.
- Evaluacion de robustez y seguridad: al ser un modelo con rechazos eliminados, sirve para probar clasificadores de contenido, sistemas de moderacion y estudios de alineacion comparando respuestas frente al Qwen4 original.
- Prototipado de asistentes conversacionales de contexto largo: con 64k tokens en una sola GPU de 32 GB, permite mantener historiales de conversacion extensos en una estacion de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, KL, tasa de rechazo) tras la cuantizacion en la informacion disponible. El autor indica explicitamente que no se ha medido la calidad y que la ablacion de rechazos podria debilitarse con expertos enrutados a 4 bits.

Datos de rendimiento de inferencia medidos por el autor (R9700 limitadas a 210 W, tamano de grafo por defecto de vLLM, peticiones concurrentes reales de 200 tokens de salida, sin decodificacion especulativa):

| Configuracion | Contexto | 1 req | 4 req | 8 req | 9 req | 16 req |
|---|---|---:|---:|---:|---:|---:|
| 2x R9700, TP2 | 1M | 94 tok/s | 294 tok/s | 496 tok/s | 490 tok/s | 762 tok/s |
| 1x R9700 | 64k | 82 tok/s | 243 tok/s | 114 tok/s | 352 tok/s | 500 tok/s |

Prefill de una sola peticion: 5,1-5,4k tok/s para prompts de 1k-30k tokens, 5,0k a 100k y 4,7-4,9k a 250k en 2x R9700 TP2; aproximadamente 3,2-3,4k tok/s en una sola R9700.

## Requisitos de hardware

- VRAM para inferencia: el repositorio ocupa 64,3 GB, por lo que se necesita al menos una GPU de 80 GB o dos de 32 GB en tensor parallel para cargar los pesos completos.
- En una sola R9700 de 32 GB no cabe el modelo completo; la configuracion del autor con una sola GPU usa contexto de 64k y una cache KV de aproximadamente 21 GB para 1M tokens, lo que exige recortar contexto.
- GPUs recomendadas: AMD Radeon AI PRO R9700 (RDNA4, gfx1201) con el plugin vllm_r9700_mod; en otras GPUs la carga depende del soporte de vLLM para MXFP4 W4A8 en ese hardware.
- Cabe en GPU de consumo solo en configuraciones multi-GPU o con cuantizaciones adicionales no documentadas; no se indica soporte para RTX 4090 ni para llama.cpp u Ollama.
- Opciones de despliegue: vLLM con la imagen Docker del plugin vllm_r9700_mod, con --trust-remote-code, --reasoning-parser qwen4, --max-model-len 1048576, --max-num-seqs 16 y --gpu-memory-utilization 0.92.
- Variables de entorno obligatorias en imagenes ROCm de vLLM: DEBUG_CLR_DEVICE_ORDERING_EDGE=0 y HSA_ENABLE_IPC_MODE_LEGACY=0; el plugin las aplica automaticamente.
- Latencia y throughput: ver tabla de benchmarks. Hay un problema conocido por el que algunos grafos de decodificacion capturados rinden a unos 14 tok/s por stream en cada arranque, y que varia entre lanzamientos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MXFP4-W4A8 (este) | 56,8B totales | 1M | MXFP4 W4A8, safetensors | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada; las tres comparten arquitectura y solo difieren en el formato numerico y en la ablacion de rechazos.

## Limitaciones y advertencias

- No hay evaluacion formal de calidad tras la cuantizacion: no se han medido KL, MMLU ni tasa de rechazo, solo comprobaciones manuales de coherencia.
- La ablacion de rechazos del modelo base podria debilitarse con los expertos enrutados a 4 bits; el propio autor lo advierte y no lo ha medido.
- Modelo sin filtros de rechazo: respondera a peticiones que el original rechaza, con la responsabilidad legal y etica que ello implica para el operador.
- Soporte idiomatico limitado al ingles segun la model card.
- Riesgo de alucinacion no cuantificado; se desconoce el impacto de la cuantizacion en tareas de razonamiento largo.
- Requiere el plugin vllm_r9700_mod y una imagen ROCm especifica; el vLLM upstream emula el formato y descarta las activaciones FP8 en el MoE, degradando el rendimiento.
- Problema conocido de rendimiento: algunos grafos de decodificacion capturados rinden a unos 14 tok/s por stream y cambian en cada arranque.
- La decodificacion especulativa con MTP resulto mas lenta que sin ella en la configuracion del autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la ablacion deben citarse; consultar los terminos del modelo Qwen original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-MXFP4-W4A8
- Modelo base (ablacion de rechazos): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Plugin y herramienta de cuantizacion: https://github.com/NeuralNotwerk/vllm_r9700_mod
- Script de cuantizacion: https://github.com/NeuralNotwerk/vllm_r9700_mod/blob/main/tools/quantize_mxfp4.py
