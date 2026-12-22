# Twu31/Gemma-4-31B-it-Ascend-W8A8-BF16

## Resumen

Gemma-4-31B-it-Ascend-W8A8-BF16 es un checkpoint cuantizado en precision mixta W8A8 (activaciones y pesos en INT8) con proyecciones selectivas mantenidas en BF16, derivado del modelo multimodal google/gemma-4-31B-it. Lo publica el usuario Twu31 en Hugging Face y esta disenado especificamente para ejecutarse en aceleradores Ascend 910B/910B2 mediante vLLM-Ascend, con el objetivo de servir chat de texto e imagen en un unico NPU de 64 GB sin offload a CPU.

La aportacion principal no es una receta de cuantizacion generica, sino un proceso de seleccion por capas: el autor midio que proyecciones introducian mayor error al cuantizarse y restauro las 39 mas criticas a BF16 dentro de un presupuesto de memoria fijo. El resultado ocupa 34,03 GiB de memoria de modelo (35,76 GB de descarga) y reporta una tasa de decodificacion en caliente de 26,10 tok/s con 16.128 tokens de entrada.

Es relevante ahora porque demuestra que, en hardware Ascend, una cuantizacion selectiva bien calibrada puede superar a las recetas oficiales de msModelSlim en fidelidad al modelo BF16, con un coste de memoria y latencia acotado y medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base google/gemma-4-31B-it; multimodal texto-imagen) |
| Parametros totales | 31B (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (limite de servicio configurado en las pruebas; no se especifica el maximo nativo del base) |
| Tipos de cuantizacion | W8A8 dinamico (INT8 en pesos y activaciones) con 39 proyecciones selectivas en BF16; KV cache en BF16 |
| Idiomas soportados | no disponibles oficialmente; evaluado en chino, ingles, japones y espanol sobre MGSM-Rev2 |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, layout AscendV1 |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base google/gemma-4-31B-it, un modelo multimodal de 31.000 millones de parametros con torre de vision intacta y pipeline image-text-to-text. No se proporciona en la informacion disponible detalle sobre el tipo de transformer, la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica de este repositorio esta en el proceso de cuantizacion post-entrenamiento. El autor ejecuto un analisis capa por capa midiendo el error de cuantizacion de cada proyeccion, y despues selecciono que 39 proyecciones mantener en BF16 bajo una restriccion de memoria fija. La receta se valida con metricas de fidelidad frente a una referencia BF16 capa por capa: top-1 exacto sobre 1.672 posiciones de respuesta, top-5 con empates en frontera, y divergencia KL media sobre el vocabulario completo en nats. El checkpoint se exporta en layout AscendV1 y se carga con `--quantization ascend` en vLLM-Ascend.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat y control de modo razonamiento mediante `chat_template_kwargs` (`enable_thinking`).
- Comprension de imagen: el pipeline es image-text-to-text y la torre de vision se conserva sin cuantizar; el servidor admite peticiones con una imagen por prompt (`--limit-mm-per-prompt '{"image":1,"video":0}'`).
- Razonamiento matematico de respuesta corta: evaluado en MGSM-Rev2 con decodificacion greedy y respuesta numerica en 16 tokens.
- Multilingue en la practica: se reportan resultados en chino, ingles, japones y espanol, aunque no hay lista oficial de idiomas soportados.
- Servicio via API compatible con OpenAI (`/v1/chat/completions`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni video (el video esta explicitamente deshabilitado en la configuracion de ejemplo).

## Casos de uso

- Servicio de chat multimodal en un unico NPU Ascend 910B2: el checkpoint cabe en 34,03 GiB de memoria de modelo y sirve texto e imagen con una sola instancia vLLM-Ascend, sin offload a CPU, lo que simplifica el despliegue en entornos con un solo acelerador de 64 GB.
- Atencion al cliente con entrada de imagen: al mantener la torre de vision intacta, permite clasificar capturas, tickets o documentos escaneados y responder en el mismo turno conversacional dentro de la ventana de 16.384 tokens.
- Razonamiento matematico en produccion ligera: los resultados en MGSM-Rev2 (458/712 respuestas correctas en modo sin razonamiento explicito) lo hacen adecuado para calculos de respuesta corta con decodificacion greedy y baja temperatura.
- Sustitucion de checkpoints W8A8 estandar en infraestructura Ascend existente: al usar el mismo layout AscendV1 y el flag `--quantization ascend`, se puede desplegar sobre un entorno vLLM-Ascend ya operativo cambiando solo el directorio de pesos.
- Evaluacion comparativa de recetas de cuantizacion: el repositorio documenta metodologia reproducible (top-1, top-5, KL, aciertos) que sirve como referencia para calibrar otras recetas en hardware Ascend.
- Despliegue con presupuesto de memoria ajustado: con `--gpu-memory-utilization 0.88`, `--max-num-seqs 1` y `--max-num-batched-tokens 2048` el autor demuestra un perfil de servicio de baja concurrencia y latencia predecible, util para prototipos y entornos de desarrollo.

## Benchmarks y rendimiento

Evaluacion sobre 712 prompts de matematicas multilingues retenidos (MGSM-Rev2), decodificacion greedy, sin modo razonamiento, respuesta numerica en 16 tokens:

| Checkpoint W8A8 | Top-1 vs BF16 | Top-5 hit | KL | Respuestas correctas | Memoria modelo (GiB) |
|---|---:|---:|---:|---:|---:|
| Receta Ascend reproducida | 83,97% | 98,09% | 0,6962 | 426/712 (59,83%) | 32,27 |
| W8A8 de la comunidad (ulyansobin) | 82,60% | 98,44% | 0,7434 | 436/712 (61,24%) | 32,27 |
| Baseline propio, misma cobertura que Ascend | 83,31% | 98,27% | 0,7012 | 430/712 (60,39%) | 32,27 |
| Baseline con toda la atencion global en BF16 | 85,94% | 98,86% | 0,6101 | 433/712 (60,81%) | 34,12 |
| Selective BF16 (esta release) | 88,64% | 98,98% | 0,4720 | 458/712 (64,33%) | 34,03 |

Desglose por idioma sobre 178 problemas por idioma:

| Correctas sobre 178 | Chino | Ingles | Japones | Espanol |
|---|---:|---:|---:|---:|
| Receta Ascend reproducida | 103 | 110 | 99 | 114 |
| W8A8 de la comunidad | 107 | 110 | 105 | 114 |
| Selective BF16 | 108 | 125 | 103 | 122 |

La mejora frente a la reproduccion de la receta Ascend es de 4,49 puntos porcentuales (intervalo bootstrap pareado del 95%: +1,54 a +7,72). Frente al checkpoint de la comunidad, la mayor parte de la ganancia procede de ingles y espanol; el chino mejora en una respuesta y el japones empeora en dos. El propio autor advierte que se trata de una unica tarea de matematicas de respuesta corta, con calibracion y evaluacion extraidas del mismo dataset, y que las mejoras en razonamiento general, codigo y chino mas amplio no estan verificadas.

Rendimiento de servicio (un 910B2, un solo stream, cache KV en BF16, captura de grafo, presupuesto de memoria del 88%): 26,10 tok/s en decodificacion en caliente con 16.128 tokens de entrada; el coste frente a la receta Ascend es de 1,76 GiB adicionales de memoria y un 3,2% menos de velocidad de decodificacion.

## Requisitos de hardware

- Un unico NPU Ascend 910B2 de 64 GB; el checkpoint ocupa 34,03 GiB de memoria de modelo y la descarga pesa 35,76 GB.
- No cabe en GPU de consumo: 34 GiB de pesos en INT8/BF16 mixto excede cualquier RTX 4090 (24 GB) o RTX 5090.
- No se documenta ejecucion en A100/H100; el layout AscendV1 y la carga con `--quantization ascend` estan orientados a vLLM-Ascend.
- Entorno probado: Linux ARM64, PyTorch 2.10.0, torch_npu 2.10.0.post7, Transformers 5.19.0, vLLM 0.32.0 y vLLM-Ascend 0.32.0rc1.
- Opciones de despliegue: vLLM-Ascend con `--tensor-parallel-size 1 --data-parallel-size 1 --dtype bfloat16 --quantization ascend --gpu-memory-utilization 0.88 --max-model-len 16384 --max-num-seqs 1 --max-num-batched-tokens 2048 --no-enable-prefix-caching`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26,10 tok/s en decodificacion en caliente con 16.128 tokens de entrada, un solo stream; no se publican datos de concurrencia ni de prefill.
- Advertencia operativa: mantener activa la ruta de vision incluso para peticiones de solo texto; en la build probada, `--language-model-only` fallaba durante la inicializacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-Ascend-W8A8-BF16 (este) | 31B | 16.384 en servicio | W8A8 + 39 proyecciones BF16 | apache-2.0 | Hugging Face, layout AscendV1 |
| Receta oficial msModelSlim W8A8 para Gemma 4 | 31B | no disponible | W8A8 completa | apache-2.0 (base) | Repositorio Ascend/msmodelslim |
| ulyansobin/gemma-4-31B-it-w8a8 | 31B | no disponible | W8A8 completa | no disponible | ModelScope |
| google/gemma-4-31B-it (BF16) | 31B | no disponible | BF16 sin cuantizar | apache-2.0 | Hugging Face |

Frente a las dos alternativas W8A8, este checkpoint obtiene mayor fidelidad al BF16 (88,64% top-1 frente a 83,97% y 82,60%) y mas respuestas correctas (458 frente a 426 y 436), a cambio de 1,76 GiB adicionales de memoria y un 3,2% menos de velocidad de decodificacion. Frente al modelo base en BF16, reduce el peso a 35,76 GB de descarga y permite ejecucion en un unico NPU de 64 GB.

## Limitaciones y advertencias

- La evaluacion se limita a una unica tarea de matematicas de respuesta corta (MGSM-Rev2) con calibracion y evaluacion del mismo dataset; las mejoras en razonamiento general, codigo y chino no estan verificadas.
- En japones el checkpoint selective BF16 empeora frente al W8A8 de la comunidad (103 frente a 105 respuestas correctas sobre 178).
- No hay lista oficial de idiomas soportados; el multilingue se infiere de la evaluacion en cuatro idiomas.
- Riesgo de alucinacion no medido en la informacion disponible; el modelo es de 31B y no se publican datos de factuality ni de calibracion de confianza.
- Sesgos conocidos no documentados.
- El checkpoint esta atado al ecosistema Ascend: layout AscendV1, vLLM-Ascend y `--quantization ascend`; no es portable directamente a GPUs NVIDIA sin reconversion.
- `--language-model-only` falla en la build probada, lo que obliga a reservar memoria para la torre de vision aunque solo se sirva texto.
- Concurrencia muy limitada en la configuracion de referencia (`--max-num-seqs 1`), pensada para un solo stream.
- La licencia apache-2.0 se declara en la model card, pero conviene verificar las condiciones de uso del modelo base google/gemma-4-31B-it antes de un despliegue comercial.
- Repositorio con 16 descargas y 0 likes: no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Gemma-4-31B-it-Ascend-W8A8-BF16
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Receta oficial msModelSlim para Gemma 4 (W8A8): https://github.com/Ascend/msmodelslim/blob/b5b155ddaac04cf2262ec7a076fbcec5323f8227/lab_practice/gemma4/gemma4_w8a8.yaml
- Ejemplo multimodal Gemma 4 en msModelSlim: https://github.com/Ascend/msmodelslim/blob/b5b155ddaac04cf2262ec7a076fbcec5323f8227/example/multimodal_vlm/Gemma4/README.md
- Checkpoint W8A8 de la comunidad: https://www.modelscope.cn/models/ulyansobin/gemma-4-31B-it-w8a8
- Dataset MGSM-Rev2: https://github.com/google-research-datasets/MGSM-Rev2/tree/5f091edeae66ebc605ac4f98dca07a6c345f0060
