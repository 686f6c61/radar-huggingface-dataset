# Xylolabs/Mistral-7B-v0.3-MLX-3bit

## Resumen

Mistral-7B-v0.3-MLX-3bit es una version cuantizada a 3 bits del modelo base Mistral-7B-v0.3, publicada por Xylolabs en formato MLX para ejecucion en hardware de Apple (Apple Silicon). El modelo original, desarrollado por Mistral AI, es un transformer decoder-only de 7.300 millones de parametros con una longitud de contexto de 32.000 tokens y un vocabulario extendido de 32.768 tokens respecto a la version v0.2.

La relevancia de esta variante radica en su reduccion de huella de memoria: el repositorio ocupa 3,5 GB, lo que permite ejecutar un modelo de 7B en equipos con memoria unificada limitada. La cuantizacion a 3 bits introduce una perdida medible de fidelidad respecto al modelo en BF16 (KL de 0,0576 en WikiText-2 y 89,64 % de acuerdo top-1), por lo que esta pensada para escenarios con restricciones severas de memoria mas que para maxima precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) |
| Parametros totales | 7.300 millones (modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (heredada de Mistral-7B-v0.3) |
| Tipos de cuantizacion | 3 bits (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-v0.3, un transformer decoder-only de 7.300 millones de parametros con atencion de ventana deslizante (sliding window attention) y atencion agrupada por consultas (GQA). La version v0.3 amplia el vocabulario del tokenizador a 32.768 tokens respecto a v0.2. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

Esta variante concreta es una conversion y cuantizacion a 3 bits del checkpoint `caa1feb0e54d` de Mistral-7B-v0.3, realizada con MLX. El autor publica metricas de fidelidad frente a la referencia en BF16: divergencia KL y acuerdo top-1 en WikiText-2, un conjunto de chat y un conjunto held-out. No se documenta el metodo exacto de cuantizacion (por ejemplo, si es GPTQ, AWQ o cuantizacion uniforme de MLX) mas alla de la referencia al repositorio `tensix-bfp-gptq` en los enlaces de la model card.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (idiomas no documentados en la ficha).
- Razonamiento y respuesta a instrucciones basicas, aunque el modelo base no es un modelo instruct ajustado.
- Generacion de codigo y matematicas a nivel de modelo base de 7B.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso nativo.
- No se documenta modo thinking ni etiquetas think.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Ejecucion optimizada en Apple Silicon mediante la libreria MLX y `mlx-lm`.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el modelo ocupa 3,5 GB en disco y permite ejecutar un 7B en equipos Apple Silicon de 8-16 GB de RAM unificada, donde una version en BF16 (unos 14 GB) no cabria.
- Prototipado rapido de aplicaciones de generacion de texto en desarrollo: gracias a su baja huella de memoria, se puede cargar y descargar rapidamente en portatiles para pruebas de prompts y pipelines.
- Generacion de texto offline en entornos sin GPU dedicada: al ejecutarse sobre MLX en CPU/GPU integrada de Apple, es adecuado para herramientas de escritorio que no dependen de servicios en la nube.
- Experimentacion educativa con cuantizacion: sirve para comparar el impacto de la cuantizacion a 3 bits frente a 4, 6 y 8 bits usando las metricas KL y top-1 publicadas por el autor.
- Clasificacion y etiquetado de texto por lotes en local: para tareas de procesamiento de documentos donde la precision absoluta no es critica y prima el coste cero de infraestructura.
- Base para fine-tuning ligero o evaluacion de tecnicas de compresion: al estar bajo licencia Apache 2.0, puede usarse como punto de partida para experimentos de adaptacion con LoRA en entornos Apple.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia en BF16 publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,53 GB | 0,057627 | 89,64 % | 0,044853 | 90,94 % | 0,040110 | 90,55 % | 7/7 |
| Xylolabs MLX 4-bit | 4,20 GB | 0,017594 | 93,20 % | 0,012895 | 94,82 % | 0,016213 | 93,12 % | no disponible |
| Xylolabs MLX 6-bit | 6,07 GB | 0,001082 | 98,26 % | 0,000843 | 98,76 % | 0,000899 | 98,35 % | 6/7 |
| Xylolabs MLX 8-bit | 7,70 GB | 0,000534 | 98,74 % | 0,000475 | 99,06 % | 0,000659 | 98,86 % | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 3,5-4 GB para los pesos en 3 bits mas el overhead del runtime MLX y la cache KV.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con memoria unificada suficiente; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en consumer GPU de Apple con 8 GB o mas de memoria unificada. No es directamente ejecutable en GPU NVIDIA sin reconversion a otro formato (GGUF, GPTQ, etc.).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y el runtime MLX de Apple. No se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Precision relativa |
|---|---|---|---|---|---|---|
| Xylolabs Mistral-7B-v0.3 MLX 3-bit | 7,3B | 32K | MLX safetensors | 3,53 GB | Apache 2.0 | 89,64 % top-1 (WikiText-2) |
| Xylolabs Mistral-7B-v0.3 MLX 4-bit | 7,3B | 32K | MLX safetensors | 4,20 GB | Apache 2.0 | 93,20 % top-1 |
| Xylolabs Mistral-7B-v0.3 MLX 8-bit | 7,3B | 32K | MLX safetensors | 7,70 GB | Apache 2.0 | 98,74 % top-1 |
| mistralai/Mistral-7B-v0.3 (BF16) | 7,3B | 32K | safetensors | no disponible | Apache 2.0 | referencia |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: 89,64 % de acuerdo top-1 en WikiText-2 frente al 98,74 % de la version 8-bit, con un KL de 0,0576. El propio autor la describe como "for memory-limited use".
- El modelo base no es un modelo instruct ni tiene mecanismos de moderacion; no se recomienda su uso directo en produccion sin ajuste y filtros adicionales.
- Riesgo de alucinacion inherente a un modelo base de 7B sin alineamiento.
- Idiomas soportados no documentados en la ficha; el modelo base esta orientado principalmente al ingles.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable directamente a ecosistemas NVIDIA o CUDA.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion.
- El recuento de parametros del repositorio figura como "sin verificar" en la metadata de Hugging Face.
- No hay datos de latencia, throughput ni benchmarks estandar publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio mistral-inference: https://github.com/mistralai/mistral-inference
