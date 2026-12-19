# sodaplanet90109/act-manual

## Resumen

`act-manual` es una política de robótica basada en Action Chunking Transformer (ACT), publicada por el usuario sodaplanet90109 en Hugging Face y entrenada con la librería LeRobot. Su tarea es el control de un brazo robótico Franka Panda en simulación (Isaac Sim) para recoger tres bloques de colores y depositarlos en una caja de almacenamiento. No es un modelo de lenguaje: es un modelo de imitación (imitation learning) que mapea observaciones visuales (vistas frontal y de muñeca) y estado del robot a acciones de control.

El modelo se entrenó con 20 demostraciones recogidas manualmente mediante teleoperación por teclado, que suman 61.979 fotogramas a 60 FPS, durante 20.000 pasos de entrenamiento con un tamaño de lote de 8 y tasa de aprendizaje de 1e-5. El repositorio ocupa 0,2 GB y los metadatos del Hub indican 51.673.736 parámetros en los pesos.

Su relevancia es limitada y experimental: la propia model card reporta una tasa de éxito de 0/5 (0 %) en evaluación pública en Isaac Sim 5.1.0, porque las posiciones iniciales evaluadas quedaban fuera de la cobertura espacial demostrada. Se trata, por tanto, de un artefacto preliminar para investigar teleoperación por teclado e imitación en manipulación robótica, no de una política lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parámetros totales | 51.673.736 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | LeRobot |
| Tarea | Manipulación robótica: recoger 3 bloques y colocarlos en una caja |
| Entradas | 2 vistas de cámara (frontal y de muñeca) |
| Chunk size | 100 |
| FPS de entrenamiento | 60 |
| Pasos de entrenamiento | 20.000 |
| Tamaño de lote | 8 |
| Tasa de aprendizaje | 1e-5 |
| Pérdida final de entrenamiento | 0,098 |
| Demostraciones | 20 (61.979 fotogramas) |
| Entorno de evaluación | Isaac Sim 5.1.0 |
| Tasa de éxito evaluada | 0/5 (0 %) |

## Arquitectura y entrenamiento

El modelo implementa una política ACT (Action Chunking Transformer), un transformer de imitación que predice bloques de 100 acciones futuras (chunk size 100) a partir de observaciones visuales de dos cámaras (frontal y de muñeca) y del estado del robot. La arquitectura ACT combina un codificador visual con un transformer que genera secuencias de acciones de forma autorregresiva por chunks, técnica habitual en LeRobot para manipulación con datos limitados.

El entrenamiento se realizó con 20 demostraciones teleoperadas por teclado en Isaac Sim, que totalizan 61.979 fotogramas a 60 FPS, durante 20.000 pasos con lote de 8 y tasa de aprendizaje de 1e-5, alcanzando una pérdida final de 0,098. No se indica en la información disponible si hubo aumento de datos, regularización adicional o fases de refinamiento posteriores. La propia model card señala que el conjunto de datos tenía una cobertura espacial limitada, lo que explica que todas las posiciones iniciales de los objetos en la evaluación quedaran fuera del rango demostrado.

## Capacidades

- Control de un brazo robótico Franka Panda en simulación (Isaac Sim) para una tarea concreta de pick-and-place de tres bloques.
- Política de imitación visual-motora que consume dos vistas de cámara (frontal y de muñeca) y produce acciones en chunks de 100 pasos.
- Entrenamiento y despliegue dentro del ecosistema LeRobot.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general ni capacidades multilingües.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Investigación en imitación con datos escasos: el modelo sirve como punto de partida para estudiar cómo se comporta ACT con solo 20 demostraciones y qué cobertura espacial mínima necesita para generalizar.
- Validación de pipelines de teleoperación por teclado: permite comprobar de extremo a extremo el flujo de captura de demostraciones, entrenamiento con LeRobot y evaluación en Isaac Sim antes de escalar a más datos.
- Reproducción de experimentos en simulación: al estar entrenado y evaluado en Isaac Sim 5.1.0 con 60 FPS y dos cámaras, es útil como referencia reproducible para comparar variantes de ACT.
- Estudio de fallos por cambio de distribución: la tasa de éxito de 0/5 con posiciones fuera de la cobertura demuestra un caso claro de distribución desplazada, útil para diseñar protocolos de evaluación y aumento de datos.
- Base para ampliación del dataset: el modelo y el dataset asociado (`sodaplanet90109/toy-blocks-manual`) permiten reentrenar añadiendo demostraciones con mayor cobertura espacial y medir la mejora.
- Prototipado docente de robótica con aprendizaje por imitación: por su tamaño reducido (0,2 GB) y su dependencia de LeRobot, es adecuado para prácticas de laboratorio sobre políticas visomotoras.
- No es adecuado para despliegue en producción real: la tasa de éxito reportada es 0 % y no hay licencia declarada.

## Benchmarks y rendimiento

| Evaluación | Entorno | Ensayos | Resultado |
|---|---|---|---|
| Tasa de éxito de la tarea | Isaac Sim 5.1.0 | 5 | 0/5 (0 %) |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de robótica) en la información disponible. La única métrica de entrenamiento reportada es la pérdida final de 0,098 tras 20.000 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,2 GB y los pesos suman 51.673.736 parámetros, por lo que la inferencia en precisión completa debería caber en GPUs de consumo, pero no se documenta el consumo real.
- GPU recomendadas: no disponible; el entrenamiento se realizó en Isaac Sim 5.1.0, que requiere una GPU compatible con RTX para renderizado en tiempo real, pero no se especifica el modelo usado.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, aunque no se confirma en la model card.
- Opciones de despliegue: LeRobot (librería declarada) e Isaac Sim 5.1.0 para evaluación; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el entrenamiento y la evaluación se realizan a 60 FPS en simulación, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, dentro de LeRobot existen otras políticas de imitación (por ejemplo, variantes de ACT y Diffusion Policy) entrenadas con datasets propios, pero no se han aportado parámetros, contexto ni resultados de evaluación de esas alternativas, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-manual | 51.673.736 | no aplica | 0/5 (0 %) en Isaac Sim 5.1.0 | no disponible | Hugging Face |
| Alternativas ACT/Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tasa de éxito de 0/5 (0 %) en la evaluación pública: el modelo no completa la tarea en las condiciones evaluadas.
- Cobertura espacial muy limitada: solo 20 demostraciones, y todas las posiciones iniciales evaluadas quedaron fuera del rango demostrado.
- Entrenado exclusivamente en simulación (Isaac Sim 5.1.0); no hay evidencia de transferencia a un robot físico.
- Tarea única y muy específica (tres bloques y una caja); no generaliza a otras tareas ni objetos.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución más allá de lo indicado en la model card.
- Modelo preliminar y experimental según el propio autor; no apto para producción.
- Dependencia de la pila LeRobot e Isaac Sim, lo que condiciona la reproducibilidad fuera de ese entorno.
- No se documentan requisitos de hardware ni latencias de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sodaplanet90109/act-manual
- Dataset asociado: https://huggingface.co/datasets/sodaplanet90109/toy-blocks-manual
- LeRobot (librería declarada): no se proporciona enlace en la información disponible
- Isaac Sim 5.1.0 (entorno de evaluación): no se proporciona enlace en la información disponible
