# PososAgapo/memfp-ckpt-olmo-2-1124-13b

## Resumen

`PososAgapo/memfp-ckpt-olmo-2-1124-13b` es un repositorio de checkpoints de investigación derivados de `allenai/OLMo-2-1124-13B`, el modelo base de 13.000 millones de parámetros publicado por el Allen Institute for AI (Ai2). No se trata de un modelo afinado para uso general, sino de una colección de pesos intermedios resultantes de ejecuciones cortas de preentrenamiento continuado (unas pocas centenas de pasos por ejecución), organizadas en subcarpetas, una por ejecución y paso.

El autor, PososAgapo, lo etiqueta explícitamente como `research-checkpoint` y advierte en la model card de que no está pensado como modelo utilizable. La relevancia es, por tanto, experimental: sirve para estudiar dinámicas de entrenamiento, comparar estados intermedios del modelo base o reproducir experimentos de continued pretraining sobre OLMo 2.

Al heredar la arquitectura y el tokenizador de OLMo-2-1124-13B, el checkpoint mantiene las características de ese modelo (transformer decoder-only de 13B, contexto de 4.096 tokens en su versión base), pero los pesos concretos de cada subcarpeta corresponden a un estado parcial de entrenamiento, no a un modelo convergido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de allenai/OLMo-2-1124-13B) |
| Parametros totales | 13B (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base: 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 27,4 GB |
| Tipo de artefacto | Research checkpoint (continued pretraining, pocas centenas de pasos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de OLMo-2-1124-13B: un transformer decoder-only con atención causal estándar, entrenado originalmente por Ai2 sobre el corpus Dolma y con un proceso documentado de preentrenamiento, annealing y ajuste (SFT/DPO) en sus versiones instruct. Este repositorio no modifica esa arquitectura; solo contiene pesos resultantes de un preentrenamiento continuado muy corto sobre el modelo base.

Según la model card, cada subcarpeta corresponde a una ejecución de prueba independiente de unas pocas centenas de pasos. No se especifican en la información disponible el dataset utilizado, el número exacto de tokens procesados, la configuración de hiperparámetros ni si hubo fases de RLHF o DPO. El autor indica que se trata de "weights only", sin código de entrenamiento ni configuración asociada.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base OLMo-2-1124-13B.
- Razonamiento y conocimiento general en el estado correspondiente al checkpoint (no convergido).
- Capacidad potencial de continuación de texto y modelado de lenguaje, útil para análisis de dinámicas de entrenamiento.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre dinámicas de preentrenamiento: comparar los pesos de distintas subcarpetas (distintos pasos) para estudiar cómo evolucionan las representaciones internas durante el continued pretraining.
- Reproducción de experimentos de OLMo 2: usar los checkpoints como punto de partida o referencia para replicar curvas de pérdida y evaluar la sensibilidad a cambios en el dataset.
- Análisis de olvido catastrófico: evaluar el modelo base frente a los checkpoints intermedios en tareas de conocimiento general para medir degradación.
- Estudio de mecánica interpretable: extraer activaciones y patrones de atención en estados intermedios para comparar con el modelo base original.
- Docencia y formación: ilustrar en un curso de IA el efecto de pocas centenas de pasos de entrenamiento sobre un modelo de 13B.
- Baseline para experimentos propios: servir como referencia de "modelo a medio entrenar" en comparaciones controladas con otros checkpoints de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 26 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 13-14 GB; en 4 bits: alrededor de 7-8 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para fp16 sin offloading.
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantización o con descarga parcial a CPU; en RTX 3090/4080 similar.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(..., subfolder="<folder>")`; llama.cpp/Ollama requerirían conversión a GGUF; vLLM y TGI son viables si se empaqueta cada subcarpeta como modelo independiente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PososAgapo/memfp-ckpt-olmo-2-1124-13b | 13B | no disponible | Apache 2.0 | Hugging Face (repo de investigación) | Checkpoints parciales, no usables como modelo final |
| allenai/OLMo-2-1124-13B | 13B | 4.096 tokens | Apache 2.0 | Hugging Face | Modelo base completo y convergido |
| allenai/OLMo-2-1124-13B-Instruct | 13B | 4.096 tokens | Apache 2.0 | Hugging Face | Versión ajustada para instrucciones |
| Meta Llama 3.1 8B | 8B | 128K tokens | Llama 3.1 Community License | Hugging Face | Alternativa de tamaño similar con contexto mucho mayor |

## Limitaciones y advertencias

- El autor indica explícitamente que estos checkpoints no están pensados como modelos usables; su calidad está por debajo del modelo base.
- Al provenir de pocas centenas de pasos de entrenamiento, es previsible un rendimiento degradado y posiblemente inestable en generación.
- No se especifican datos de entrenamiento, composición del corpus ni hiperparámetros, lo que impide auditar sesgos o riesgos.
- Riesgo de alucinación elevado por el estado no convergido de los pesos.
- No hay información sobre idiomas soportados ni cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero la falta de garantías y la naturaleza experimental del artefacto desaconsejan su uso en producción.
- El repositorio ocupa 27,4 GB y contiene varias subcarpetas; es necesario seleccionar explícitamente la subcarpeta al cargar el modelo.
- No se han publicado evaluaciones, por lo que cualquier uso debe ir acompañado de validación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-olmo-2-1124-13b
- Modelo base OLMo-2-1124-13B: https://huggingface.co/allenai/OLMo-2-1124-13B
- Repositorio de OLMo en GitHub (Ai2): https://github.com/allenai/OLMo
- Paper de OLMo 2: no disponible en la información proporcionada.
