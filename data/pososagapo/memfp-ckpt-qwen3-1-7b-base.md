# PososAgapo/memfp-ckpt-qwen3-1.7b-base

## Resumen

`PososAgapo/memfp-ckpt-qwen3-1.7b-base` es un repositorio de checkpoints de investigación, no un modelo listo para producción. Contiene los pesos resultantes de varias ejecuciones cortas de preentrenamiento continuado (*continued pretraining*) sobre el modelo base `Qwen/Qwen3-1.7B-Base`, cada una de apenas unos cientos de pasos de entrenamiento. El autor lo publica como material de experimentación, con un checkpoint por carpeta y por paso, y advierte explícitamente de que no está pensado como modelo utilizable.

El modelo subyacente es Qwen3-1.7B-Base, un transformer denso de 1.700 millones de parámetros desarrollado por Alibaba Qwen. Estos checkpoints conservan la arquitectura, el tokenizador y la ventana de contexto del original; lo único que cambia es el estado de los pesos tras el ajuste ligero. Por tanto, su interés es académico: sirve para estudiar dinámicas de entrenamiento, comparar estados intermedios o reproducir experimentos, no para desplegar aplicaciones.

La relevancia de esta ficha es acotada. Al no haber model card detallada, pipeline declarado ni resultados de evaluación, cualquier uso en producción debe partir de la base Qwen3-1.7B-Base y no de estos checkpoints. El repositorio ocupa 8,1 GB, coherente con múltiples copias de pesos en safetensors de un modelo de 1,7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B-Base) |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la del base Qwen3-1.7B-Base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-1.7B-Base: un transformer denso decoder-only con atención estándar, sin mezcla de expertos. No se introduce ninguna modificación estructural en estos checkpoints; el autor solo publica estados de pesos intermedios.

El entrenamiento consiste en ejecuciones cortas de preentrenamiento continuado, de unos pocos cientos de pasos cada una, con un checkpoint por carpeta y por paso. No se documentan en la información disponible el volumen de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se indican innovaciones técnicas adicionales más allá de las propias del modelo base.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen3-1.7B-Base.
- Razonamiento y conocimiento general en la medida en que lo conserve el checkpoint intermedio, sin garantías.
- Capacidades multilingües del base, no documentadas para estos checkpoints.
- Soporte de tool calling y function calling: no disponible para estos checkpoints.
- Modo thinking: no disponible.
- Visión o audio: no disponible.
- Uso como modelo de agentes: no recomendado, al no ser un modelo afinado para ello.

## Casos de uso

- Estudio de dinámicas de entrenamiento: comparar los pesos de distintos pasos para analizar cómo evolucionan los parámetros durante el preentrenamiento continuado.
- Reproducción de experimentos académicos: cargar un checkpoint concreto mediante `AutoModelForCausalLM.from_pretrained` indicando la subcarpeta del paso deseado.
- Análisis de divergencia respecto al base: medir cambios en perplejidad o en representaciones internas entre el checkpoint inicial y los intermedios.
- Investigación sobre catastrophic forgetting: evaluar si unas pocas centenas de pasos degradan capacidades del modelo original en tareas concretas.
- Docencia y formación: ilustrar el ciclo de vida de un entrenamiento y el papel de los checkpoints intermedios.
- Base para ajustes posteriores en laboratorio: partir de un estado intermedio para experimentar con fine-tuning, siempre con validación propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 3,4 GB solo para pesos, más memoria para activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,7 GB de pesos; en 4 bits, alrededor de 0,9 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) para fp16; A100 o H100 para experimentos a mayor escala o en lote.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, vLLM, llama.cpp u Ollama previa conversión a GGUF; TGI también es viable.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PososAgapo/memfp-ckpt-qwen3-1.7b-base | 1,7B | no disponible | Apache 2.0 | Checkpoints de investigación |
| Qwen/Qwen3-1.7B-Base | 1,7B | la del base | Apache 2.0 | Público en Hugging Face |
| Qwen/Qwen3-1.7B (instruct) | 1,7B | la del base | Apache 2.0 | Público en Hugging Face |

La comparación relevante es con el propio modelo base: estos checkpoints son estados intermedios del mismo, sin evaluación publicada, por lo que no cabe atribuirles mejoras de rendimiento.

## Limitaciones y advertencias

- No es un modelo utilizable: el autor lo describe como checkpoints de investigación, no como modelos listos para uso.
- Sin evaluación publicada: no hay benchmarks ni métricas que permitan estimar su calidad.
- Riesgo de degradación: unas pocas centenas de pasos de preentrenamiento continuado pueden alterar o degradar capacidades del base.
- Alucinación: no medida; se hereda el riesgo del modelo base, potencialmente agravado por el ajuste parcial.
- Idiomas y contexto: no documentados para estos checkpoints; deben asumirse los del base Qwen3-1.7B-Base.
- Licencia: Apache 2.0, sujeta a la del modelo base; conviene revisar los términos de Qwen.
- Producción: no recomendado su uso en entornos productivos sin validación exhaustiva y sin partir del modelo base oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-qwen3-1.7b-base
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
