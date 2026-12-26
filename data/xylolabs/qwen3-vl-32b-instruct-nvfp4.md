# Xylolabs/Qwen3-VL-32B-Instruct-NVFP4

## Resumen

Qwen3-VL-32B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (FP4 de 4 bits con escalas de grupo) del modelo multimodal Qwen3-VL-32B-Instruct de Qwen, publicada por Xylolabs el 13 de diciembre de 2026. El checkpoint reduce el peso del decodificador de lenguaje a 21,86 GB mediante la libreria `compressed-tensors` (esquema `nvfp4-pack-quantized`, W4A16), mientras que el codificador de vision, el proyector, los embeddings, las normas y la cabeza `lm_head` se mantienen en BF16.

El modelo resuelve el problema de desplegar un modelo vision-lenguaje de 32 000 millones de parametros en hardware con memoria limitada, en particular GPUs Blackwell con soporte nativo de FP4 y entornos donde vLLM es el motor de servicio. Segun la model card, la cuantizacion se valida frente al BF16 original con una divergencia KL media de 0,01753 y un 95,05 % de acuerdo top-1 sobre ventanas de 512 tokens.

Es relevante ahora porque permite servir un VLM grande con una ventana de contexto de 32 768 tokens (configurada en el ejemplo de arranque) en un unico nodo DGX Spark, con un coste de precision medido y documentado, y porque el autor publica checkpoints equivalentes para las variantes 30B-A3B, 8B, 4B y 2B de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de lenguaje Qwen3 + codificador de vision) |
| Parametros totales | 32B (modelo base); recuento exacto de parametros del checkpoint no disponible |
| Parametros activos | no disponible (el modelo base no es MoE; existe una variante 30B-A3B MoE en la familia) |
| Longitud de contexto | 32 768 tokens en el ejemplo de arranque oficial; maximo del modelo base no confirmado en la informacion disponible |
| Tipos de cuantizacion | NVFP4 / FP4, esquema `nvfp4-pack-quantized` W4A16, group size 16, en las 448 proyecciones del decodificador de lenguaje; BF16 en 351 tensores de vision y proyector, embeddings, normas y `lm_head` |
| Idiomas soportados | no disponible (la metadata de idiomas figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (requiere vLLM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3-VL-32B-Instruct: un modelo de lenguaje tipo transformer (arquitectura `qwen3_vl` segun las etiquetas) con un codificador de vision y un proyector que alimenta las representaciones visuales al decodificador de texto. El checkpoint de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento a 4 bits con escalas compartidas por grupo de 16, cuantizando 448 proyecciones del decodificador de lenguaje y dejando en BF16 el codificador de vision (351 tensores), el proyector, los embeddings, las normas y la cabeza de salida, con el objetivo de preservar la calidad en la entrada visual y en la proyeccion final a vocabulario.

Se trata, por tanto, de una cuantizacion weights-only (W4A16): las activaciones siguen en 16 bits y solo los pesos se almacenan en FP4. El autor indica que las capas que vLLM fusiona comparten una unica escala, y el 23 de diciembre de 2026 se reemplazaron los pesos para corregir ese detalle. No consta informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO en la documentacion proporcionada; esos datos habria que consultarlos en la model card del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional, con plantilla de conversacion del modelo base.
- Comprension de imagen combinada con texto (`image-text-to-text`): descripcion, respuesta a preguntas visuales y conversacion sobre imagenes.
- Conversacion multi-turno con ventana de 32 768 tokens en la configuracion recomendada.
- Soporte de modo de razonamiento mediante las etiquetas think heredadas del modelo base Qwen3-VL (no verificable en esta ficha sin la model card original).
- Integracion con vLLM como motor de servicio, lo que permite exposicion mediante API compatible con OpenAI y procesamiento en lotes.
- Capacidades de codigo, matematicas, tool calling y agents: hereditarias del modelo base, aunque no documentadas explicitamente en la informacion disponible.
- Salida en BF16 en la cabeza de lenguaje, sin cambio en el formato de las respuestas respecto al modelo original.

## Casos de uso

- Servicio de vision-lenguaje en GPU consumer o de un solo nodo: con 21,86 GB de pesos, el checkpoint cabe en una GPU de 24 GB con cuantizacion nativa FP4 o en un DGX Spark, lo que hace viable un VLM de 32B en hardware que no puede alojar la version BF16.
- Atencion al cliente con entrada multimodal: el modelo acepta imagenes (capturas, fotos de producto) junto con texto y mantiene conversaciones multi-turno de hasta 32 768 tokens, adecuado para gestionar historiales largos sin truncar.
- Analisis documental y extraccion de informacion de capturas o paginas escaneadas: combinacion de comprension visual y generacion de texto estructurado en un mismo paso, con menor huella de memoria que el checkpoint BF16.
- Agente de automatizacion de navegador: el modelo puede interpretar capturas de pantalla y responder con acciones, y servirse via vLLM con una API compatible con OpenAI para integrarse en un bucle de agente.
- Evaluacion en investigacion sobre cuantizacion FP4: el autor publica divergencias KL, acuerdo top-1 y perplejidad frente a BF16, lo que convierte este checkpoint en una referencia reproducible para medir el impacto de NVFP4 en tareas de vision y lenguaje.
- Despliegue en arquitecturas con memoria unificada (DGX Spark): el comando oficial de arranque reserva memoria de CPU compartida, permitiendo ejecutar el modelo en un equipo de escritorio para prototipado y demos.
- Batch de generacion de descripciones de producto a partir de imagenes en catalogo: el formato NVFP4 reduce el coste por token al inferior el uso de memoria y vLLM permite batch continuo.

## Benchmarks y rendimiento

Los datos de la model card comparan el checkpoint NVFP4 con el modelo BF16 sobre ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 de validacion interna), aplicando las escalas que usa vLLM:

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano | 21,86 GB | no disponible |
| WikiText-2 KL | 0,01936 | referencia |
| Chat KL | 0,01789 | referencia |
| Held-out KL | 0,01536 | referencia |
| KL media | 0,01753 | referencia |
| Acuerdo top-1 | 95,05% | referencia |
| Answers (6/7 preguntas) | 6/7 | 6/7 |
| Perplejidad WikiText-2 (DGX Spark, solo pesos) | 9,9 | 9,6 |
| Perplejidad held-out (DGX Spark, solo pesos) | 8,8 | 8,7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, MMMU y similares) en la informacion disponible. El autor enlaza `BENCHMARKS.md` y `accuracy-by-size.csv` con cifras adicionales de otras cuantizaciones y datos en bruto.

## Requisitos de hardware

- VRAM estimada: 21,86 GB solo de pesos; con activaciones, cache KV y margen de ejecucion se recomienda al menos 24 GB para contexto moderado y 32 GB o mas para contexto largo.
- GPU recomendadas: NVIDIA DGX Spark (validado por el autor con `--gpu-memory-utilization 0.8`, dejando memoria de CPU compartida); GPUs con soporte nativo de FP4 (generacion Blackwell) son el objetivo natural del formato. El autor tambien menciona compatibilidad con CUDA mediante vLLM.
- GPU consumer: el checkpoint cabe en GPUs de 24 GB o 32 GB con soporte FP4; en GPUs sin FP4 nativo el peso se puede cargar pero el rendimiento y el soporte dependen de vLLM, y no hay datos publicados al respecto.
- Opciones de despliegue: vLLM (probado en 0.35.0rc1.dev1031 con el comando `vllm serve Xylolabs/Qwen3-VL-32B-Instruct-NVFP4 --dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.8`). llama.cpp, Ollama y TGI no estan documentados para este formato NVFP4 en la informacion disponible.
- Latencia y throughput: no disponibles (no se publican numeros de tokens por segundo ni latencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-VL-32B-Instruct-NVFP4 | 32B | 32 768 (configuracion de arranque) | NVFP4 W4A16, 21,86 GB | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-VL-32B-Instruct (base) | 32B | no disponible en la informacion | BF16 | Apache 2.0 | Hugging Face, vLLM |
| Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4 | 30B MoE (activos no disponibles) | no disponible en la informacion | NVFP4 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-8B-Instruct-NVFP4 | 8B | no disponible en la informacion | NVFP4 | Apache 2.0 | Hugging Face |

La variante 30B-A3B es la alternativa si el objetivo es reducir computo por token (arquitectura MoE); las variantes 8B, 4B y 2B son alternativas para GPUs de memoria mas reducida. No hay datos de rendimiento comparados entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: KL media de 0,01753 y 95,05 % de acuerdo top-1 con BF16; en tareas sensibles a precision (matematicas, codigo, OCR fino) la degradacion puede ser mayor y no esta medida con benchmarks de tarea.
- El checkpoint solo es funcional en motores que soportan `compressed-tensors` NVFP4, en la practica vLLM reciente; no se garantiza su carga en llama.cpp, Ollama, TGI ni en transformantes estandar.
- El ancho de ventana documentado es 32 768 tokens en el arranque de ejemplo; contextos mayores del modelo base no verificados y pueden requerir memoria adicional.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base Qwen3-VL arrastra los sesgos de su dataset de entrenamiento.
- Riesgo de alucinacion presente como en cualquier VLM, y potencialmente agravado por la cuantizacion en escenas con texto o detalles finos.
- Idiomas soportados: no disponibles; no se confirma el rendimiento en castellano ni en lenguas de baja representacion.
- Licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones de atribucion y notificacion; el checkpoint incluye ficheros LICENSE y NOTICE cuya revision es recomendable antes de redistribuir.
- Los pesos se reemplazaron el 23 de diciembre de 2026; cualquier evaluacion previa a esa fecha debe repetirse.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-32b-instruct-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de precision: https://huggingface.co/Xylolabs/Qwen3-VL-32B-Instruct-NVFP4/resolve/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/Qwen3-VL-32B-Instruct-NVFP4/resolve/main/accuracy-by-size.csv
- Variante 30B-A3B MoE: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4
- Variante 8B: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4
- Variante 4B: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4
- Variante 2B: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4
