# vla-robot-sorting/smolvla-delta-eef-mix498

## Resumen

SmolVLA delta end-effector mix498 es un checkpoint de política robótica de visión-lenguaje-acción (VLA) obtenido mediante ajuste fino de `lerobot/smolvla_base` con la librería LeRobot. Lo publica el usuario `vla-robot-sorting` y está entrenado sobre el dataset simulado `panthera_delta_eef_mix498_cf3x` (RoboTwin/SAPIEN) con acciones de tipo delta end-effector, durante 10.000 pasos, batch de 8 y semilla 1000.

El modelo tiene 450.046.176 parámetros (aproximadamente 450 M) y se distribuye en formato safetensors con un tamaño de repositorio de 1,8 GB. Su propósito es servir como extractor congelado de características visión-lenguaje para la cabeza de pose de una aplicación modular de clasificación robótica, y como checkpoint de referencia para un kit de evaluación.

Es relevante porque ejemplifica el flujo actual de políticas VLA pequeñas y desplegables en hardware modesto, entrenadas íntegramente en simulación y empaquetadas con trazabilidad de experimentos. No obstante, se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA; detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base` y se ajusta con LeRobot sobre el dataset simulado `panthera_delta_eef_mix498_cf3x`, generado en RoboTwin/SAPIEN con acciones delta end-effector. El entrenamiento cubre 10.000 pasos con batch size 8 y semilla 1000; la model card no detalla la composición del dataset, el número de tokens, ni si se emplearon técnicas de RLHF o DPO (en robótica de manipulación habitualmente no aplican).

La model card indica que la aplicación modular de clasificación del repositorio `vla-robot-sorting` (`tools/modular`) lee las características visión-lenguaje congeladas de este checkpoint para alimentar su cabeza de pose. El kit de evaluación espera el checkpoint en la ruta `DAMH-Bridge/models/smolvla_delta_eef_mix498_010000/pretrained_model` bajo la raíz de datos. Todo el entrenamiento y la evaluación se realizaron únicamente en simulación.

## Capacidades

- Generación de acciones robóticas de tipo delta end-effector a partir de observaciones visuales y consignas de lenguaje, en el marco de una política VLA.
- Extracción de características visión-lenguaje congeladas para alimentar cabezas de pose o módulos posteriores de clasificación.
- Control de manipulación en entornos simulados RoboTwin/SAPIEN.
- Integración con el ecosistema LeRobot para carga, inferencia y evaluación.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (etiquetas think), visión general o audio: no disponibles; la modalidad de entrada es visión más lenguaje orientada a control.

## Casos de uso

- Clasificación de objetos en simulación: el checkpoint actúa como extractor congelado de características visión-lenguaje para la cabeza de pose de la aplicación modular `tools/modular`, permitiendo clasificar y localizar piezas en el entorno RoboTwin/SAPIEN.
- Investigación en políticas VLA pequeñas: con 450 M de parámetros y 1,8 GB de pesos, sirve como punto de partida reproducible (semilla 1000, 10.000 pasos) para comparar estrategias de ajuste fino sobre datasets de manipulación.
- Reproducción de experimentos: el kit de evidencia asociado (`vla-robot-sorting-evidence`) y la ruta esperada del checkpoint permiten replicar exactamente el pipeline de evaluación.
- Benchmarking de acciones delta end-effector: útil para medir el efecto de representar las acciones como desplazamientos del efector final frente a otras representaciones en tareas de sorting.
- Desarrollo de cabezas de pose sobre representaciones VLA: al exponer características congeladas, permite entrenar cabezas ligeras sin reentrenar el backbone completo.
- Prototipado de pipelines de robot learning en LeRobot: integrable en scripts de entrenamiento e inferencia de la librería para validar configuraciones antes de escalar a datasets reales.
- Docencia y formación en VLA: ejemplo compacto y con licencia permisiva (Apache 2.0) para ilustrar el ciclo completo de ajuste fino, empaquetado y evaluación de una política robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors (1,8 GB de repositorio), la inferencia en precisión completa requiere del orden de 2 GB de pesos más activaciones y buffers de visión, por lo que cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cualquier GPU consumer con 4-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) debería ser suficiente para inferencia, y GPUs de datacenter (A100, H100) para entrenamiento o evaluación a mayor escala.
- Cabe en GPU consumer: sí, según el tamaño de pesos indicado.
- Opciones de despliegue: LeRobot (librería nativa); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no son el formato habitual para políticas robóticas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-delta-eef-mix498 (este) | 450 M | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo base) |
| Otras políticas VLA de la familia SmolVLA | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con su modelo base `lerobot/smolvla_base`, del que este checkpoint es un ajuste fino sobre el dataset simulado `panthera_delta_eef_mix498_cf3x`. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en simulación (RoboTwin/SAPIEN); no hay evidencia de transferencia a robots reales.
- Específico de acciones delta end-effector y del dataset `panthera_delta_eef_mix498_cf3x`; su comportamiento fuera de esa distribución de tareas no está caracterizado.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de uso.
- No se publican benchmarks, métricas de éxito ni comparativas cuantitativas.
- La model card no documenta sesgos, riesgos de alucinación en el sentido textual ni limitaciones de contexto o idioma; al ser una política de control, el riesgo principal es de fallo de manipulación, no de generación de texto.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene conservar los avisos de licencia del modelo base.
- El checkpoint está ligado a una ruta de directorio concreta (`DAMH-Bridge/models/smolvla_delta_eef_mix498_010000/pretrained_model`) y a un kit de evaluación específico, lo que puede complicar su reutilización fuera de ese pipeline.
- Requiere la librería LeRobot y compatibilidad con el formato de pesos safetensors de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vla-robot-sorting/smolvla-delta-eef-mix498
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de evidencia y kit de evaluación: https://huggingface.co/datasets/vla-robot-sorting/vla-robot-sorting-evidence
- Repositorio de la aplicación: https://github.com/Nguyen-Hao-Khang/vla-robot-sorting
