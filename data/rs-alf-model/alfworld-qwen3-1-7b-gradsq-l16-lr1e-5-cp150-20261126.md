# RS-ALF-Model/alfworld-qwen3-1.7b-gradsq-l16-lr1e-5-cp150-20261126

## Resumen

alfworld-qwen3-1.7b-gradsq-l16-lr1e-5-cp150-20261126 es un ajuste fino (fine-tuning) del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario RS-ALF-Model y publicado en Hugging Face. El modelo está especializado en el entorno ALFWorld, un benchmark de tareas de agente basado en texto que simula un hogar con objetos y acciones (moverse, coger, calentar, limpiar, etc.). El objetivo es que el modelo aprenda a resolver tareas de manipulación de objetos mediante razonamiento multi-paso y uso de herramientas.

El entrenamiento emplea una técnica denominada GradSq-4, con un alcance de actualización restringido a las primeras 16 capas del modelo base, y un esquema de learning rate en dos fases: calentamiento (LR 1e-6) y fase dispersa (LR 1e-5). El checkpoint final corresponde al paso 150. El repositorio almacena únicamente el delta de pesos (tensores FP32 de la unión de capas down-projection: 7 a 13) que, junto con la base compartida verificada por hash, reconstruye el modelo final de forma exacta.

El modelo es relevante como ejemplo de ajuste fino eficiente y parametrizado para tareas de agente, con licencia Apache 2.0 y un tamaño de repositorio de 0.8 GB. No obstante, se trata de un artefacto de investigación con cero descargas y sin documentación de rendimiento más allá de los registros de evaluación incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el prompt/response de evaluación usa 2048/512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensores FP32 del delta (down-projection layers 7-13) + base compartida verificada por hash; no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. El ajuste fino se realiza con el método GradSq-4, que restringe la actualización a las primeras 16 capas del modelo y almacena únicamente la unión de capas down-projection (índices uno-based: 7, 8, 9, 10, 11, 12, 13) en FP32. El esquema de entrenamiento consta de pasos 1-10 con LR 1e-6 (calentamiento) y pasos 11-150 con LR 1e-5 (fase dispersa). El punto de partida es el checkpoint RS-ALF-Model/base-alfworld-qwen3-1.7b-cp10 y el checkpoint final es el paso 150.

La evaluación se realizó en modo thinking con TP2 (posiblemente tensor parallelism 2), semillas de generación 42/43/44, conjuntos seen140 y unseen134, temperatura 0.4, prompt/response de 2048/512, horizonte 50 e historial 2. Los resultados y registros por pregunta están en el directorio evaluation/ del repositorio. El tokenizer se referencia a su revisión oficial verificada. No se detalla la composición del dataset de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de agente en entornos textuales.
- Resolución de tareas de manipulación de objetos en ALFWorld (moverse, coger, calentar, limpiar, examinar).
- Modo thinking (etiquetas think) para razonamiento explícito antes de la acción.
- Soporte de tool calling / function calling: no disponible explícitamente, aunque el entorno ALFWorld requiere selección de acciones.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: ajuste específico para el benchmark ALFWorld; no se documentan visión ni audio.

## Casos de uso

- Investigación en agentes textuales: el modelo sirve como referencia para estudiar cómo el ajuste fino con GradSq-4 afecta al rendimiento en ALFWorld, comparando seen140 y unseen134 con las semillas 42/43/44.
- Evaluación de técnicas de ajuste eficiente: permite reproducir el esquema de LR en dos fases y el alcance de 16 capas para medir su impacto en tareas de agente.
- Baseline para experimentos de generalización: el conjunto unseen134 permite analizar la transferencia a tareas no vistas durante el entrenamiento.
- Estudio de razonamiento con thinking mode: el modo thinking con prompt/response 2048/512 permite analizar cadenas de razonamiento en tareas de horizonte 50 e historial 2.
- Reproducción de resultados: los registros en evaluation/ permiten verificar el checkpoint 150 frente a otros checkpoints del mismo autor.
- Docencia y prototipado: al ser un modelo de 1.7B con licencia Apache 2.0, puede usarse en entornos educativos para ilustrar pipelines de ajuste fino y evaluación de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye registros de evaluación en el directorio evaluation/ (seen140 y unseen134, semillas 42/43/44, temperatura 0.4, horizonte 50, historial 2), pero no se proporcionan cifras agregadas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 1.7B en FP16 se estiman aproximadamente 3.4 GB de pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, así como A100/H100 para evaluación con TP2.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8-12 GB o más, aunque no se documenta.
- Opciones de despliegue: no disponible; el repositorio almacena un delta de pesos que requiere reconstrucción con la base compartida y torch.load(..., weights_only=True).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld-qwen3-1.7b-gradsq-l16-lr1e-5-cp150-20261126 | 1.7B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Ajuste específico ALFWorld con GradSq-4 |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en la información | Apache 2.0 | Hugging Face | Modelo base sin ajuste ALFWorld |
| RS-ALF-Model/base-alfworld-qwen3-1.7b-cp10 | 1.7B | No disponible | Apache 2.0 (presumible) | Hugging Face | Checkpoint de partida del ajuste |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3-1.7B, podría heredar sesgos del modelo base, pero no se especifica.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de agente, una alucinación puede traducirse en acciones inválidas.
- Limitaciones de contexto o idioma: no se documentan; la evaluación usa prompt/response 2048/512, lo que sugiere un contexto efectivo limitado en la práctica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio solo contiene el delta de pesos y requiere la base compartida verificada por hash para reconstruir el modelo.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes; es un artefacto de investigación sin validación externa. El formato de pesos no es directamente cargable sin reconstrucción (torch.load con weights_only=True para la base).
- El modelo está especializado en ALFWorld; su uso fuera de ese entorno no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/RS-ALF-Model/alfworld-qwen3-1.7b-gradsq-l16-lr1e-5-cp150-20261126
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint de partida: https://huggingface.co/RS-ALF-Model/base-alfworld-qwen3-1.7b-cp10
- Paper de ALFWorld: no disponible en la información proporcionada
- Repositorio de GradSq: no disponible en la información proporcionada
