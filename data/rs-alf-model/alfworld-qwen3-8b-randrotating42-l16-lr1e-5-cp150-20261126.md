# RS-ALF-Model/alfworld-qwen3-8b-randrotating42-l16-lr1e-5-cp150-20261126

## Resumen

alfworld-qwen3-8b-randrotating42-l16-lr1e-5-cp150-20261126 es un ajuste fino (fine-tuning) de Qwen/Qwen3-8B llevado a cabo por el autor RS-ALF-Model para tareas de agente en el entorno ALFWorld, un banco de pruebas de instrucciones en lenguaje natural dentro de mundos textuales tipo TextWorld. El modelo parte de la arquitectura transformer densa de Qwen3-8B y se entrena con una estrategia de "rotación aleatoria" de subconjuntos de capas, en concreto sobre las primeras 16 capas de proyección descendente (down-projection), con un calentamiento inicial a parámetros completos y una fase dispersa posterior.

El interés del checkpoint reside en su metodología de entrenamiento: combina un warmup a tasa de aprendizaje 1e-6 (pasos 1-10) con pasos dispersos a 1e-5 (pasos 11-150), y guarda el modelo final en FP32 distribuido en cuatro shards de rango, preservando hashes y colocación de cada tensor. La model card indica que la reconstrucción en CPU verifica los 399 tensores globales y sus cuatro partes locales, lo que aporta trazabilidad sobre la integridad del artefacto.

Se trata de un modelo de investigación orientado a evaluación de agentes en ALFWorld, no de un modelo generalista de propósito comercial. El repositorio ocupa 34,4 GB y se distribuye bajo licencia Apache 2.0. No se han publicado resultados de benchmarks en la información disponible, y el propio autor aclara que la verificación de reconstrucción certifica valores y estados guardados, pero no ejecuta un paso de entrenamiento reanudado en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8 mil millones (modelo base Qwen3-8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se almacena en FP32) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuatro shards de rango, FP32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-8B. Sobre esa base, el autor aplica un ajuste fino con una técnica de "random rotating 4" con semilla 42 e intervalo 20, cuyo alcance candidato son las primeras 16 capas de proyección descendente. El esquema de entrenamiento consta de un warmup a parámetros completos entre los pasos 1 y 10 con tasa de aprendizaje 1e-6, seguido de pasos dispersos entre los pasos 11 y 150 con tasa 1e-5. El checkpoint final corresponde al paso 150.

El guardado preserva el modelo en FP32 repartido en cuatro shards de rango, manteniendo el hash y la colocación de cada tensor, y la model card especifica que no se trata de réplicas duplicadas con NO_SHARD. La reconstrucción en CPU verifica los 399 tensores globales y sus cuatro partes locales. La evaluación se realizó en modo thinking, con TP2, semillas 42/43/44, sobre los conjuntos seen140 y unseen134, con ventanas de 2048/512, temperatura 0.4, horizonte 50 e historial 2. No se detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo thinking, tal como se emplea en la evaluación del autor.
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld (manipulación de objetos, navegación, cumplimiento de instrucciones multi-paso).
- Razonamiento multi-paso con historial de interacción (historial 2 en la configuración de evaluación).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio): no disponibles; el modelo base Qwen3-8B es de texto.

## Casos de uso

- Evaluación de agentes en ALFWorld: el modelo está entrenado específicamente para este entorno, por lo que sirve como referencia para medir la tasa de éxito en tareas seen140 y unseen134 con las semillas y configuración documentadas.
- Investigación sobre ajuste fino selectivo: permite estudiar el efecto de rotar subconjuntos de capas (primeras 16 down-projection) frente a un ajuste completo, comparando checkpoints intermedios.
- Reproducibilidad de experimentos: los shards en FP32 con hashes preservados y la verificación de reconstrucción en CPU facilitan la auditoría de resultados en entornos de investigación.
- Análisis de razonamiento en modo thinking: útil para estudiar cómo el modo de razonamiento explícito afecta a la planificación en tareas de horizonte 50.
- Comparación de estrategias de entrenamiento: el esquema warmup + pasos dispersos puede replicarse sobre otros modelos base para validar la metodología.
- Docencia y formación: como ejemplo práctico de pipeline de fine-tuning con evaluación por semillas y conjuntos seen/unseen en un benchmark de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que los resultados y episodios están en el directorio `evaluation/` y el historial de selección en `selection/`, pero no se incluyen cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se almacena en FP32, lo que requiere aproximadamente 32 GB solo para los pesos; en FP16/BF16 serían unos 16 GB, y en cuantización de 8 bits unos 8-9 GB (estimaciones para 8 mil millones de parámetros).
- GPU recomendadas: A100 40/80 GB o H100 para FP32/BF16; RTX 4090 (24 GB) para BF16; GPUs con 12-16 GB para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con BF16 y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para versiones cuantizadas; la evaluación del autor usó TP2, lo que sugiere despliegue tensor-parallel en dos GPUs.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld-qwen3-8b (este) | 8B | no disponible | Fine-tuning para ALFWorld | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Modelo generalista de texto y razonamiento | Apache 2.0 | Hugging Face |
| Alternativas de agente en ALFWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación especializado en ALFWorld; su rendimiento fuera de ese entorno no está documentado.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no puede validarse su calidad frente a alternativas.
- El checkpoint se distribuye en FP32 (34,4 GB), lo que encarece el almacenamiento y el despliegue en comparación con versiones cuantizadas.
- La verificación de reconstrucción certifica valores y estados guardados, pero no ejecuta un paso de entrenamiento reanudado en GPU, según advierte el propio autor.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo de investigación conviene revisar la model card y los artefactos de evaluación antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RS-ALF-Model/alfworld-qwen3-8b-randrotating42-l16-lr1e-5-cp150-20261126
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
