# StillDeadcode/qwen4-35b-a3b-iq8r-rtn

## Resumen

Qwen4-35B-A3B IQ8R es una cuantizacion int8 del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el usuario StillDeadcode en un contenedor `.rad` de 54,19 GiB para el motor de inferencia radiance (version 2.5.0 o superior), disenado especificamente para GPUs AMD RDNA4 bajo ROCm. Se trata de una cuantizacion data-free (RTN con busqueda de escala) en la que cada bloque de 128 elementos del eje K se rota mediante una transformada de Hadamard (FWHT-128) antes de cuantizar a int8, una tecnica que reduce el error de cuantizacion en pesos con valores atipicos. Sobre esa base se ha fusionado el drafter DFlash2 de RadixArk, un modelo de decodificacion especulativa por difusion de bloques, para acelerar la generacion.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (la nomenclatura A3B), capaz de procesar texto e imagenes (`image-text-to-text`) y con una ventana de contexto entrenada de hasta 1 millon de tokens, aunque la model card recomienda servir a 200.000-262.144 tokens. La relevancia de esta ficha radica en que es un ejemplo poco habitual de cuantizacion W8A8 optimizada para hardware AMD de consumo y estaciones de trabajo (RDNA4), un ecosistema tradicionalmente menos cubierto que el de NVIDIA.

La publicacion tiene cero descargas y tres likes en el momento de la consulta, lo que indica que es un artefacto experimental y muy reciente (creado en diciembre de 2026). No se han publicado datos de benchmarks ni resultados de evaluacion en la informacion disponible, por lo que las cifras de rendimiento del modelo base deben consultarse en su propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision; 256 expertos enrutados |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 262.144+ tokens (entrenado hasta 1M); la config de servicio recomienda 200.000 |
| Tipos de cuantizacion | int8 W8A8 (RTN con busqueda de escala, rotacion Hadamard FWHT-128); FP8 E4M3 para hiper-conexiones; bf16 para la torre de vision; KV cache i8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.rad` (radiance); no safetensors ni GGUF |
| Tamano del artefacto | 54,19 GiB (`qwen4-35b-a3b-iq8r-df2.rad`); repo de 58,2 GB |
| Drafter de decodificacion especulativa | DFlash2 block-diffusion (`block_size=8`, `max_spec=7`) |
| Tabla n-gram PLE | 160M x 128, E4M3 con escala bf16 fija 8,72802734375e-3 |
| `lm_head` | int8 sin rotar (group=128, escala bf16) |
| Hardware objetivo | AMD RDNA4 / ROCm (radiance 2.5.0+) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados; en esta cuantizacion, tanto las capas lineales del tronco como los 256 expertos se almacenan como int8 rotado (codigos -127..127, escala bf16 por fila y por bloque de 128 en el eje K). La innovacion tecnica central es la rotacion Hadamard: antes de cuantizar, cada bloque de 128 elementos del eje K se multiplica por una transformada de Hadamard no normalizada (FWHT-128), lo que distribuye la energia de los valores atipicos y reduce el error de cuantizacion int8 sin necesidad de datos de calibracion (metodo data-free RTN con busqueda de escala). Las hiper-conexiones (`hc_down`/`hc_up`) se guardan en FP8 E4M3 con escalas f32, y la tabla n-gram PLE se transmite en E4M3 con escala bf16 fija.

Sobre el checkpoint cuantizado se ha fusionado el drafter DFlash2 de RadixArk mediante `rad-convert --reuse`, que implementa decodificacion especulativa por difusion de bloques (block size 8, hasta 7 tokens especulados). No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la model card de Qwen/Qwen4-35B-A3B, no incluida aqui.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es `image-text-to-text`, por lo que acepta entradas de imagen y texto.
- Comprension de imagenes mediante torre de vision en bf16 (sin cuantizar en este artefacto).
- Razonamiento multi-paso y agentes gracias a la ventana de contexto larga (hasta 1M de tokens en entrenamiento).
- Decodificacion especulativa integrada (DFlash2) para reducir la latencia por token generado.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: la ventana de 200.000-262.144 tokens permite procesar informes, manuales o expedientes completos con graficos y tablas en una sola pasada, algo inviable en modelos de contexto corto.
- Asistencia sobre imagenes tecnicas en estaciones de trabajo AMD: con dos Radeon AI PRO R9700 se puede servir un endpoint multimodal interno para interpretar diagramas, capturas o fotografias de producto sin depender de GPUs NVIDIA.
- Generacion acelerada por decodificacion especulativa: el drafter DFlash2 reduce el numero de pasos de decodificacion, lo que resulta adecuado para aplicaciones interactivas donde la latencia por token es critica (chat en tiempo real, autocompletado).
- Procesamiento batch de corpus multimodales: con `max-num-seqs: 16` y KV cache en i8, el contenedor esta pensado para servir hasta 16 secuencias concurrentes, util para clasificar o resumir lotes de imagenes y textos.
- Evaluacion de hardware RDNA4 para equipos de infraestructura: sirve como banco de pruebas para medir throughput y calidad de cuantizacion int8 con rotacion Hadamard frente a alternativas bf16 en ROCm.
- Investigacion sobre cuantizacion W8A8: el artefacto documenta explicitamente el esquema de rotacion, escalas y grupos, lo que permite reproducir y comparar metodologias de cuantizacion data-free.
- Despliegue en entornos con restricciones de memoria: los 54,19 GiB del contenedor, repartidos en dos GPUs de 32 GB, permiten ejecutar un MoE de 35B en hardware de estacion de trabajo en lugar de exigir nodos de 80 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones de calidad frente al modelo base en bf16, ni cifras de latencia o throughput medidas.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 54,19 GiB; con `tp: 2` se reparte entre dos GPUs, por lo que se necesitan al menos 2 x 32 GB (por ejemplo, Radeon AI PRO R9700) para alojar pesos y cache KV en i8.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4) en configuracion de dos tarjetas; el motor radiance 2.5.0+ esta orientado a ROCm y RDNA4, por lo que no se documenta soporte para NVIDIA ni para generaciones AMD anteriores.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo; el tamano del artefacto y el requisito de RDNA4 con ROCm lo alejan de tarjetas de gama media.
- Opciones de despliegue: exclusivamente el motor radiance (contenedor `.rad`); no hay pesos en safetensors, GGUF ni formato compatible con vLLM, llama.cpp, Ollama o TGI.
- Configuracion de servicio documentada: `tp: 2`, `max-num-seqs: 16`, `max-model-len: 200000`, `kv-cache-dtype: i8`, `checkpoint-slots: 32`.
- Latencia y throughput: no disponibles; no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B IQ8R (este) | 35B totales / ~3B activos | 262.144+ (hasta 1M entrenado) | `.rad`, radiance (ROCm/RDNA4) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | hasta 1M entrenado | safetensors, ecosistema estandar | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Artefacto experimental: cero descargas y publicacion muy reciente; no hay evidencia de validacion por terceros ni de calidad de la cuantizacion frente al modelo en bf16.
- Dependencia de hardware y software muy especifica: requiere radiance 2.5.0+, ROCm y GPUs RDNA4; no es portable a otros motores ni a NVIDIA.
- Formato propietario `.rad`: no se puede cargar en vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en pipelines existentes.
- Riesgo de degradacion por cuantizacion: aunque la rotacion Hadamard mitiga los valores atipicos, no se han publicado evaluaciones que cuantifiquen la perdida de calidad en tareas de razonamiento o vision.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan evaluaciones de fidelidad factual para esta variante.
- Idiomas soportados no declarados: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del ingles sin consultar la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del drafter DFlash2 por separado.
- Contexto de servicio limitado a 200.000 tokens en la configuracion recomendada, por debajo del maximo entrenado de 1M.
- Sin datos de tool calling ni de modo thinking: no se debe asumir su disponibilidad en produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
