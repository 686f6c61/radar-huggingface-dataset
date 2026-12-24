# Xylolabs/Mistral-7B-v0.3-MLX-4bit

## Resumen

Xylolabs/Mistral-7B-v0.3-MLX-4bit es una cuantizacion a 4 bits del modelo base Mistral-7B-v0.3 de Mistral AI, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo resuelve el problema de desplegar un LLM de 7.000 millones de parametros en equipos con memoria unificada limitada: los pesos ocupan 4,203 GB, lo que permite inferencia local en Mac con 32K de contexto.

Se trata de una variante derivada del transformer decoder-only denso de Mistral 7B v0.3 (ventana de contexto de 32.768 tokens y vocabulario ampliado respecto a v0.2). Al ser una cuantizacion post-entrenamiento, no incorpora cambios de arquitectura, sino una reduccion de precision de BF16 a 4 bits con calibracion verosimilmente por destilacion de pesos. Su relevancia practica radica en la publicacion de metricas de degradacion (KL divergence y top-1 agreement frente a la referencia BF16), poco frecuentes en cuantizaciones comunitarias.

La ficha se apoya en los datos de la model card; los campos no documentados se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Mistral-7B-v0.3) |
| Parametros totales | 7.000 millones (modelo base; recuento sin verificar en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K, segun model card) |
| Tipos de cuantizacion | 4 bits, por debajo de 4,5 bpw (variantes 3, 6 y 8 bits del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Mistral-7B-v0.3: un transformer decoder-only denso con 7.000 millones de parametros, atencion agrupada por consultas (GQA), ventana de contexto de 32.768 tokens y tokenizador SentencePiece con vocabulario ampliado respecto a v0.2. No emplea mezcla de expertos ni atencion lineal.

El entrenamiento original (datos, numero de tokens, uso de SFT o DPO) corresponde a Mistral AI y no se detalla en la informacion disponible. La contribucion de Xylolabs es la cuantizacion a 4 bits: pesos cuantizados en safetensors compatibles con MLX, versionados como evolucion de pesos BF16. La model card publica metricas de fidelidad (KL divergence y top-1 agreement) frente a la referencia BF16 en WikiText-2, en un conjunto de Chat y en un conjunto held-out.

## Capacidades

- Generacion de texto autocompletado y por instrucciones, al estilo de un modelo base (no instruct).
- Razonamiento y generacion de codigo en el rango esperable para Mistral-7B-v0.3, sin benchmarks publicados en el repo.
- Ventana de contexto de 32.768 tokens para documentos largos y conversaciones extensas.
- Compatibilidad nativa con MLX y `mlx-lm` en Apple Silicon.
- Soporte de tool calling, agentes, thinking mode, vision o audio: no disponible en la informacion del repo (son capacidades del modelo base, no documentadas aqui).
- Capacidades multilingues: no disponible (no se listan idiomas).

## Casos de uso

- Inferencia local en Mac: ejecucion de Mistral 7B en 4,2 GB de pesos con `mlx_lm.generate` en Apple Silicon, ideal para desarrolladores sin GPU NVIDIA.
- Prototipado de aplicaciones de texto en portatiles: pruebas de prompts y pipelines de generacion sin depender de la nube.
- Resumen de documentos largos: la ventana de 32K permite procesar articulos o informes completos en un solo pase.
- Asistencia de codigo local en entornos con memoria limitada: autocompletado y explicacion de fragmentos usando el formato MLX.
- Procesos de anonimizacion o extraccion sobre texto en local para cumplir requisitos de privacidad, al no requerir envio de datos a terceros.
- Generacion offline en entornos air-gapped o embarcados Mac, aprovechando la licencia Apache-2.0 para uso comercial.
- Evaluacion de degradacion por cuantizacion: su tabla de KL/top-1 sirve para elegir el nivel 3/4/6/8 bits segun la memoria disponible.

## Benchmarks y rendimiento

Datos publicados en la model card (referencia BF16; KL divergence y top-1 agreement):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (este modelo) | 4,203 | 0,017594 | 93,20 % | 0,012895 | 94,82 % | 0,016213 | 93,12 % | - |
| MLX 6-bit | 6,070 | 0,001082 | 98,26 % | 0,000843 | 98,76 % | 0,000899 | 98,35 % | 6/7 |
| MLX 8-bit | 7,701 | 0,000534 | 98,74 % | 0,000475 | 99,06 % | 0,000659 | 98,86 % | - |
| MLX 3-bit | 3,528 | 0,057627 | 89,64 % | 0,044853 | 90,94 % | 0,040110 | 90,55 % | 7/7 |

No se publican MMLU, HumanEval, GSM8K ni comparaciones frente a modelos externos en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos: 4,203 GB en 4 bits; el repo ocupa 4,2 GB.
- Apple Silicon: la model card recomienda este fichero para Mac con memoria unificada de 128, 256 o 512 GB, ventana de 32K.
- GPU NVIDIA o AMD: no aplica; el formato MLX no es compatible con CUDA.
- Opciones de despliegue: `mlx-lm` sobre MLX (unico soportado documentado). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-MLX-4bit | 7B (base) | 32K | 4 bits (4,203 GB) | Apache-2.0 | Hugging Face, MLX |
| Xylolabs/Mistral-7B-v0.3-MLX-6bit | 7B | 32K | 6 bits (6,070 GB) | Apache-2.0 | Hugging Face, MLX |
| Xylolabs/Mistral-7B-v0.3-MLX-8bit | 7B | 32K | 8 bits (7,701 GB) | Apache-2.0 | Hugging Face, MLX |
| mistralai/Mistral-7B-v0.3 | 7B | 32K | BF16 | Apache-2.0 | Hugging Face |

Alternativas de cuantizacion GGUF para otros runtimes no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no esta alineado para seguir instrucciones ni para chat conversacional sin ajuste posterior.
- Degradacion notable frente a BF16: KL de 0,017594 y top-1 del 93,20 % en WikiText-2; inferior a 6 y 8 bits (top-1 98,26 % y 98,74 %).
- Riesgo de alucinacion inherente a un modelo de 7B sin verificar en benchmarks de conocimiento.
- Compatible solo con MLX/Apple Silicon; no ejecuta en CUDA ni con runtimes GGUF.
- Idiomas soportados no documentados en el repo; la referencia a Mistral-7B-v0.3 sugiere multilingue, pero no esta verificado aqui.
- Licencia Apache-2.0 permite uso comercial; los cambios deben documentarse segun `NOTICE`.
- Recuento de parametros sin verificar y ausencia de benchmarks estandar (MMLU, HumanEval) en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-4bit/
- MLX-LM: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repo de assets/noticias: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 8 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
