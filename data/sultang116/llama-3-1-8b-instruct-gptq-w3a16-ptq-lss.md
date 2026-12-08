# Sultang116/Llama-3.1-8B-Instruct-GPTQ-W3A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-GPTQ-W3A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantizacion post-entrenamiento (PTQ) con GPTQ en modo weight-only, con pesos de 3 bits y activaciones en 16 bits (W3A16), generada con llm-compressor 0.14.0.1 y empaquetada en formato compressed-tensors.

El modelo no es un modelo nuevo ni un fine-tuning: es una version comprimida del Llama 3.1 8B Instruct original de Meta, creada como parte de un estudio sobre como afecta la cuantizacion de bajo ancho de bits al comportamiento de los LLM en tareas de simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento). Forma parte de una extension de anchos de bits (W6A16, W3A16, W2A16) sobre los checkpoints principales W8A16 y W4A16.

Su relevancia es fundamentalmente metodologica y de investigacion: permite medir la degradacion de calidad a 3 bits frente al modelo base en bfloat16. El repositorio ocupa 4,8 GB y esta pensado para ejecutarse con vLLM 0.25.0, que en este ancho de bits selecciona el kernel HummingLinearKernel para compressed-tensors WNA16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado GPTQ weight-only |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GPTQ W3A16: pesos int3, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head excluido en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama 3.1 8B Instruct de Meta: un transformer decoder-only denso con 8.030.261.248 parametros. Sobre esa base se aplica cuantizacion GPTQ de solo pesos a 3 bits enteros, con estrategia de grupo (group size 128), simetria activada y observer memoryless_minmax. Las activaciones permanecen en bfloat16, y la capa lm_head se mantiene en bfloat16 para preservar la calidad de la proyeccion final.

El proceso de calibracion uso C4 en ingles (allenai/c4, fichero en/c4-train.00000-of-01024.json.gz), con 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Los ajustes GPTQ fueron actorder static, block_size 128 y dampening_frac 0,01. El modelo se construyo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y esta pensado para ejecutarse con vLLM 0.25.0; en este ancho de bits vLLM usa HummingLinearKernel porque el kernel Marlin de los checkpoints W8A16 y W4A16 solo soporta pesos de 4 y 8 bits. No se realizo entrenamiento adicional ni RLHF/DPO: es exclusivamente un proceso de compresion post-entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del Llama 3.1 8B Instruct base.
- Razonamiento y respuesta a instrucciones, con la calidad degradada propia de una cuantizacion a 3 bits.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling, heredado del formato de chat del modelo base.
- Capacidades de agente y razonamiento multi-paso, limitadas por la perdida de precision de la cuantizacion.
- Capacidades multilingues del modelo base (no verificadas en este checkpoint).
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion sobre cuantizacion: medir como afecta W3A16 al comportamiento del modelo en tareas de simulacion social, comparando con el checkpoint en bfloat16 y con las variantes W8A16, W6A16 y W2A16.
- Prediccion de respuestas a encuestas: usar el modelo para simular respuestas de agentes sinteticos en estudios de opinion, que es el escenario para el que se construyo.
- Prediccion de efectos de tratamiento: estimar el efecto de intervenciones en simulaciones sociales, evaluando la fidelidad frente al modelo base.
- Despliegue con restricciones de memoria: servir el modelo con vLLM 0.25.0 en GPUs con poca VRAM gracias a los pesos de 3 bits y al tamano de repositorio de 4,8 GB.
- Experimentos de ablacion de ancho de bits: comparar la degradacion de perplejidad y MMLU entre 2, 3, 4, 6 y 8 bits dentro del mismo estudio.
- Prototipado de pipelines de inferencia con compressed-tensors: validar la integracion de HummingLinearKernel en vLLM para pesos WNA16 de 3 bits.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2) | Incremento PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (W3A16) | 9,719 | +34,69% | 0,5781 | 84,69% |

Los datos de perplejidad se calcularon sobre el test raw de WikiText-2 con ventanas no solapadas de 2048 tokens, y MMLU con 5-shot. El incremento de perplejidad y la recuperacion de MMLU son relativos al modelo base en bfloat16 en la revision 0e9e39f249a16976918f6564b8830bc894c89659.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,8 GB en disco; en vLLM la VRAM necesaria es aproximadamente ese tamano mas el cache KV, por lo que cabe en GPUs consumer de 8 GB o mas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM, dependiendo de la longitud de contexto.
- Opciones de despliegue: vLLM 0.25.0 (soporte oficial, con HummingLinearKernel para WNA16 de 3 bits); llama.cpp, Ollama y TGI no estan confirmados para este formato compressed-tensors.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | PPL WikiText-2 | MMLU | Licencia |
|---|---|---|---|---|---|
| Este modelo | 8,03B | GPTQ W3A16 | 9,719 | 0,5781 | Llama 3.1 Community |
| Llama-3.1-8B-Instruct (bf16) | 8,03B | ninguna | 7,216 | 0,6827 | Llama 3.1 Community |
| Variantes W8A16 / W4A16 del mismo estudio | 8,03B | GPTQ W8A16 / W4A16 | no disponible | no disponible | Llama 3.1 Community |
| Variante W2A16 del mismo estudio | 8,03B | GPTQ W2A16 | no disponible | no disponible | Llama 3.1 Community |

## Limitaciones y advertencias

- Checkpoint de investigacion con un paper bajo revision: no esta ajustado ni evaluado para usos distintos de la simulacion social.
- Degradacion medible de calidad: +34,69% de perplejidad y recuperacion de MMLU del 84,69% frente al modelo base en bfloat16.
- Riesgo de alucinacion y de errores de razonamiento mayor que en el modelo base por la cuantizacion a 3 bits.
- Sesgos heredados del Llama 3.1 8B Instruct y del dataset de calibracion C4 en ingles.
- Idiomas soportados no documentados en esta ficha.
- Restricciones de licencia: Llama 3.1 Community License, con obligacion de cumplir la Acceptable Use Policy de Llama 3.1; revisar los terminos para uso comercial.
- Requiere vLLM 0.25.0 y compressed-tensors 0.19.0 para un funcionamiento correcto; otros runners pueden no soportar este formato.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-GPTQ-W3A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
