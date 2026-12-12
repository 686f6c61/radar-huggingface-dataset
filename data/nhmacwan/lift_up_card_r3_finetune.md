# nhmacwan/lift_up_card_r3_finetune

## Resumen

`nhmacwan/lift_up_card_r3_finetune` es una política robótica entrenada con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. No es un modelo de lenguaje: es un controlador neuronal que mapea observaciones (imágenes de cámara y estado de las articulaciones) a acciones de un robot, entrenado a partir de demostraciones teleoperadas. El autor lo publica como fine-tuning de una política base bimanual, orientada a la tarea de levantar una tarjeta ("lift up card").

El modelo tiene 90.285.516 parámetros en formato safetensors y ocupa 0,4 GB en el repositorio, lo que lo sitúa en el rango de las políticas ACT (Action Chunking Transformer) típicas de LeRobot. La model card no especifica la arquitectura exacta, aunque el comando de entrenamiento de ejemplo emplea `--policy.type=act`, lo que sugiere fuertemente que se trata de una política ACT o derivada.

Su relevancia es acotada: es un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, pensado para reproducir un experimento concreto de manipulación bimanual sobre un robot tipo SO-100. Resulta útil como ejemplo práctico de fine-tuning de políticas robóticas con LeRobot y como punto de partida para quien quiera replicar el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card sugiere ACT, Action Chunking Transformer) |
| Parametros totales | 90.285.516 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. El tag `lerobot` y el comando `--policy.type=act` de la model card apuntan a una política ACT, un transformer encoder-decoder que predice secuencias de acciones ("chunks") a partir de observaciones visuales y de estado propio, con un cuello de botella latente de estilo VAE para modelar la multimodalidad de las demostraciones humanas. Los 90,3 M de parámetros son coherentes con las variantes ACT estándar de LeRobot.

El entrenamiento se realizó por imitación supervisada sobre el dataset `nhmacwan/lift_up_card_from_base_bimanual_dagger_r3`, cuyo nombre indica recogida de datos con DAgger (Dataset Aggregation) en configuración bimanual, partiendo de una política base. No se especifican el número de episodios, la composición del dataset, ni si hubo aumentos de datos. No hay evidencia de RLHF, DPO ni de ninguna técnica de alineación, algo esperable en una política robótica.

## Capacidades

- Control robótico por imitación: genera comandos de acción a partir de observaciones visuales y del estado de las articulaciones.
- Manipulación bimanual: el dataset de entrenamiento es bimanual, por lo que la política está pensada para coordinar dos brazos.
- Ejecución de una tarea concreta: levantar una tarjeta ("lift up card"), no una política generalista.
- Predicción de secuencias de acciones (action chunking), si efectivamente es ACT.
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de imitación: cargar la política y evaluarla sobre el robot SO-100 con `lerobot-record` para verificar el comportamiento aprendido en la tarea de levantar la tarjeta.
- Fine-tuning sobre una política base: sirve como punto de partida documentado para ajustar una política bimanual con nuevos datos DAgger.
- Benchmark interno de manipulación: comparar el éxito de esta política frente a otras variantes entrenadas con el mismo dataset.
- Docencia y formación: ejemplo real de pipeline completo LeRobot (dataset, entrenamiento, evaluación) para cursos de robótica de aprendizaje.
- Investigación en DAgger: analizar cómo el refinamiento iterativo con datos agregados mejora la robustez de una política base.
- Prototipado de automatización de pick-and-place: adaptar la política a tareas de recogida y elevación de objetos planos en entornos controlados.
- Base para evaluación de sim-to-real: probar la transferencia de una política entrenada en un setup concreto a variaciones de iluminación o posición de cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 90,3 M de parámetros en fp32, los pesos ocupan unos 0,36 GB; la inferencia completa con buffers de activaciones se mantiene holgadamente por debajo de 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con CUDA y al menos 4 GB de VRAM; una RTX 3060, RTX 4090 o A100 son suficientes. Para entrenamiento, se recomienda al menos 8-16 GB por el tamaño de lote y las imágenes de entrada.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660 en adelante).
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con backend PyTorch/CUDA. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles. En ACT, la latencia de inferencia suele ser de decenas de milisegundos por chunk de acciones en GPU consumer, pero no hay datos publicados para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| nhmacwan/lift_up_card_r3_finetune | 90,3 M | Política ACT (probable), bimanual | apache-2.0 | Hugging Face, 0 descargas |
| Políticas ACT de referencia de LeRobot | ~80-90 M (típico) | ACT | apache-2.0 | Hugging Face / repo LeRobot |
| Políticas Diffusion Policy | variable (decenas de M) | Diffusion Policy | MIT / apache-2.0 | Repos de investigación |
| Políticas π0 (Physical Intelligence) | miles de M | VLA generalista | no disponible | no disponible |

No hay datos de rendimiento publicados para este modelo, por lo que la comparación cuantitativa con alternativas no es posible.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea (levantar una tarjeta) en un setup concreto; no generaliza a otras tareas ni objetos sin reentrenamiento.
- Dependencia del hardware: el comportamiento está acoplado a la configuración física (robot SO-100, cámaras, calibración) usada durante la recogida de datos.
- Sin datos de evaluación: no hay métricas de tasa de éxito, robustez ni generalización publicadas.
- Riesgo de sobreajuste al dataset: al ser un fine-tuning sobre un dataset DAgger concreto, puede fallar ante distribuciones de observación no vistas.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sin información sobre sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero sí puede heredar sesgos de las demostraciones humanas (posiciones, velocidades, estrategias de agarre).
- No es un modelo de lenguaje: no debe usarse para generación de texto, código ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhmacwan/lift_up_card_r3_finetune
- Dataset de entrenamiento: https://huggingface.co/datasets/nhmacwan/lift_up_card_from_base_bimanual_dagger_r3
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
