# Xylolabs/gemma-4-12B-it-NVFP4

## Resumen

Xylolabs/gemma-4-12B-it-NVFP4 es una version cuantizada en NVFP4 del modelo multimodal google/gemma-4-12B-it, publicada por Xylolabs. Se trata de un checkpoint de 8,25 GB que reduce el peso original en BF16 (23,92 GB) a aproximadamente un tercio mediante cuantizacion FP4 E2M1 con escalas por grupo de 16 elementos, aplicada con OBS/GPTQ sobre 328 proyecciones lineales.

El modelo conserva la tarea image-text-to-text del modelo base, es decir, acepta imagenes y texto como entrada y genera texto. Su relevancia practica esta en que permite desplegar un modelo de 12B parametros multimodal en una unica GPU NVIDIA H200 con vLLM 0.35.0 y una longitud de contexto de hasta 32.768 tokens, con una perdida de fidelidad medida frente a BF16 de un 12,5 % de perplejidad adicional sobre respuestas de chat.

La ficha se centra en las caracteristicas del checkpoint cuantizado; los datos de arquitectura y entrenamiento del modelo original no se detallan en la informacion disponible y se remiten a la model card de google/gemma-4-12B-it.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-12B-it, tipo gemma4_unified) |
| Parametros totales | no disponible (el identificador indica 12B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (ModelOpt, FP4 E2M1, escalas por grupo de 16), W4A16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint es una conversion cuantizada del modelo google/gemma-4-12B-it (revision `43c9d014`). La cuantizacion se aplica sobre 328 proyecciones lineales con el metodo OBS/GPTQ de ModelOpt, en formato NVFP4 con escalas de grupo de 16 elementos. Las capas de vision quedan sin cuantizar y se incluyen en la lista de capas excluidas; las capas que vLLM fusiona comparten una unica escala. En la actualizacion del 23 de diciembre de 2026 se eliminaron las escalas de activacion porque el redondeo de activaciones penalizaba demasiado la precision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. Tampoco se detallan innovaciones de arquitectura del modelo original mas alla de la etiqueta `gemma4_unified` y su naturaleza multimodal image-text-to-text.

## Capacidades

- Generacion de texto conversacional a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Procesamiento multimodal: acepta imagenes junto con texto como entrada.
- Conversacion multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Asistente multimodal en produccion con requisitos de memoria ajustados: el checkpoint de 8,25 GB cabe en una H200 con vLLM y permite servir conversaciones con imagenes y hasta 32.768 tokens de contexto, reduciendo el coste de VRAM frente al BF16 de 23,92 GB.
- Analisis de documentos con imagenes: preguntas y respuestas sobre capturas, diagramas o paginas escaneadas combinadas con texto largo, aprovechando la ventana de 32.768 tokens.
- Atencion al cliente con soporte visual: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta imagenes (por ejemplo, capturas de error) y mantener el contexto de la sesion.
- Evaluacion de calidad de cuantizacion en pipelines internos: el repositorio publica metricas de KL y perplejidad frente a BF16, lo que permite usar este checkpoint como referencia para decidir entre variantes cuantizadas.
- Despliegue en entornos con GPU Hopper: el formato NVFP4 esta pensado para ejecutarse con `--quantization modelopt_fp4` en vLLM sobre H200, adecuado para servicios con presupuesto de VRAM limitado.
- Prototipado de aplicaciones image-text-to-text: al cargarse con transformers y safetensors, sirve para validar flujos multimodales antes de pasar a un despliegue con vLLM.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente al modelo BF16, evaluadas con vLLM 0.35.0 en una NVIDIA H200:

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano | 8,25 GB | 23,92 GB |
| KL WikiText-2 (80 ventanas de 512 tokens) | 0,70298 | - |
| KL Chat (39 ventanas) | 0,52585 | - |
| KL Held-out (40 ventanas) | 0,88167 | - |
| KL media | 0,70350 | - |
| Top-1 agreement | 69,40 % | - |
| Respuestas correctas | 7/7 | 7/7 |
| Perplejidad sobre respuestas de chat (4.051 tokens) | 1,210 | 1,076 |
| Incremento de perplejidad sobre BF16 | +12,5 % | - |

El autor indica que otro archivo de precision mixta de mayor tamano (9,30 GB, perplejidad 1,178) obtiene mejor resultado en la prueba de perplejidad sobre chat, mientras que este archivo va por delante en divergencia KL frente a los otros cuatro archivos publicados comparados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 8,25 GB; el consumo total dependera de la cache KV y del contexto configurado, no disponible con precision.
- GPU recomendadas: NVIDIA H200, unica GPU en la que el autor ha validado el arranque con vLLM 0.35.0.
- Compatibilidad con GPU consumer: no disponible; el formato NVFP4 requiere soporte de FP4 en hardware, no confirmado para tarjetas consumer en la informacion proporcionada.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando de ejemplo: `vllm serve Xylolabs/gemma-4-12B-it-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --max-num-batched-tokens 4096`); carga con transformers y safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Perplejidad en chat | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Xylolabs/gemma-4-12B-it-NVFP4 | 8,25 GB | 32.768 tokens | 1,210 (+12,5 % sobre BF16) | apache-2.0 | Hugging Face |
| google/gemma-4-12B-it (BF16) | 23,92 GB | no disponible | 1,076 | no disponible | Hugging Face |
| Archivo de precision mixta de otro publicador (sin identificar) | 9,30 GB | no disponible | 1,178 | no disponible | no disponible |

El autor menciona otros cuatro archivos cuantizados publicados con los que compara en divergencia KL, pero no se detallan sus identificadores ni sus cifras en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: +12,5 % de perplejidad sobre las respuestas de chat del modelo BF16 y un 69,40 % de acuerdo top-1.
- El autor advierte de que, en texto plano, incluso el modelo BF16 tiene perplejidades en el orden de miles, por lo que esa metrica dice poco sobre la calidad del modelo de chat.
- La version anterior del archivo no arrancaba en versiones actuales de vLLM porque la lista de capas sin cuantizar omitia las capas de vision; conviene usar la revision actualizada del 23 de diciembre de 2026.
- El despliegue validado requiere vLLM 0.35.0 y una NVIDIA H200; no hay datos de compatibilidad con otras GPU ni con llama.cpp, Ollama o TGI.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia apache-2.0 declarada por el publicador; deben revisarse tambien los terminos del modelo base google/gemma-4-12B-it, cuyo regimen de licencia no se detalla en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4/blob/main/accuracy-by-size.csv
