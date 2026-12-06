# tsangb34/smolvla_tri_cylinder_right_100

## Resumen

smolvla_tri_cylinder_right_100 es una política robótica de tipo vision-language-action (VLA) ajustada por el usuario tsangb34 a partir del modelo base lerobot/smolvla_base. Está especializada en una única tarea de manipulación sobre el brazo SO-101 dentro del simulador MuJoCo so101-libero-mini: colocar el cilindro gris claro a la derecha del cubo rojo. El modelo consume el estado articular de 6 dimensiones y tres cámaras RGB de 256×256, y produce acciones de 6 dimensiones en bloques de 50.

Con 450 millones de parámetros y pesos en safetensors, el modelo es lo bastante compacto para ejecutarse en hardware de gama media, aunque su naturaleza multimodal (tres flujos de cámara) condiciona los requisitos de memoria. La licencia Apache 2.0 facilita su reutilización y modificación, incluso en contextos comerciales.

Su relevancia actual radica en el ecosistema LeRobot: demuestra el flujo completo de ajuste fino de un VLA base sobre una tarea concreta de simulación, con evaluación sistemática por checkpoints (hasta 96% de éxito a 60.000 y 80.000 pasos). Es un ejemplo práctico de cómo adaptar un modelo generalista de robótica a una tarea específica con un presupuesto de entrenamiento acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), política de imitación con entrada multimodal y salida de acciones en chunks |
| Parametros totales | 450.046.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje conversacional; procesa observaciones por paso) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible (instrucción en inglés en la model card; el modelo no es multilingüe en sentido estricto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es una política SmolVLA construida sobre lerobot/smolvla_base. La arquitectura combina un codificador visual que procesa tres cámaras RGB de 256×256 con el estado articular de 6 dimensiones del brazo SO-101, y genera acciones de 6 dimensiones predichas en bloques de 50 pasos (action chunking). Este esquema de predicción por chunks reduce la frecuencia de inferencia necesaria y mejora la estabilidad de las trayectorias.

El ajuste fino se realizó sobre el dataset so101_tri_cylinder_right_100, que cubre una única tarea en la simulación MuJoCo so101-libero-mini. El entrenamiento consistió en 80.000 pasos con batch size 32, learning rate 0.0001 y semilla 1000. Los pesos del repositorio corresponden al checkpoint final (paso 80.000). No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación; se trata de aprendizaje por imitación supervisada a partir de demostraciones.

## Capacidades

- Manipulación robótica de una sola tarea: colocar el cilindro gris claro a la derecha del cubo rojo.
- Percepción visual multimodal mediante tres cámaras RGB simultáneas.
- Procesamiento de instrucciones en lenguaje natural (en inglés) para condicionar la tarea.
- Predicción de acciones articulares de 6 dimensiones en chunks de 50.
- Control del brazo SO-101 en simulación MuJoCo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni razonamiento de múltiples pasos.
- No se documentan capacidades de generación de texto, código, matemáticas, audio ni visión general más allá del uso robótico.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como referencia reproducible de ajuste fino de un VLA base sobre una tarea concreta, con checkpoints y métricas de éxito publicados.
- Evaluación de políticas en simulación: permite comparar el efecto del número de pasos de entrenamiento sobre la tasa de éxito (72% a 20.000 pasos frente a 96% a 60.000-80.000).
- Desarrollo de pipelines LeRobot: el modelo se carga directamente con SmolVLAPolicy.from_pretrained y se integra en flujos de entrenamiento y evaluación existentes.
- Base para transferencia a otras tareas de manipulación: al derivar de smolvla_base, puede servir de punto de partida para ajustes posteriores en tareas similares del mismo simulador.
- Docencia y divulgación en robótica: ejemplo compacto (450 M de parámetros) de cómo un modelo VLA conecta percepción visual, estado articular e instrucciones de lenguaje.
- Pruebas de despliegue en simulación antes de transferir a hardware real: valida la lógica de control y la robustez de la política sin riesgo físico.
- Benchmarking de infraestructura de inferencia robótica: permite medir latencia y throughput con tres cámaras de 256×256 en distintas GPU.

## Benchmarks y rendimiento

Resultados de evaluación en simulación (50 episodios por checkpoint, intervalo de confianza Wilson al 95%):

| Checkpoint (pasos) | Éxitos | Tasa de éxito | IC 95% (Wilson) |
|---|---|---|---|
| 20.000 | 36/50 | 72% | [58,3%, 82,5%] |
| 40.000 | 47/50 | 94% | [83,8%, 97,9%] |
| 60.000 | 48/50 | 96% | [86,5%, 98,9%] |
| 80.000 | 48/50 | 96% | [86,5%, 98,9%] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors (aproximadamente 1,8 GB en fp32 o 0,9 GB en fp16), más el coste de procesar tres cámaras de 256×256, se estima un consumo moderado, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar ejecución en GPU de consumo, pero no se confirma en la información proporcionada.
- ¿Cabe en GPU de consumo? Probable por el tamaño del modelo (450 M de parámetros), pero no se documenta ni se garantiza.
- Opciones de despliegue: librería lerobot mediante SmolVLAPolicy.from_pretrained. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_tri_cylinder_right_100 | 450.046.176 | 3 cámaras 256×256 + estado 6-D | Tarea única SO-101 en MuJoCo | Apache 2.0 | Hugging Face (lerobot) |
| lerobot/smolvla_base | No disponible | Multimodal (VLA base) | Política generalista base | No disponible en la información | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos VLA en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea (colocar el cilindro gris claro a la derecha del cubo rojo) en un único entorno simulado; no generaliza a otras tareas ni a escenarios fuera de so101-libero-mini sin reentrenamiento.
- Entrenado exclusivamente en simulación: no se documenta validación en hardware real, por lo que el gap sim-to-real es un riesgo no cuantificado.
- Idiomas: la instrucción está en inglés; no se documenta soporte multilingüe.
- Sesgos: no se documentan sesgos conocidos, aunque al derivar de un modelo base y de un dataset específico, hereda las limitaciones de ambos.
- Alucinación: en el contexto robótico, el equivalente es la ejecución de trayectorias erróneas o no robustas; la tasa de fallo residual es del 4% en simulación (2 de 50 episodios a 60.000 y 80.000 pasos).
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base lerobot/smolvla_base y del dataset utilizado.
- Para producción: requiere validación adicional en el entorno objetivo, monitorización de fallos y posible ajuste fino con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsangb34/smolvla_tri_cylinder_right_100
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Resultados de evaluación: https://huggingface.co/tsangb34/smolvla_tri_cylinder_right_100/tree/main/eval
- Librería LeRobot: no disponible en la información proporcionada (referenciada como librería lerobot).
