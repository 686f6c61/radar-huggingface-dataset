# Xylolabs/Nemotron-3-Nano-4B-NVFP4

## Resumen

Nemotron-3-Nano-4B-NVFP4 es una cuantizacion en NVFP4 (4 bits, formato de punto flotante de NVIDIA) del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs. El modelo base es un SLM (small language model) desarrollado por NVIDIA desde cero, disenado como modelo unificado para tareas de razonamiento y no razonamiento, que genera una traza de razonamiento antes de la respuesta final y permite controlar ese comportamiento mediante el system prompt.

La relevancia de esta version cuantizada es la reduccion de huella: pasa de 7,95 GB en BF16 a 4,09 GB en NVFP4, manteniendo divergencia KL media de 0,01253 frente al original (94,39% de acuerdo top-1) con pesos y activaciones en W4A16, y 0,03650 (90,17%) en W4A4. Las capas de atencion y Mamba 11, 12, 16, 17, 23, 24, 31 y 32, todas las convoluciones, los embeddings y `lm_head` permanecen en BF16.

El modelo base emplea una arquitectura hibrida con predominio de capas Mamba-2 y MLP, y solo cuatro capas de atencion. Fue comprimido desde NVIDIA-Nemotron-Nano-9B-v2 mediante el framework Nemotron Elastic. La fecha de corte de los datos de preentrenamiento es septiembre de 2024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 + MLP con 4 capas de atencion (familia Nemotron-H) |
| Parametros totales | 4B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4) sobre capas seleccionadas; BF16 en atencion, Mamba 11/12/16/17/23/24/31/32, convoluciones, embeddings y lm_head |
| Idiomas soportados | Ingles (unico idioma soportado segun la model card del base) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (repo de 4,1 GB) |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 es un transformer hibrido de la familia Nemotron-H: la mayor parte de las capas son Mamba-2 y MLP, con solo cuatro capas de atencion intercaladas. Esta combinacion reduce el coste de atencion cuadratica en contextos largos y es la razon por la que el modelo necesita un bloque de cache Mamba por secuencia en vLLM. El modelo fue entrenado desde cero por NVIDIA (diciembre de 2025 - enero de 2026) con datos de preentrenamiento con corte en septiembre de 2024, y posteriormente comprimido desde el modelo mayor NVIDIA-Nemotron-Nano-9B-v2 usando el framework Nemotron Elastic (paper arXiv 2511.16664).

El modelo esta disenado como modelo unificado de razonamiento y no razonamiento: genera primero una traza de razonamiento y luego la respuesta final, y ese comportamiento se controla mediante el system prompt. La model card del base indica que el modelo fue "improved using Qwen" y que esta listo para uso comercial. La cuantizacion NVFP4 de Xylolabs mantiene en BF16 las capas mas sensibles (atencion, ciertas capas Mamba, convoluciones, embeddings y lm_head) y cuantiza el resto, lo que explica la baja divergencia KL respecto al BF16 original.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo razonamiento (traza intermedia) y modo directo sin traza.
- Razonamiento controlable mediante system prompt: el usuario puede activar o desactivar la generacion de trazas, con ligera perdida de precision en prompts dificiles si se desactiva.
- Modelo unificado para tareas de razonamiento y no razonamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card del modelo base.
- Vision, audio u otras modalidades: no disponible (modelo de texto).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y con vLLM mediante `--quantization modelopt_fp4`.

## Casos de uso

- Asistente conversacional en ingles con modo razonamiento: el modelo puede generar una traza de razonamiento antes de responder, lo que mejora la calidad en preguntas complejas; el system prompt permite desactivar la traza para respuestas mas rapidas y directas.
- Despliegue en GPU de gama alta con vLLM: con 4,09 GB de pesos en NVFP4 y el comando `vllm serve ... --quantization modelopt_fp4 --trust-remote-code --max-num-seqs 64`, cabe holgadamente en una H200 y deja espacio para cache KV y cache Mamba, permitiendo servir decenas de secuencias en paralelo.
- Inferencia en equipos compactos tipo NVIDIA DGX Spark: la model card reporta resultados en DGX Spark con pesos y activaciones cuantizados (perplejidad WikiText-2 de 18,6 frente a 18,0 en BF16), lo que lo hace viable en estaciones de trabajo pequenas.
- Evaluacion de cuantizacion en pipelines de investigacion: al publicar KL divergence, acuerdo top-1 y perplejidad frente al BF16 en ventanas de 512 tokens, sirve como referencia para medir el impacto de NVFP4 en modelos hibridos Mamba-Atention.
- Chat de proposito general con huella reducida: al ocupar 4,09 GB frente a 7,95 GB del BF16, es adecuado para entornos con VRAM limitada donde se prioriza el ahorro de memoria sobre la fidelidad maxima al modelo original.
- Prototipado de aplicaciones de razonamiento en ingles: el control del modo razonamiento via system prompt permite ajustar el equilibrio entre latencia y precision segun el caso de uso.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente al BF16 original (KL divergence y acuerdo top-1 sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas held-out de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 4,09 GB | 0,01069 | 0,01228 | 0,01463 | 0,01253 | 94,39% | 6/7 |
| Xylolabs NVFP4 (W4A4) | 4,09 GB | 0,03469 | 0,03355 | 0,04125 | 0,03650 | 90,17% | 6/7 |

Perplejidad servida en vLLM:

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 18,3 | 35,2 |
| BF16, NVIDIA H200 | - | 18,0 | 35,0 |
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 18,6 | 36,1 |
| BF16, NVIDIA DGX Spark | - | 18,0 | 35,0 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 4,09 GB en NVFP4; hay que anadir la cache KV y, sobre todo, un bloque de cache Mamba por secuencia en vLLM.
- GPU recomendadas: la model card indica que el comando de ejemplo arranca en vLLM 0.35.0 sobre una NVIDIA H200; tambien se reportan resultados en NVIDIA DGX Spark.
- Caveat importante de memoria: cada secuencia paralela necesita su propio bloque de cache Mamba, por lo que el valor por defecto de vLLM de 1.024 secuencias no cabe en GPUs mas pequenas; la model card sugiere `--max-num-seqs 64`.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; el modelo base es de 4B y los pesos NVFP4 son de 4,09 GB, pero no se confirma compatibilidad con GPUs consumer (NVFP4 requiere soporte de hardware NVIDIA Blackwell para el formato de 4 bits).
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --trust-remote-code`; tambien aparece la etiqueta `transformers` y `endpoints_compatible` de Hugging Face. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Nemotron-3-Nano-4B-NVFP4 | 4B (nombre) | no disponible | Mean KL 0,01253 vs BF16 (W4A16) | NVIDIA Nemotron Open Model License | Hugging Face (repo 4,1 GB) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B (nombre) | no disponible | Referencia BF16 | NVIDIA Nemotron Open Model License | Hugging Face |
| nvidia/NVIDIA-Nemotron-Nano-9B-v2 | 9B (nombre) | no disponible | Modelo padre, mayor capacidad | NVIDIA Nemotron Open Model License | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar frente a alternativas de otros fabricantes; la comparativa se limita a las variantes de la misma familia Nemotron.

## Limitaciones y advertencias

- Idioma: el modelo base solo soporta ingles; no hay soporte multilingue confirmado.
- Fecha de corte: los datos de preentrenamiento tienen corte en septiembre de 2024, por lo que el conocimiento del modelo no cubre hechos posteriores.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Modo razonamiento: desactivar la traza de razonamiento reduce la precision en prompts dificiles que requieren razonamiento.
- Restricciones de licencia: NVIDIA Nemotron Open Model License; la model card del base indica que el modelo esta listo para uso comercial, pero conviene revisar los terminos completos del acuerdo enlazado.
- Cuantizacion: la version W4A4 pierde mas fidelidad que la W4A16 (Mean KL 0,03650 frente a 0,01253; Top-1 90,17% frente a 94,39%); en DGX Spark con pesos y activaciones cuantizados la perplejidad sube de 18,0 a 18,6 en WikiText-2 y de 35,0 a 36,1 en held-out.
- Despliegue: requiere vLLM 0.35.0 o superior con `--quantization modelopt_fp4` y `--trust-remote-code`; el codigo personalizado (`custom_code`) implica ejecutar codigo remoto del repositorio.
- Memoria: el requisito de un bloque de cache Mamba por secuencia limita el numero de secuencias paralelas en GPUs pequenas.
- La cuantizacion NVFP4 depende de soporte de hardware NVIDIA para el formato de 4 bits; no se confirma funcionamiento en GPUs consumer.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Coleccion de datasets de preentrenamiento Nemotron: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Coleccion de datasets de postentrenamiento Nemotron v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Paper Nemotron Elastic: https://arxiv.org/pdf/2511.16664
- Paper Nemotron-H tech report: https://arxiv.org/abs/2504.03624
- Papers adicionales referenciados en tags: arxiv:2512.20856, arxiv:2512.20848, arxiv:2412.02595
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-NVFP4/blob/main/accuracy-by-size.csv
