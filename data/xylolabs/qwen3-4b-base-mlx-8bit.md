# Xylolabs/Qwen3-4B-Base-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-8bit es una cuantizacion en 8 bits del modelo base Qwen/Qwen3-4B-Base, empaquetada en formato MLX y safetensors para su ejecucion en Apple silicon mediante la libreria mlx-lm. El modelo original corresponde a la familia Qwen3 de Alibaba, y esta version ha sido producida por Xylolabs, que publica tambien una variante de 4 bits y graficas de divergencia KL frente a la referencia en BF16.

La ficha se centra en una cuantizacion de un modelo base de 4 mil millones de parametros con ventana de contexto de 32K segun la tabla de hardware de la model card. El modelo base no esta afinado para instrucciones, por lo que su uso principal es la generacion de texto y el ajuste posterior (fine-tuning) o la evaluacion de calidad de la cuantizacion.

Su relevancia radica en que permite ejecutar un modelo de 4B en 8 bits ocupando 4.27 GB en Mac con memoria unificada, con una fidelidad alta respecto a la referencia BF16 (KL de 0.001638 en WikiText-2 y acuerdo top-1 del 97.18%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, modelo base) |
| Parametros totales | 4B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe variante de 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-4B-Base, un transformer denso de 4 mil millones de parametros. Esta version no reentrena el modelo: aplica cuantizacion de 8 bits sobre los pesos del modelo base y los empaqueta para MLX, la libreria de Apple para ejecucion en Apple silicon. La model card indica que el modelo base es Qwen/Qwen3-4B-Base y que la relacion es "quantized".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card de esta cuantizacion solo documenta el proceso de cuantizacion y las metricas de fidelidad frente a la referencia BF16: divergencia KL de 0.001638 en WikiText-2 con acuerdo top-1 del 97.18%, y KL de 0.001325 en un conjunto held-out con acuerdo top-1 del 97.52%. El tamano del repo es de 4.3 GB y la variante de 4 bits ocupa 2.48 GB con KL de 0.024561 en WikiText-2.

## Capacidades

- Generacion de texto autoregresiva en modelos base, sin ajuste de instrucciones.
- Razonamiento y codigo heredados del modelo base Qwen3-4B-Base (no verificados en esta ficha).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling: no disponible; al ser un modelo base, no incorpora plantilla de chat ni formato de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa en un modelo base.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Evaluacion de calidad de cuantizacion: comparar la salida del modelo 8 bits frente a la referencia BF16 usando las metricas KL y top-1 publicadas, para decidir si la perdida de fidelidad es aceptable en una aplicacion concreta.
- Fine-tuning en Apple silicon: partir de los pesos cuantizados o del modelo base para ajustar tareas especificas en Mac con memoria unificada, aprovechando que el modelo base no impone un formato de chat.
- Generacion de texto offline en Mac: ejecutar `mlx_lm.generate` con prompts de continuacion para tareas de redaccion o completado en local, sin depender de la nube, con 4.3 GB de peso.
- Prototipado de pipelines de generacion: usar el modelo como base para experimentar con decodificacion, muestreo y prompts antes de pasar a un modelo ajustado a instrucciones.
- Investigacion sobre cuantizacion: emplear la variante de 8 bits y la de 4 bits del mismo autor para estudiar el compromiso entre tamano (4.27 GB frente a 2.48 GB) y fidelidad (KL 0.001638 frente a 0.024561).
- Servicio de generacion en entornos con memoria unificada de 128 GB o superior: la model card indica que el modelo esta pensado para Apple silicon con 128, 256 o 512 GB de memoria unificada y contexto de 32K.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4.27 GB | 0.001638 | 97.18% | 0.001325 | 97.52% |
| Xylolabs MLX 4-bit | 2.48 GB | 0.024561 | 91.70% | 0.019352 | 93.04% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores miden la fidelidad de la cuantizacion frente a la referencia BF16, no el rendimiento de la tarea.

## Requisitos de hardware

- VRAM estimada: 4.27 GB de pesos en 8 bits; el modelo completo en memoria requiere ademas espacio para KV cache y activaciones, no cuantificado en la model card.
- GPU recomendadas: Apple silicon con memoria unificada de 128 GB, 256 GB o 512 GB segun la tabla de la model card.
- Cabe en GPU consumer: si, en Mac con memoria unificada; no se documenta soporte para GPU NVIDIA en esta cuantizacion MLX.
- Opciones de despliegue: mlx-lm (unica libreria documentada en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto maximo documentado: 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4B | 32K | MLX safetensors 8-bit | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4B | no disponible | MLX safetensors 4-bit | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | 4B | no disponible en esta ficha | safetensors BF16 | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de otros modelos de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no un modelo ajustado a instrucciones: no responde de forma fiable a ordenes ni incorpora plantilla de chat.
- La cuantizacion de 8 bits introduce una perdida de fidelidad frente a BF16 (KL 0.001638 en WikiText-2), aunque menor que la de la variante de 4 bits.
- Los idiomas soportados no estan documentados en la model card.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con los cambios listados en el archivo NOTICE del repositorio.
- Requiere Apple silicon y la libreria mlx-lm; no hay documentacion de despliegue en GPU NVIDIA ni en servidores x86.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
