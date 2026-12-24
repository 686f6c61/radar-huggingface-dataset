# Twu31/Qwen3.8-27B-Ascend

## Resumen

Qwen3.8-27B-Ascend es una cuantizacion multimodal del modelo base Qwen/Qwen3.8-27B, publicada por el usuario Twu31, disenada especificamente para ejecutarse en hardware Ascend (NPU 910B2) mediante vLLM-Ascend. El repositorio ofrece cinco revisiones cuantizadas con combinaciones de W4A8 y W8A8, manteniendo el codificador de vision en BF16, con el objetivo de reducir el uso de memoria del dispositivo lo suficiente para caber holgadamente en un unico Ascend 910B2 de 64 GiB.

El modelo resuelve el problema de desplegar un modelo de 27.000 millones de parametros de tipo imagen-texto en aceleradores Ascend sin recurrir a BF16 completo (que consume cerca de 59,6 GiB en pico). La revision por defecto, C-H, emplea pesos W4A8 optimizados en las capas 8 a 55 y W8A8 en las ocho primeras y ocho ultimas, con un tamano en disco de 26,40 GB y un pico de consumo de 31.914 MiB en el dispositivo.

Su relevancia actual radica en la escasez de cuantizaciones nativas para Ascend: los formatos AWQ, GPTQ y bitsandbytes no cargan correctamente estos pesos, por lo que esta familia de revisiones cubre un nicho tecnico muy concreto. La licencia Apache 2.0 del modelo base facilita su adopcion en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5), pesos cuantizados W4A8/W8A8 con codificador de vision en BF16 |
| Parametros totales | 27.000 millones segun nomenclatura del modelo base (recuento sin verificar) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible oficialmente; validado en pruebas hasta 1.024 tokens |
| Tipos de cuantizacion | W4A8, W8A8, mixta W4A8+W8A8, BF16 (vision encoder) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (quantization="ascend", vLLM-Ascend) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal de 27.000 millones de parametros que procesa entradas de imagen y texto. Esta cuantizacion conserva la arquitectura original pero sustituye las capas lineales pesadas por formatos enteros nativos de Ascend: W4A8 en las capas MLP 8-55 (48 capas a 4 bits) y W8A8 en las ocho iniciales y ocho finales. El codificador de vision permanece en BF16 en las cinco revisiones disponibles.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens procesados ni el proceso de alineamiento (RLHF/DPO). Las innovaciones destacables de esta publicacion son la cuantizacion optimizada de escalas (variante C-S frente a C), la seleccion de capas por sensibilidad (desarrollo sobre 48 preguntas) y la comparacion sistematica de cinco checkpoints con metricas propias de acuerdo top-1 frente a BF16.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y entrada imagen-texto (pipeline image-text-to-text).
- Razonamiento y respuesta de opciones multiples en MMLU, C-Eval y ARC-Challenge (evaluado en subconjuntos fijos).
- Capacidad configurable de modo razonamiento (enable_thinking=False en el ejemplo, con etiquetas think disponibles).
- Ejecucion con vLLM-Ascend sobre NPU Ascend 910B2 en un solo dispositivo.
- Soporte de chat template estandar.

## Casos de uso

- Asistente conversacional sobre Ascend 910B2: el modelo puede desplegarse en un unico acelerador con 31-32 GiB de pico, ofreciendo respuestas de texto de baja latencia (726 ms en pruebas de respuesta natural) para entornos donde no hay GPU CUDA disponibles.
- Descripcion y analisis de imagenes en pipelines de inspeccion visual: el codificador de vision en BF16 permite procesar imagenes con entradas cortas (hasta 1.024 tokens validados) para generar descripciones o clasificacion textual.
- Evaluacion educativa o de conocimientos en espanol/otros idiomas: el rendimiento en C-Eval y MMLU (336/400 en C-H) lo hace viable para generacion de preguntas de opcion multiple y explicaciones.
- Prototipado rapido en entornos ARM64 con NPU Ascend: el ejemplo incluido en la model card con vLLM-Ascend acelera la puesta en marcha en infraestructura Huawei, donde los formatos convencionales no funcionan.
- Despliegue con restricciones de memoria: las revisiones C y C-S ocupan 24,27 GB en disco, adecuadas para nodos donde BF16 (59,6 GiB de pico) no cabe.
- Generacion de respuestas cortas en produccion: la revision B (W8A8) obtiene el mejor equilibrio entre precision (340/400, 95,25% de acuerdo top-1) y latencia en respuestas naturales (561,8 ms), recomendada cuando el presupuesto de memoria lo permite.
- Evaluacion comparativa de tecnicas de cuantizacion: util como referencia open source para investigar trade-offs entre W4A8, W8A8 y mixto en NPUs.

## Benchmarks y rendimiento

Datos publicados en la model card sobre subconjuntos fijos (primer token correcto A-D en 160 MMLU, 132 C-Eval, 60 ARC-Challenge y 48 preguntas de imagen sintetica):

| Checkpoint | Correctas/400 | Extra/160 | BF16 top-1 | Pico MiB | Fijo ms | Natural ms | Cortas/26 |
|---|---:|---:|---:|---:|---:|---:|---:|
| C-H (main) | 336 | 136 | 90,75% | 31.914 | 787,0 | 726,2 | 10 |
| C (w4a8) | 322 | — | 89,25% | 29.742 | 785,0 | 607,1 | 12 |
| B (w8a8) | 340 | 134 | 95,25% | 37.865 | 773,8 | 561,8 | 15 |
| D (mixed-baseline) | 325 | 134 | 88,00% | 31.913 | 771,2 | 641,0 | 12 |
| C-S (w4a8-mse) | 323 | 132 | 88,75% | 29.742 | 782,8 | 654,5 | 13 |
| neusemi MLP W4A8 | 328 | — | 90,75% | 35.333 | 854,9 | 557,9 | 13 |
| yangjiayi1 W8A8 | 336 | — | 94,00% | 37.655 | 770,8 | 532,5 | 11 |
| Eco-Tech W8A8 | 335 | — | 93,00% | 36.001 | 751,1 | 557,7 | 12 |
| BF16 | 340 | — | 100,00% | 59.625 | 1037,2 | 672,2 | 11 |

Notas: los resultados corresponden a subconjuntos fijos y no a benchmarks completos. La diferencia entre C-H y B en el conjunto adicional retenido tiene un intervalo bootstrap del 95% emparejado de -1,88 a +5,00 puntos porcentuales, por lo que no se puede afirmar equivalencia de precision con los datos disponibles.

## Requisitos de hardware

- Dispositivo obligatorio: NPU Ascend 910B2 con 64 GiB de memoria visible (la cuantizacion usa formatos enteros nativos de Ascend y no carga en GPU NVIDIA/AMD con loaders convencionales).
- Pico de memoria en dispositivo (segun revision): 29.742 MiB (C y C-S), 31.913-31.914 MiB (D y C-H), 37.865 MiB (B, W8A8) y 59.625 MiB (BF16 de referencia).
- Tamano en disco por revision: 24,27 GB (C y C-S), 26,40 GB (C-H y D), 32,80 GB (B).
- No cabe en GPU consumer con CUDA: los formatos W4A8/W8A8 de Ascend requieren vLLM-Ascend y quantization="ascend".
- Software verificado: entorno Linux ARM64, torch 2.10.0, torch-npu 2.10.0.post7, vLLM 0.32.0, vLLM-Ascend 0.32.0rc1 y Transformers 5.19.0.
- Limitacion de contexto en pruebas: 1.024 tokens; las peticiones imagen+texto deben permanecer dentro de ese presupuesto.
- Generacion capada a 32 tokens en el ejemplo; ajustar la muestra o el limite para respuestas mas largas.

## Comparativa con modelos similares

| Modelo | Formato | Param. | Contexto | Correctas/400 | Pico MiB | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3.8-27B-Ascend C-H | W4A8+W8A8 | 27B | 1.024 validados | 336 | 31.914 | Apache 2.0 | Hugging Face (main) |
| Qwen3.8-27B-Ascend B | W8A8 | 27B | 1.024 validados | 340 | 37.865 | Apache 2.0 | Hugging Face (w8a8) |
| neusemi MLP W4A8 | W4A8 | 27B | No disponible | 328 | 35.333 | No disponible | ModelScope |
| yangjiayi1 W8A8 | W8A8 | 27B | No disponible | 336 | 37.655 | No disponible | No disponible |
| Eco-Tech W8A8 | W8A8 | 27B | No disponible | 335 | 36.001 | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados publicados corresponden a subconjuntos fijos (400 y 160 preguntas) y no a puntuaciones completas de MMLU, C-Eval o ARC-Challenge; no deben presentarse como rendimiento global.
- La seleccion de C-H y C-S se realizo tras inspeccionar los resultados de las primeras 400 preguntas, por lo que existe sesgo de seleccion; el intervalo bootstrap de C-H frente a B (-1,88 a +5,00 p.p.) no permite afirmar equivalencia.
- No hay informacion sobre idiomas soportados, sesgos conocidos, tasa de alucinacion ni datos del entrenamiento original.
- Ejecucion exclusiva en Ascend 910B2 con vLLM-Ascend: no es compatible con AWQ, GPTQ, bitsandbytes, llama.cpp, Ollama ni la mayoria de stacks CUDA/TGI.
- Contexto validado de solo 1.024 tokens; el rendimiento mas alla de ese limite no esta verificado.
- En respuestas naturales cortas, C-H tarda un 30,17% mas que el checkpoint equivalente de neusemi MLP W4A8; para respuestas cortas se recomienda B si la memoria lo permite.
- Revisiones sin datos del conjunto extra (C, C-S, D parcialmente) y un guion significa "no probado", no "sin degradacion".
- Las cinco revisiones comparten nombres de archivo: deben descargarse en directorios separados.
- Recuento de parametros sin verificar segun la plataforma; el tamano de pesos no debe inferirse del mismo.
- Licencia Apache 2.0 en el modelo cuantizado; verificar los terminos del modelo base para usos comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen3.8-27B-Ascend
- Rama principal (C-H): https://huggingface.co/Twu31/Qwen3.8-27B-Ascend/tree/main
- Rama w4a8 (C): https://huggingface.co/Twu31/Qwen3.8-27B-Ascend/tree/w4a8
- Rama w8a8 (B): https://huggingface.co/Twu31/Qwen3.8-27B-Ascend/tree/w8a8
- Rama mixed-baseline (D): https://huggingface.co/Twu31/Qwen3.8-27B-Ascend/tree/mixed-baseline
- Rama w4a8-mse (C-S): https://huggingface.co/Twu31/Qwen3.8-27B-Ascend/tree/w4a8-mse
- Modelo comparable neusemi MLP W4A8: https://modelscope.cn/models/neusemi/Qwen3.8-27B-MLP-W4A8-Ascend
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset C-Eval: https://huggingface.co/datasets/ceval/ceval-exam
- Dataset ARC-Challenge: https://huggingface.co/datasets/allenai/ai2_arc
