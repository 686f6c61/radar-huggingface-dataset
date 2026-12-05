# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.5304.5304

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.5304.5304` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio de un entrenamiento orientado a tareas de agente en entornos ALFWorld, según se deduce del nombre del repositorio (ALFWorld es un benchmark de entornos domésticos simulados para agentes de lenguaje). El sufijo "MemoSim-r2_nomem" sugiere una variante de simulación de memoria sin memoria explícita, y "bs16_ILSR" apunta a un tamaño de batch de 16 y a alguna estrategia de aprendizaje (posiblemente imitation learning con self-reflection).

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.606.752.256 parámetros totales almacenados en formato safetensors, con un repositorio de 7,2 GB. No se trata de un modelo de propósito general nuevo, sino de un artefacto de investigación para experimentos de agentes en ALFWorld. La model card es extremadamente escueta y no aporta información sobre datos de entrenamiento, hiperparámetros, rendimiento o capacidades específicas más allá de indicar que son los pesos en el paso 5.304 de un schedule de 5.304 pasos (es decir, el checkpoint final de ese entrenamiento) y que no incluye el estado del optimizador.

Su relevancia es limitada fuera del contexto de investigación en agentes: no hay descargas, un solo "like", y la documentación es mínima. Para desarrolladores que quieran reproducir experimentos de ALFWorld con Llama-3.2-3B, puede ser un punto de partida, pero carece de garantías de calidad o de evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, según modelo base) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama-3.2-3B-Instruct soporta 128k tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base, pero no declarados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama-3.2-3B-Instruct: un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con un corpus multilingüe y posteriormente alineado mediante instrucciones y preferencias (RLHF/DPO), aunque los detalles exactos no se reproducen aquí por no estar en la información proporcionada.

Sobre el ajuste fino específico, la model card solo indica que se trata de los pesos en el paso 5.304 de un schedule de 5.304 pasos, con batch size 16 (según el nombre), y que no se incluye el estado del optimizador. El nombre del repositorio sugiere un entrenamiento en el entorno ALFWorld con una variante "MemoSim-r2" y "nomem" (sin memoria), probablemente mediante imitación o aprendizaje por refuerzo con self-reflection (ILSR). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en esta fase. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general: heredadas del Llama-3.2-3B-Instruct, aunque no se han evaluado en esta ficha.
- Seguimiento de instrucciones: el modelo base está alineado para instrucciones, pero el fine-tuning en ALFWorld puede haber desplazado su comportamiento hacia tareas de agente.
- Razonamiento multi-paso y agentes: el entrenamiento en ALFWorld sugiere capacidades para navegación y manipulación de objetos en entornos simulados, aunque no se documentan resultados.
- Tool calling / function calling: no disponible (no se menciona en la model card; el modelo base no lo soporta de forma nativa).
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponible; no se mencionan.
- Memoria: el sufijo "nomem" indica que no se entrena con memoria explícita, por lo que la ventana de contexto efectiva para tareas de agente puede ser limitada.

## Casos de uso

- Investigación en agentes de lenguaje en ALFWorld: el modelo puede usarse como política entrenada para tareas domésticas simuladas (encontrar objetos, moverlos, encender electrodomésticos) dentro del benchmark ALFWorld, sirviendo como baseline o punto de comparación en experimentos académicos.
- Reproducción de experimentos de fine-tuning: dado que es un checkpoint final de un schedule de 5.304 pasos, permite reproducir los resultados de un entrenamiento concreto con batch size 16 y variante "MemoSim-r2_nomem", útil para validar metodologías de imitación con self-reflection.
- Estudio de olvido catastrófico: al ser un fine-tuning sobre un modelo instruct, puede emplearse para analizar cómo el entrenamiento en tareas de agente afecta a las capacidades generales de generación de texto del modelo base.
- Evaluación de estrategias sin memoria: la variante "nomem" permite comparar el rendimiento en ALFWorld cuando el agente no dispone de memoria explícita, como ablación frente a variantes con memoria.
- Generación de trayectorias sintéticas: el modelo puede generar secuencias de acciones en entornos simulados para aumentar datos de entrenamiento de otros agentes, aunque sin garantías de calidad.
- Docencia y divulgación: como ejemplo práctico de fine-tuning de Llama-3.2-3B para tareas de agente, puede usarse en cursos o tutoriales sobre ajuste de modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para los pesos (3.606.752.256 parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 10-12 GB de VRAM para contexto moderado.
- VRAM estimada en cuantización 8-bit: alrededor de 3,6 GB para pesos, más overhead; cabe en GPUs consumer de 8 GB con contexto limitado.
- VRAM estimada en cuantización 4-bit: alrededor de 1,8-2 GB para pesos; cabe en GPUs de 4-6 GB, aunque la calidad puede degradarse.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti (12 GB). Para cuantización 4-bit, GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, Transformers con bitsandbytes. No se documentan configuraciones específicas para este checkpoint.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. Para un modelo de 3,6B en una RTX 4090 en fp16, se puede esperar un throughput del orden de decenas de tokens por segundo, pero no hay datos confirmados para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.5304.5304` | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Fine-tuning para ALFWorld, sin benchmarks |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2B | 128k tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, alineado para instrucciones, con benchmarks publicados |
| `meta-llama/Llama-3.2-1B-Instruct` | 1,2B | 128k tokens | llama3.2 | Hugging Face | Alternativa más pequeña para entornos con menos VRAM |
| `Qwen/Qwen2.5-3B-Instruct` | 3,1B | 32k tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en tareas de agente |

No se dispone de datos de rendimiento del modelo evaluado para comparar con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: heredados del modelo base Llama-3.2-3B-Instruct, pero no se documentan evaluaciones específicas para este fine-tuning.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; el fine-tuning en ALFWorld puede aumentar la tendencia a generar acciones plausibles pero incorrectas en otros dominios.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados; el contexto efectivo no se documenta y podría haberse reducido o no haberse evaluado tras el fine-tuning.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la política de uso aceptable de Meta y restricciones para uso comercial en determinados supuestos). Es necesario revisar los términos completos antes de un uso en producción.
- Caveat para producción: es un checkpoint de investigación sin evaluación publicada, con 0 descargas y documentación mínima; no se recomienda su uso en producción sin una validación exhaustiva.
- El nombre del repositorio sugiere un entrenamiento específico para ALFWorld; su comportamiento fuera de ese entorno puede degradarse respecto al modelo base.
- No se incluye el estado del optimizador, por lo que no es directamente reanudable para continuar el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.5304.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ALFWorld (benchmark): https://alfworld.github.io/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
