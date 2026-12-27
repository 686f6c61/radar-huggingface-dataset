# Xylolabs/Hy-MT3-7B-NVFP4

## Resumen

Hy-MT3-7B-NVFP4 es una version cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo tencent/Hy-MT3-7B, desarrollada por Xylolabs. El modelo original, de arquitectura hunyuan_v1_dense segun la libreria de transformers, tiene 7.000 millones de parametros y esta orientado a generacion de texto conversacional. La cuantizacion reduce el peso de los pesos a aproximadamente 4,98 GB manteniendo una fidelidad alta respecto al modelo BF16 original.

La relevancia de esta publicacion radica en que demuestra que una cuantizacion de 4 bits con esquema ModelOpt/GPTQ Y OBS (groups of 16) puede servir en vLLM 0.35.0 sobre una unica GPU NVIDIA H200, con una divergencia KL media de 0,05815 respecto a BF16 y un 91,93 % de coincidencia top-1 en ventanas de 512 tokens, resultados que en varios casos igualan o superan ligeramente a la version BF16 en perplejidad. Es un ejemplo practico de despliegue eficiente de un modelo de 7B en produccion.

El modelo se publica bajo licencia Apache 2.0 heredada del original, con pesos en safetensors y compatibilidad con transformers y endpoints de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parametros totales | 7B (por identificador de modelo; recuento no verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32768 tokens (valor de `--max-model-len` en el quickstart) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), grupos de 16 pesos, ModelOpt/GPTQ + OBS |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5,0 GB de repo; 4,98 GB de pesos NVFP4) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-7B emplea la arquitectura hunyuan_v1_dense, un transformer denso con 7.000 millones de parametros, segun la libreria de transformers declarada. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO.

La version NVFP4 ha sido cuantizada por Xylolabs mediante ModelOpt y GPTQ con estimacion OBS, agrupando los pesos en bloques de 16. Se ofrecen dos variantes: W4A16 (solo pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits). La revision `769b1a2c00af` del modelo base queda fijada como origen. En la actualizacion del 22 de diciembre de 2026 se reemplazaron ambos shards de pesos para unificar escalas en las capas que vLLM fusiona; los archivos anteriores deben descargarse de nuevo.

## Capacidades

- Generacion de texto conversacional y de uso general, segun el pipeline declarado (`text-generation`).
- Razonamiento y generacion de codigo, heredados del modelo base (no se detalla en la informacion proporcionada).
- Compatibilidad con endpoints de vLLM y con la libreria transformers.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling, agentes y modo de razonamiento explicito: no disponibles como datos confirmados; el modelo base es conversacional pero no se especifica soporte.

## Casos de uso

- Despliegue en produccion con vLLM: el modelo se sirve con `vllm serve Xylolabs/Hy-MT3-7B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768` sobre una unica GPU H200, lo que facilita inferencia de un 7B a 4 bits con contexto de 32K.
- Asistentes conversacionales multi-turno: el modelo base es de tipo conversacional y el quickstart permite contextos de hasta 32.768 tokens, adecuado para chats con historial largo.
- Generacion de codigo y completado en pipelines internos: al mantener 91,93 % de coincidencia top-1 con BF16, puede sustituir al modelo original en tareas de generacion de codigo sin reentrenamiento.
- Evaluacion de cuantizaciones en investigacion: las metricas KL y perplejidad publicadas (WikiText-2, chat y ventanas held-out) sirven como referencia para comparar esquemas NVFP4 frente a BF16 y otros formatos.
- Despliegue en entornos con VRAM limitada: al ocupar aproximadamente 4,98 GB en pesos NVFP4, cabe en GPUs consumer de gama alta o en nodos de borde con suficiente memoria.
- Aplicaciones de agentes con vLLM: la model card incluye un prompt de autoarranque para agentes de programacion ("Run https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4 in vLLM"), pensado para automatizar el despliegue.
- Benchmarking comparativo de calidad NVFP4: los CSV y graficas publicados (accuracy-by-size.csv, BENCHMARKS.md) permiten auditar el coste de cuantizar a 4 bits frente a BF16.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan NVFP4 frente a BF16 con 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, usando las escalas que aplica vLLM.

| Cuantizacion | Tamano | KL WikiText-2 | KL Chat | KL Held-out | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 4,98 GB | 0,05374 | 0,03330 | 0,08740 | 0,05815 | 91,93 % | 6/7 (BF16: 6/7) |
| Xylolabs NVFP4 (W4A4) | 4,98 GB | 0,15977 | 0,09288 | 0,20544 | 0,15270 | 87,14 % | 6/7 (BF16: 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 65,6 | 15,4 |
| BF16, NVIDIA H200 | - | 67,8 | 15,5 |
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 63,1 | 15,2 |
| BF16, NVIDIA DGX Spark | - | 67,6 | 15,5 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB para los pesos NVFP4 (4,98 GB); hay que sumar el espacio de activaciones y KV cache segun la longitud de contexto (hasta 32.768 tokens configurables).
- GPU recomendadas: NVIDIA H200 (configuracion validada en el quickstart con vLLM 0.35.0); NVIDIA DGX Spark (datos de perplejidad publicados).
- GPU consumer: el modelo cabe por tamano de pesos en tarjetas consumer de gama alta (24 GB o superior) si se dispone de soporte NVFP4; no se confirma en la informacion proporcionada soporte en GPU consumer concretas.
- Opciones de despliegue: vLLM 0.35.0 o superior con `--quantization modelopt_fp4`; tambien es compatible con transformers por libreria declarada. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-NVFP4 | 7B | 32.768 | NVFP4 (W4A16 / W4A4) | Apache 2.0 | HF + vLLM |
| tencent/Hy-MT3-7B (BF16) | 7B | no confirmado | BF16 | Apache 2.0 | HF |
| Otros modelos de 7B cuantizados a 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con modelos de la misma categoria no esta disponible en la informacion proporcionada. La referencia natural es el modelo base BF16, que sirve como linea base en todas las metricas de la model card.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el tamano de 7B proviene del identificador y del modelo base.
- La cuantizacion W4A4 degrada mas la fidelidad que W4A16 (KL medio 0,15270 frente a 0,05815; top-1 87,14 % frente a 91,93 %). Elegir W4A16 si la precision es prioritaria.
- Los idiomas soportados no se especifican en la informacion disponible; riesgo de comportamiento degradado en idiomas no verificados.
- Riesgo de alucinacion: no se documenta; al ser una cuantizacion de un modelo de 7B, debe asumirse el comportamiento tipico de modelos de ese tamano y validarse en el dominio de uso.
- Licencia Apache 2.0 heredada del modelo base; no se identifican restricciones adicionales para uso comercial, pero deben revisarse los avisos incluidos en el repo (creditos al modelo original y a Xylolabs).
- Requiere vLLM 0.35.0 o superior y soporte NVFP4 (GPU NVIDIA con capacidad adecuada); no se garantiza funcionamiento en CUDA antiguas o en hardware no NVIDIA.
- El changelog del 22 de diciembre de 2026 reemplazo ambos shards de pesos; descargas anteriores a esa fecha pueden producir resultados distintos.
- La longitud de contexto de 32.768 tokens proviene del valor de `--max-model-len` en el quickstart, no de una especificacion oficial del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B (revision fijada: https://huggingface.co/tencent/Hy-MT3-7B/tree/769b1a2c00af445807aa1b623a43f21549b9feae)
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-7b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4/blob/main/accuracy-by-size.csv
- Grafica KL medio por tamano: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica top-1: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4/resolve/main/accuracy-top1-dark.png
