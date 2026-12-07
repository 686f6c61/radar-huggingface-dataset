# zk0bot/study001-fl-round30

## Resumen

`zk0bot/study001-fl-round30` es un checkpoint de investigación (backup de artefacto de estudio) publicado en Hugging Face por el usuario zk0bot. No es un modelo destinado a producción ni el modelo "oficial" del proyecto zk0: la propia model card indica explícitamente que el modelo distribuido vive en `ivelin/zk0-smolvla-fl` y que este repositorio no lo modifica. Se trata, por tanto, de un artefacto intermedio de un experimento de aprendizaje federado.

El modelo se construye sobre `lerobot/smolvla_base`, un modelo de visión-lenguaje-acción (VLA) de la familia SmolVLA orientado a control robótico. El checkpoint corresponde al brazo federado del "Study 001" del proyecto BENCH-003, entrenado durante 30 rondas con 5 clientes y 100 pasos por ronda usando FedProx con mu=0.1 fijo sobre un sustrato Flower serializado. El resultado es un modelo de aproximadamente 450 millones de parámetros (1,2 GB en safetensors) que hereda la arquitectura de SmolVLA y no aporta ninguna arquitectura nueva.

Su relevancia es fundamentalmente metodológica: documenta un pipeline de entrenamiento federado reproducible para políticas VLA robóticas, con hashes de checkpoint, pérdidas por cliente y trazabilidad de preprocesado. No debe evaluarse como un modelo de propósito general ni como un competidor de LLMs o VLMs conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), heredada de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1.197.789.224 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, un VLA de la familia SmolVLA integrado en la librería LeRobot. SmolVLA combina un codificador visual, un modelo de lenguaje compacto y un cabezal de acciones para producir comandos motores a partir de observaciones visuales e instrucciones en lenguaje natural. El checkpoint publicado pesa 1,2 GB y contiene 450 millones de parámetros, coherente con la variante "smol" de la familia.

El entrenamiento se realizó en modo federado: 30 rondas, 5 clientes por ronda, 100 pasos por cliente, con el optimizador FedProx y mu=0.1 fijo, sobre un sustrato Flower serializado. Se empaquetó un preprocesador D-9 con hash de estadísticas `a0455b5b...`. Las pérdidas finales por cliente oscilaron entre 0,176 y 0,422, con mediana 0,222. No se documenta el volumen total de tokens, la composición del dataset, ni si hubo RLHF/DPO; la model card indica que la evaluación está pendiente y que el artefacto no reclama ninguna capacidad concreta. El checkpoint fue generado en una DGX Spark el 21 de noviembre de 2026 y respaldado el 22 de noviembre de 2026 con el hash sha256 `5b1cbf290b8b4beeeb9a77473f0d03c0e3ffce8c038b7aab56bc6795fc7a84b4`.

## Capacidades

- Control robótico por imitación: genera acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural, siguiendo el paradigma VLA de SmolVLA.
- Integración con LeRobot: los pesos están en el formato esperado por la librería `lerobot`, lo que permite cargarlos con las utilidades estándar del ecosistema.
- Reproducibilidad de experimentos federados: incluye el preprocesador empaquetado y los hashes de checkpoint, lo que facilita repetir el pipeline.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, multilingüismo, visión general, audio ni modo "thinking".
- No se reclama ninguna capacidad de propósito general: la model card es explícita en que la evaluación está pendiente.

## Casos de uso

- Reproducción de experimentos de aprendizaje federado: cargar el checkpoint y el preprocesador D-9 para repetir las 30 rondas con FedProx mu=0.1 y comparar pérdidas por cliente con las reportadas (0,176-0,422).
- Auditoría de trazabilidad de checkpoints: usar el hash sha256 y el tamaño del archivo para verificar la integridad del artefacto en pipelines de MLOps.
- Investigación en políticas VLA: servir como punto de partida para estudiar cómo el entrenamiento federado afecta a la calidad de las políticas SmolVLA en tareas de manipulación.
- Docencia y divulgación: ejemplo real de artefacto intermedio con metadatos completos para explicar buenas prácticas de backup de checkpoints.
- Benchmarking interno de infraestructura: medir tiempos de carga y throughput de un modelo de 450 M de parámetros en LeRobot sobre DGX Spark u otras GPUs.
- Comparación de estrategias de agregación: contrastar este checkpoint federado con el modelo "oficial" `ivelin/zk0-smolvla-fl` para evaluar el impacto del entrenamiento distribuido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación está pendiente y que el artefacto no reclama ninguna capacidad. Los únicos datos numéricos son las pérdidas de entrenamiento por cliente en la ronda final (rango 0,176-0,422, mediana 0,222), que no constituyen un benchmark de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 450 M de parámetros ocupan aproximadamente 1,8 GB; en fp16/bf16, unos 0,9 GB; en int8, unos 0,45 GB. A esto hay que sumar el codificador visual y los buffers de inferencia, por lo que conviene reservar al menos 4-6 GB en fp16.
- GPU recomendadas: cualquier GPU con 8 GB o más es suficiente para inferencia en fp16 (RTX 3060 Ti, RTX 4060, RTX 4090). Para entrenamiento federado con varios clientes simultáneos se recomienda A100, H100 o DGX Spark, que es la plataforma donde se generó el checkpoint.
- Cabe en GPU de consumo: sí, en RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090 y equivalentes con al menos 8 GB de VRAM.
- Opciones de despliegue: la librería `lerobot` es la vía natural de carga. No se han publicado variantes GGUF, por lo que llama.cpp y Ollama no son aplicables directamente sin conversión. vLLM y TGI no están orientados a modelos VLA de este tipo.
- Latencia y throughput: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `zk0bot/study001-fl-round30` | 450 M | no disponible | apache-2.0 | Hugging Face | Checkpoint federado de investigación, evaluación pendiente |
| `lerobot/smolvla_base` | ~450 M (variante smol) | no disponible | no disponible en esta ficha | Hugging Face | Modelo base sobre el que se construye este checkpoint |
| `ivelin/zk0-smolvla-fl` | no disponible | no disponible | no disponible en esta ficha | Hugging Face | Modelo "oficial" del proyecto zk0 según la model card |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo para producción: la model card lo describe como "study artifact — checkpoint backup" y aclara que no es el modelo distribuido del proyecto zk0.
- Evaluación pendiente: no hay benchmarks ni reclamación de capacidad, por lo que no debe usarse para tareas reales sin una evaluación previa.
- Sesgos: no documentados. Al derivar de un dataset de robótica no especificado, puede heredar sesgos de las demostraciones de entrenamiento.
- Riesgo de alucinación: aplicable en la medida en que SmolVLA incluye un componente de lenguaje; no hay datos específicos.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia apache-2.0: permite uso comercial, pero al ser un artefacto de investigación sin evaluación, el uso comercial no está justificado técnicamente.
- Dependencia de la librería `lerobot`: la carga requiere esta librería y el preprocesador D-9 empaquetado; sin él, los resultados pueden diferir.
- Trazabilidad: el hash sha256 y el tamaño del archivo están documentados, pero conviene verificarlos antes de usar el checkpoint en cualquier pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zk0bot/study001-fl-round30
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Modelo "oficial" del proyecto zk0: https://huggingface.co/ivelin/zk0-smolvla-fl
- Librería LeRobot: https://github.com/huggingface/lerobot
