# Xylolabs/GR00T-N1.5-3B-Tenstorrent-Tensix

## Resumen

GR00T-N1.5-3B-Tenstorrent-Tensix es una version cuantizada del modelo fundacional de robotica nvidia/GR00T-N1.5-3B, publicada por Xylolabs como proyecto comunitario independiente. Se trata de un modelo de vision-lenguaje-accion (VLA) de 3.000 millones de parametros que combina un backbone VLM Eagle-2.5 con una cabeza de accion DiT de 16 capas basada en flow matching, orientado a tareas de manipulacion robotica.

La contribucion de esta variante no es el modelo en si, sino el formato de pesos: los tensores han sido pre-calibrados mediante OBS/GPTQ sobre las rejillas block-floating-point nativas de Tenstorrent (BFP8 y BFP4) y empaquetados para el stack TT-NN, de modo que puedan cargarse directamente en aceleradores Tensix sin conversion en tiempo de ejecucion. El repositorio ocupa 10,9 GB e incluye dos carpetas de pesos, `bfp8/` y `bfp4/`, de 5,45 GB cada una.

Es relevante porque demuestra que la cuantizacion block-floating-point especifica de un acelerador puede preservar la fidelidad de las acciones del modelo (PCC de 0,9994 en BFP8 y 0,9955 en BFP4 frente a BF16) sin degradar la salida de control. Conviene senalar, no obstante, que el autor indica explicitamente que su runner todavia no ejecuta GR00T sobre silicio Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone VLM Eagle-2.5 + cabeza de accion DiT de 16 capas con flow matching |
| Parametros totales | 3B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 y BFP4 (block-floating-point de Tenstorrent), calibrados con OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | nvidia-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors en BF16, pre-empaquetados sobre rejillas TT-NN `[in, out]` |

## Arquitectura y entrenamiento

El modelo base es un VLA de NVIDIA: un backbone de vision-lenguaje Eagle-2.5 que procesa observaciones visuales e instrucciones en lenguaje natural, y una cabeza de accion DiT (Diffusion Transformer) de 16 capas entrenada con flow matching que genera las trayectorias de accion del robot. Esta variante no modifica la arquitectura, sino unicamente la representacion numerica de los pesos.

El proceso de cuantizacion aplicado por Xylolabs es GPTQ con seleccion de columnas por OBS, calibrado sobre la rejilla nativa `[in, out]` de TT-NN. El resultado se almacena en safetensors con precision BF16, pero con los valores ya restringidos a los puntos representables de BFP8 y BFP4, de forma que el empaquetado en tiempo de carga (`packed on load`) sea directo. La evaluacion de fidelidad se realizo en NVIDIA H200 con PyTorch 2.9.0+cu128 y transformers 4.57.3 sobre 40 fotogramas de manipulacion LIBERO reservados para test.

## Capacidades

- Generacion de acciones de robot a partir de observaciones visuales e instrucciones en lenguaje natural (politica VLA).
- Comprension visual y de lenguaje mediante el backbone Eagle-2.5.
- Control continuo de manipulacion mediante flow matching en la cabeza DiT.
- Inferencia en precision reducida BFP8 y BFP4 con fidelidad de accion casi identica a BF16.
- Carga directa de pesos pre-empaquetados sobre la rejilla TT-NN `[in, out]` sin conversion en runtime.
- Soporte de tool calling, agentes multi-paso, modo thinking, audio u otras capacidades genericas de LLM: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de cuantizacion en robotica: usar el modelo como referencia para medir cuanto degrada BFP4 la politica de accion frente a BF16, con las metricas PCC, coseno y nRMSE ya publicadas sobre LIBERO.
- Investigacion en aceleradores Tenstorrent: punto de partida para desarrolladores que quieran portar un VLA a silicio Tensix, ya que los pesos estan pre-empaquetados en el formato que espera TT-NN.
- Benchmarking de pipelines de manipulacion: ejecutar el modelo en H200 o GPU equivalente para generar trayectorias de referencia antes de desplegar en hardware especializado.
- Estudio de metodos de cuantizacion: comparar GPTQ/OBS sobre rejillas block-floating-point frente a RTN nativo, cuyo comparador esta incluido en la tabla de precision del repositorio.
- Desarrollo de stacks de inferencia para robotica: integrar los pesos en un runner propio y validar la paridad numerica contra la variante BF16 del checkpoint original.
- Formacion y prototipado: reproducir experimentos de LIBERO-Spatial y LIBERO-10 con un checkpoint de 3B que cabe en una sola GPU de gama alta en BF16 o en memoria reducida en BFP4.
- Validacion de recetas de calibracion: emplear el `quant_report.json` y el `MANIFEST` como plantilla para calibrar otros modelos de la familia GR00T sobre las mismas rejillas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 40 fotogramas de manipulacion LIBERO reservados, medidos en NVIDIA H200 frente a la referencia BF16:

| Variante | Carpeta / Bytes | Action PCC | Action Cosine | Action nRMSE (/std) | Action MSE | VLM Cosine | VLM Rel-L2 | TT-NN [in, out] Exact |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | - | 1,000000 | 1,000000 | 0,00000 | 0,000000 | 1,000000 | 0,00000 | - |
| Xylolabs `bfp8/` (TT-NN packed) | `bfp8/` (5,45 GB) | 0,999409 | 0,999406 | 0,03448 | 0,000884 | 0,996040 | 0,08488 | packed on load |
| Nativo `[in, out]` `bfloat4_b` RTN | comparador | 0,987001 | 0,987016 | 0,16113 | 0,019299 | 0,922409 | 0,39121 | 370/370 |
| Xylolabs `bfp4/` (OBS/GPTQ) | `bfp4/` (5,45 GB) | 0,995541 | 0,995531 | 0,09460 | 0,006652 | 0,978021 | 0,20428 | 370/370 |

Evaluacion en bucle cerrado del mismo recipe OBS/GPTQ sobre el checkpoint hermano nvidia/GR00T-N1.7-LIBERO, en MuJoCo:

| Tarea | Episodios por brazo | Resultado OBS/GPTQ | Referencia BF16 |
|---|---:|---:|---:|
| LIBERO-Spatial | 100 | 98,0 % | no disponible |
| LIBERO-10 Long | 50 | 96,0 % | no disponible |
| Combinado | 150 | 146/150 | 143/150 |

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 10,9 GB; cada variante cuantizada (`bfp8/` o `bfp4/`) pesa 5,45 GB, por lo que la inferencia con una sola variante requiere del orden de 6-8 GB de memoria, mas el overhead de activaciones y del backbone VLM.
- GPU recomendadas: la evaluacion oficial se realizo en NVIDIA H200; para el checkpoint BF16 de 3B se recomienda A100 40 GB, H100 o H200.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) usando las variantes cuantizadas; en BF16 el margen es mas ajustado.
- Aceleradores objetivo: Tenstorrent Blackhole y Wormhole (rejillas Tensix BFP8/BFP4), aunque el autor advierte que su runner todavia no ejecuta GR00T sobre silicio Blackhole.
- Opciones de despliegue: el stack de referencia es PyTorch con transformers 4.57.3; para Tenstorrent, TT-NN mediante XylolabsInc/tensix-runner. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GR00T-N1.5-3B-Tenstorrent-Tensix | 3B | no disponible | safetensors, BFP8/BFP4 pre-empaquetado TT-NN | nvidia-license | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.5-3B | 3B | no disponible | BF16 original | nvidia-license | Hugging Face (modelo base) |
| nvidia/GR00T-N1.7-LIBERO | no disponible | no disponible | BF16 | nvidia-license | Hugging Face (checkpoint hermano) |
| Nativo `[in, out]` `bfloat4_b` RTN | 3B | no disponible | BFP4 RTN sin GPTQ | nvidia-license | comparador interno del repositorio |

## Limitaciones y advertencias

- El runner del autor (XylolabsInc/tensix-runner) no ejecuta GR00T sobre silicio Tenstorrent Blackhole todavia; los pesos estan preparados, pero el soporte end-to-end en hardware Tensix no esta completo.
- Las metricas de fidelidad se midieron en GPU NVIDIA H200, no en hardware Tenstorrent, por lo que el rendimiento real en silicio Tensix no esta verificado.
- La evaluacion en bucle cerrado (LIBERO-Spatial y LIBERO-10) se realizo sobre el checkpoint hermano GR00T-N1.7-LIBERO, no sobre GR00T-N1.5-3B; las metricas abiertas de la tabla corresponden a N1.5-3B.
- La licencia es nvidia-license, no una licencia permisiva; es necesario revisar sus terminos antes de cualquier uso comercial o redistribucion.
- El modelo es especifico de robotica y manipulacion; no es un LLM de proposito general y no se documentan capacidades de chat, codigo o matematicas.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1.5-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.5-3B
- Revision upstream: https://huggingface.co/nvidia/GR00T-N1.5-3B/tree/869830fc749c
- Checkpoint hermano: https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
- Runner del autor: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark: BENCHMARKS.md (en el repositorio de Hugging Face)
- Informe de cuantizacion: quant_report.json (en el repositorio de Hugging Face)
- Manifiesto: MANIFEST (en el repositorio de Hugging Face)
- Licencia: LICENSE (en el repositorio de Hugging Face)
