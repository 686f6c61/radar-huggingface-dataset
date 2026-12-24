# Xylolabs/Qwen3.8-27B-NVFP4

## Resumen

Xylolabs/Qwen3.8-27B-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs. La cuantizacion emplea el formato NVFP4 (FP4 E2M1 con escalas de grupo de tamano 16) generado con ModelOpt y el algoritmo OBS/GPTQ, lo que reduce el peso del repositorio a 20,6 GB frente a los aproximadamente 54 GB que ocuparia el modelo en BF16. El objetivo es permitir el despliegue de un modelo de 27.000 millones de parametros en hardware con memoria limitada, como una unica NVIDIA DGX Spark, manteniendo una fidelidad alta respecto al modelo original.

El modelo hereda la arquitectura y las capacidades del Qwen3.8-27B original, orientado a generacion de texto, conversacion y tareas multimodal de imagen-texto a texto segun los tags del repositorio. La relevancia actual radica en que el formato NVFP4 esta soportado de forma nativa en vLLM (a traves del backend `modelopt_fp4`), lo que permite servir el modelo con pesos y activaciones en 4 bits en GPUs Blackwell y en el DGX Spark.

La ficha se centra en los datos disponibles en la model card y en los metadatos del repositorio. Aquellos aspectos del modelo base que no aparecen en la informacion proporcionada se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base Qwen/Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27.000 millones (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, escalas de grupo de 16, ModelOpt), W4A16 y W4A4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM) |
| Tamano del repositorio | 20,6 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Fecha de creacion | 2026-12-07 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del Qwen/Qwen3.8-27B. La cuantizacion se realiza con ModelOpt en formato NVFP4, que representa los pesos en FP4 E2M1 con escalas por grupo de 16 elementos, y se aplica mediante OBS/GPTQ para minimizar la perdida de precision. La model card documenta dos variantes de cuantizacion: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits). Ambas ocupan 20,59 GB en disco.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card remite a la del modelo original Qwen/Qwen3.8-27B para esos detalles. La actualizacion del 23 de diciembre de 2026 indica que se reemplazaron los pesos y se corrigio la configuracion para que las capas que vLLM fusiona compartan una unica escala, lo que afecta a la fidelidad de la inferencia servida.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidades multimodal de imagen-texto a texto segun el tag `image-text-to-text` del repositorio, aunque la model card no detalla las tareas concretas.
- Razonamiento y generacion de codigo: no se documentan explicitamente en la model card, pero se heredan del modelo base Qwen3.8-27B (no disponible en detalle).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Modo thinking: no disponible en la informacion proporcionada.
- Inferencia en 4 bits con pesos y activaciones cuantizados (W4A4) o solo pesos (W4A16), con soporte nativo en vLLM mediante `--quantization modelopt_fp4`.

## Casos de uso

- Despliegue en una unica NVIDIA DGX Spark: la model card indica que el comando de vLLM arranca en una DGX Spark con vLLM 0.35.0rc1.dev1031, lo que permite servir un modelo de 27.000 millones de parametros en un equipo compacto de escritorio.
- Servicio de chat conversacional con contexto de 32.768 tokens: adecuado para asistencia conversacional multi-turno donde el historial y los documentos adjuntos caben en la ventana de contexto.
- Procesamiento de documentos con entrada de imagen: el tag `image-text-to-text` sugiere que el modelo puede recibir imagenes junto con texto, util para extraccion de informacion de capturas, formularios o graficos.
- Evaluacion comparativa de cuantizaciones: los datos de KL y perplejidad publicados permiten usar el modelo como referencia para medir el impacto de NVFP4 frente a BF16 en tareas de generacion.
- Integracion en pipelines de inferencia con vLLM: el backend `modelopt_fp4` permite servir el modelo con la API compatible de vLLM, facilitando su integracion en infraestructura existente.
- Generacion de codigo y tareas de razonamiento: heredadas del modelo base Qwen3.8-27B, aunque la model card no publica evaluaciones especificas de estas tareas.
- Experimentacion en investigacion sobre cuantizacion: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con numeros en bruto, utiles para estudiar la relacion entre tamano de archivo y fidelidad.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad respecto a BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, usando las escalas de peso que aplica vLLM.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 20,59 GB | 0,01907 | 0,05525 | 0,03056 | 0,03496 | 93,65% | 7/7 (BF16 7/7) |
| Xylolabs NVFP4 (W4A4) | 20,59 GB | 0,04870 | 0,09967 | 0,07346 | 0,07394 | 90,15% | 7/7 (BF16 7/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 9,8 | 12,8 |
| BF16, NVIDIA DGX Spark | - | 9,5 | 12,4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores miden fidelidad de la cuantizacion frente al modelo BF16, no calidad absoluta en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,6 GB en disco; en inferencia se necesita espacio adicional para el contexto KV, por lo que el consumo real supera ligeramente ese tamano.
- GPU recomendadas: NVIDIA DGX Spark (verificado en la model card con vLLM 0.35.0rc1.dev1031). El formato NVFP4 requiere GPUs con soporte nativo de FP4, tipicamente arquitectura Blackwell; no se documentan otras GPUs compatibles.
- Cabe en GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras GPUs consumer, ya que NVFP4 no esta soportado de forma nativa en arquitecturas anteriores a Blackwell.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` y `--max-model-len 32768`. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible en la informacion proporcionada.
- Comando de ejemplo documentado: `vllm serve Xylolabs/Qwen3.8-27B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-NVFP4 | 27.000 millones (no verificado) | 32.768 | NVFP4 (20,6 GB) | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3.8-27B (BF16) | 27.000 millones (no verificado) | no disponible | BF16 (aprox. 54 GB) | Apache 2.0 | Hugging Face |
| Xylolabs NVFP4 W4A4 | 27.000 millones (no verificado) | 32.768 | NVFP4 W4A4 (20,59 GB) | Apache 2.0 | Hugging Face, vLLM |

No se dispone de datos de otros modelos cuantizados comparables dentro de la informacion proporcionada. La diferencia principal entre las dos variantes de Xylolabs es la fidelidad: W4A16 logra un KL medio de 0,03496 y un 93,65% de acuerdo top-1, mientras que W4A4 obtiene 0,07394 y 90,15%, ambas con el mismo tamano en disco.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad medible: el KL medio es 0,03496 en W4A16 y 0,07394 en W4A4 frente a BF16, con perplejidad ligeramente superior (9,8 frente a 9,5 en WikiText-2).
- El soporte de NVFP4 esta ligado a GPUs con FP4 nativo (Blackwell/DGX Spark); no se garantiza su funcionamiento en hardware anterior.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base; esos datos deben consultarse en la model card de Qwen/Qwen3.8-27B.
- El recuento de parametros de 27.000 millones no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y las condiciones del modelo base Qwen/Qwen3.8-27B.
- La actualizacion del 23 de diciembre de 2026 reemplazo los pesos y corrigio la configuracion; las versiones anteriores pueden presentar discrepancias en las escalas de capas fusionadas por vLLM.
- La longitud de contexto de 32.768 tokens corresponde al valor usado en el ejemplo de vLLM, no necesariamente al maximo soportado por el modelo base.
- No se documentan capacidades de tool calling, agentes ni modo thinking en la informacion disponible; no deben asumirse en produccion sin verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks en bruto: https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4/blob/main/accuracy-by-size.csv
