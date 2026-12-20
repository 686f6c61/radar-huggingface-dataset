# phy-ai-11/cutlery_arrangement_act_v2_s1000_20261213-2022

## Resumen

`cutlery_arrangement_act_v2_s1000_20261213-2022` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado por el usuario phy-ai-11 en Hugging Face Hub y generada con la librería LeRobot de Hugging Face. El modelo resuelve una tarea concreta de manipulación robótica: la disposición de cubiertos (cutlery arrangement), aprendida a partir de datos de teleoperación del dataset `phy-ai-11/cutlery-arrangement`.

ACT es un método de aprendizaje por imitación que predice bloques cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y suele lograr tasas de éxito altas en tareas de manipulación con datos teleoperados. El checkpoint tiene 51.673.736 parámetros (unos 51,7 millones), se distribuye en formato safetensors con un tamaño de repositorio de 0,4 GB y se publica bajo licencia Apache 2.0.

Su relevancia es acotada pero práctica: es un ejemplo reproducible de extremo a extremo de cómo entrenar y desplegar una política ACT con LeRobot sobre un robot tipo SO-100 follower, útil para quienes trabajan en robótica de imitación, evaluación de políticas y pipelines de datos teleoperados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Action Chunking (ACT), política de imitación |
| Parametros totales | 51.673.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de robótica; no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking with Transformers), descrita en el paper arXiv:2304.13705. Se trata de una política de aprendizaje por imitación basada en transformer que, en lugar de predecir una única acción por paso de tiempo, predice un chunk de acciones futuras. Esta formulación mitiga el problema de compounding error típico de las políticas que predicen paso a paso y suele mejorar la estabilidad de la ejecución en tareas de manipulación.

El entrenamiento se realizó con LeRobot sobre el dataset `phy-ai-11/cutlery-arrangement`, compuesto por datos de teleoperación para la tarea de disposición de cubiertos. El nombre del checkpoint (`s1000`) sugiere un entrenamiento de 1000 pasos o 1000 episodios, aunque este dato no está confirmado en la información disponible. No se dispone de detalles sobre número de tokens, composición exacta del dataset, ni si se aplicó RLHF o DPO (no aplica en el contexto de una política de imitación).

## Capacidades

- Predicción de acciones robóticas en forma de chunks para manipulación de objetos.
- Ejecución de la tarea específica de disposición de cubiertos (cutlery arrangement).
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación e inferencia.
- Compatibilidad con robots del tipo `so100_follower` en los scripts de evaluación de LeRobot.
- Aprendizaje por imitación a partir de datos teleoperados.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües.

## Casos de uso

- Automatización de tareas de mesa en robótica de servicio: la política ejecuta la disposición de cubiertos a partir de observaciones del entorno, adecuada para prototipos de robots de apoyo en restauración o doméstica.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT, hiperparámetros o conjuntos de datos de teleoperación.
- Evaluación de pipelines LeRobot: el checkpoint permite validar el flujo `lerobot-record` con `--policy.path` sobre un robot SO-100 follower antes de entrenar políticas propias.
- Benchmarking de políticas robóticas: al estar publicado con licencia Apache 2.0 y en safetensors, puede usarse como línea base en experimentos de manipulación con cubiertos.
- Formación y docencia: ejemplo práctico de cómo se estructura un repositorio de política ACT en el Hub, con comandos de entrenamiento e inferencia documentados.
- Integración en cadenas de montaje ligeras: para tareas repetitivas de clasificación y colocación de cubiertos en entornos controlados donde el dominio de entrenamiento coincida con el de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros y pesos en safetensors de 0,4 GB, es razonable esperar que quepa en GPU consumer, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. El script de entrenamiento de LeRobot usa `--policy.device=cuda`, lo que indica soporte para GPU NVIDIA.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`) es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas ACT para disposición de cubiertos) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (disposición de cubiertos) y no generaliza a otras tareas de manipulación sin reentrenamiento.
- Depende fuertemente de la distribución de los datos de teleoperación del dataset `phy-ai-11/cutlery-arrangement`; el rendimiento fuera de ese dominio no está garantizado.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingüismo.
- No se han publicado métricas de éxito, benchmarks ni curvas de entrenamiento en la información disponible.
- El número de descargas (14) y likes (0) es bajo, lo que sugiere poca validación comunitaria.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de documentación sobre el dataset de entrenamiento limita la evaluación de riesgos en producción.
- El nombre del checkpoint (`s1000`) sugiere un entrenamiento corto, pero no se confirma el número exacto de pasos ni la convergencia.

## Enlaces

- Hugging Face: https://huggingface.co/phy-ai-11/cutlery_arrangement_act_v2_s1000_20261213-2022
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset: https://huggingface.co/datasets/phy-ai-11/cutlery-arrangement
