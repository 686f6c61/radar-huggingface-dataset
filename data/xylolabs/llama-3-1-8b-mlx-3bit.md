# Xylolabs/Llama-3.1-8B-MLX-3bit

## Resumen

Llama-3.1-8B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs. El modelo base es el transformer autorregresivo de Meta de 8.030 millones de parametros, con atencion de consultas agrupadas (GQA) y una ventana de contexto de 128.000 tokens. Esta version reduce el peso de los pesos a 4,16 GB, lo que permite ejecutar el modelo en equipos Apple Silicon con memoria unificada limitada.

La relevancia de esta publicacion radica en su documentacion de precision: el autor reporta metricas de divergencia KL frente a una referencia BF16 completa en GPU (control de auto-KL de 0,000000), con valores de 0,129544 en WikiText-2 y 0,075244 en un conjunto de chat. Es una cuantizacion agresiva, por debajo de 4,5 bits por peso, pensada explicitamente para entornos con restricciones de memoria, no para maxima fidelidad.

El modelo conserva la licencia Llama 3.1 Community License y esta orientado a generacion de texto y casos de chat multilingue. No se trata de un modelo nuevo, sino de una conversion de pesos que mantiene las capacidades del original a costa de una perdida medible de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con GQA (optimized transformer architecture) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | 3 bits (MLX); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (modelo base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer autorregresivo con Grouped-Query Attention para mejorar la escalabilidad en inferencia. El modelo base fue entrenado por Meta sobre mas de 15 billones de tokens de una mezcla nueva de datos publicos en linea, con corte de conocimiento en diciembre de 2023. Las versiones instruction-tuned emplean supervision fine-tuning (SFT) y RLHF para alinear el comportamiento con preferencias humanas de utilidad y seguridad.

Esta publicacion concreta no reentrena el modelo: aplica un esquema de cuantizacion propietario de Xylolabs (referenciado en su repositorio tensix-bfp-gptq) sobre los pesos originales (commit d04e592bb4f6) y los empaqueta para MLX. La innovacion tecnica destacable es la evaluacion de fidelidad: el autor mide divergencia KL y acuerdo top-1 frente a una referencia BF16 en GPU completa, con un control de auto-KL de 0,000000, lo que permite cuantificar la perdida introducida por la cuantizacion. No se documentan tecnicas de decodificacion especulativa ni atencion lineal en esta conversion.

## Capacidades

- Generacion de texto y conversacion multilingue en los ocho idiomas del modelo base.
- Razonamiento y respuesta a instrucciones heredados del modelo instruction-tuned de Llama 3.1.
- Generacion de codigo y matematicas, con soporte de texto y codigo como salida.
- Soporte de tool calling y function calling propio de Llama 3.1 (segun la documentacion del modelo base).
- Capacidad de razonamiento multi-paso y uso en agentes, limitada por la perdida de precision de la cuantizacion a 3 bits.
- Manejo de contextos largos de hasta 128.000 tokens, aunque la fidelidad en contextos largos no se evalua especificamente en la model card.
- No incluye vision ni audio: es un modelo solo de texto.

## Casos de uso

- Inferencia local en Apple Silicon: el tamano de 4,16 GB permite cargar el modelo en Macs con 8-16 GB de memoria unificada usando MLX, algo inviable con la version BF16 de 16 GB.
- Prototipado rapido en portatiles: desarrolladores que necesitan un asistente de chat funcional sin GPU dedicada pueden iterar sobre prompts y flujos conversacionales con este checkpoint.
- Generacion de texto en lotes con restricciones de memoria: el bajo peso por peso reduce el coste de memoria en pipelines de generacion masiva donde la fidelidad exacta no es critica.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten al investigador medir el compromiso entre tamano y calidad frente a las variantes de 4, 6 y 8 bits del mismo autor.
- Educacion y experimentacion: util para estudiar el impacto de la cuantizacion agresiva en tareas de razonamiento y chat, con una referencia BF16 documentada.
- Asistentes de chat de baja criticidad: conversaciones multi-turno donde un acuerdo top-1 del 85-88 % frente a BF16 es aceptable, como borradores o resumenes informales.

## Benchmarks y rendimiento

Metricas de fidelidad reportadas por el autor frente a la referencia BF16 completa en GPU (control de auto-KL de 0,000000):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 4,16 GB | 0,129544 | 85,14 % | 0,075244 | 88,33 % | 0,102968 | 83,92 % | 6/7 |
| MLX 4-bit | 4,64 GB | 0,038611 | 90,68 % | 0,024559 | 92,86 % | 0,027745 | 90,04 % | no disponible |
| MLX 6-bit | 6,90 GB | 0,002927 | 97,12 % | 0,001657 | 97,94 % | 0,002140 | 97,20 % | 6/7 |
| MLX 8-bit | 8,54 GB | 0,000621 | 98,10 % | 0,000415 | 98,69 % | 0,000571 | 98,10 % | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 4,2 GB para los pesos en 3 bits; el uso real en MLX depende de la longitud de contexto y del cache KV, que puede crecer de forma notable con contextos largos.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4). No es un formato nativo para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 8 GB o superior; en GPUs NVIDIA consumer requeriria conversion a otro formato (GGUF, GPTQ, etc.), no incluida en este repo.
- Opciones de despliegue: runtime MLX (mlx-lm) en macOS. No se proporcionan pesos GGUF ni plantillas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Formato |
|---|---|---:|---|---:|---|---|
| Xylolabs Llama-3.1-8B-MLX-3bit | 8,03 B | 128k | 3 bits | 4,16 GB | Llama 3.1 | MLX safetensors |
| Xylolabs Llama-3.1-8B-MLX-4bit | 8,03 B | 128k | 4 bits | 4,64 GB | Llama 3.1 | MLX safetensors |
| Xylolabs Llama-3.1-8B-MLX-8bit | 8,03 B | 128k | 8 bits | 8,54 GB | Llama 3.1 | MLX safetensors |
| meta-llama/Llama-3.1-8B (BF16) | 8,03 B | 128k | 16 bits | ~16 GB | Llama 3.1 | safetensors |

La comparativa directa mas relevante es con las otras cuantizaciones del mismo autor: la variante de 4 bits ofrece un acuerdo top-1 de 90-93 % con solo 0,48 GB mas, mientras que la de 3 bits prioriza el ahorro de memoria a costa de una perdida de fidelidad notablemente mayor. No se dispone de datos de benchmarks estandar para comparar con alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision medible: el acuerdo top-1 frente a BF16 cae al 83,92-88,33 %, con divergencia KL de 0,075-0,130; no es adecuada para tareas que exijan alta fidelidad.
- Cuantizacion por debajo de 4,5 bits por peso: el propio autor la describe como opcion para entornos con memoria limitada, no como sustituta de la version completa.
- Riesgo de alucinacion incrementado respecto al modelo base por la perdida de fidelidad en la distribucion de tokens.
- Sesgos: hereda los sesgos del dataset de entrenamiento de Llama 3.1, sin documentacion adicional en esta conversion.
- Limitaciones de contexto: aunque el modelo base soporta 128k tokens, la fidelidad en contextos largos no se evalua en la model card y puede degradarse mas que en BF16.
- Restricciones de licencia: Llama 3.1 Community License con Acceptable Use Policy; el uso comercial esta permitido bajo los terminos de dicha licencia, que incluye obligaciones de atribucion y restricciones de uso.
- Dependencia de plataforma: el formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni soporte para ecosistemas CUDA documentados en este repo.
- Modelo estatico con corte de conocimiento en diciembre de 2023; no incorpora informacion posterior.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante 4 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio Llama 3: https://github.com/meta-llama/llama3
- Recetas Llama: https://github.com/meta-llama/llama-recipes
- Paper referenciado (arxiv:2204.05149): https://arxiv.org/abs/2204.05149
