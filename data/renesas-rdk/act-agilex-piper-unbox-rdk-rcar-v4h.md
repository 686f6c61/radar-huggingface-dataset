# renesas-rdk/act-agilex-piper-unbox-rdk-rcar-v4h

## Resumen

`act-agilex-piper-unbox-rdk-rcar-v4h` es una política robótica basada en ACT (Action Chunking Transformer) publicada por el perfil de Hugging Face `renesas-rdk`. El modelo aprende a controlar un brazo Agilex Piper para abrir una caja RDK, extraer la placa del interior y colocarla encima de la caja. Está entrenado con la librería LeRobot sobre el dataset `renesas-rdk/unbox_rdk` y está orientado al despliegue sobre el SoC Renesas R-Car V4H, un chip automotriz con aceleradores para visión e inferencia.

A diferencia de los modelos de lenguaje, se trata de un modelo de imitación (behavior cloning) que mapea observaciones sensoriales a acciones motoras. Las entradas son imágenes de una cámara lateral y una cámara de muñeca, junto con el estado articular y la pose del efector final; la salida es un chunk de acciones de 7 dimensiones. El repositorio contiene 28.020.359 parámetros en formato safetensors, con un tamaño aproximado de 0,7 GB.

Su relevancia es práctica: demuestra un pipeline completo de entrenamiento en LeRobot y despliegue en hardware embebido de Renesas para una tarea de manipulación concreta. El modelo se publica con licencia Apache 2.0 y cuenta con versiones etiquetadas (rev-v2 a rev-v6) que corresponden a repositorios originales del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 28.020.359 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Entradas | Imágenes de cámara lateral y de muñeca, estado articular, pose del efector final |
| Salidas | Chunks de acciones de 7 dimensiones |
| Dataset de entrenamiento | renesas-rdk/unbox_rdk |
| Hardware objetivo | Renesas R-Car V4H |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una arquitectura de transformer para imitación robótica que predice secuencias de acciones (chunks) en lugar de acciones individuales. Esto reduce el error de acumulación y mejora la estabilidad en tareas de manipulación de precisión. El modelo consume observaciones multimodales (dos cámaras y estado propioceptivo del robot) y produce un chunk de 7 dimensiones por paso de inferencia.

El entrenamiento se realizó con LeRobot sobre el dataset `renesas-rdk/unbox_rdk`, que contiene demostraciones de la tarea de desembalaje. No se dispone de información sobre el número de episodios, tokens o composición exacta del dataset, ni sobre el uso de técnicas de refuerzo o ajuste fino adicional. El modelo está pensado para ejecutarse en el SoC Renesas R-Car V4H, lo que condiciona el diseño hacia un cómputo moderado y baja latencia.

## Capacidades

- Control robótico de manipulación: ejecuta una secuencia de desembalaje (abrir caja, extraer placa, colocar sobre la caja) mediante chunks de acciones.
- Percepción multimodal: integra dos cámaras (lateral y de muñeca) con estado articular y pose del efector final.
- Imitación de políticas: reproduce comportamientos aprendidos de demostraciones humanas o teleoperadas.
- Predicción de chunks de acciones de 7 dimensiones, adecuada para brazos de 6-7 grados de libertad con pinza.
- Despliegue en hardware embebido: orientado al SoC Renesas R-Car V4H.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Automatización de líneas de ensamblaje: el modelo puede ejecutar la tarea de abrir una caja, extraer una placa y colocarla, integrándose en una celda robotizada con brazo Agilex Piper para tareas repetitivas de desembalaje.
- Validación de pipelines de LeRobot: sirve como referencia para equipos que quieran entrenar y desplegar políticas ACT con el mismo flujo de trabajo (dataset, entrenamiento, exportación a safetensors).
- Prototipado en hardware Renesas R-Car V4H: permite evaluar el rendimiento de inferencia de políticas robóticas en un SoC automotriz con aceleradores de visión.
- Investigación en imitation learning: base para comparar variantes de ACT, aumentar el dataset o aplicar técnicas de aumento de datos en tareas de manipulación.
- Demostraciones de robótica educativa: ejemplo reproducible de una tarea de manipulación completa con dos cámaras y estado propioceptivo.
- Benchmark interno de latencia y precisión: al estar orientado a un SoC concreto, sirve para medir el coste de inferencia de un transformer de 28 M de parámetros en hardware embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 28 M de parámetros en safetensors, el peso de los pesos es de decenas de MB, pero el consumo real depende del runtime y de las imágenes de entrada.
- GPU recomendadas: no disponible; el modelo está orientado al SoC Renesas R-Car V4H, no a GPU de escritorio.
- Compatibilidad con GPU de consumo: probable en GPUs con soporte para PyTorch y LeRobot, pero no confirmada en la información disponible.
- Opciones de despliegue: LeRobot (librería nativa); no se documentan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-agilex-piper-unbox-rdk-rcar-v4h | ACT (LeRobot) | 28.020.359 | no aplica | Apache 2.0 | Hugging Face |
| Políticas ACT genéricas de LeRobot | ACT | variable | no aplica | variable | Hugging Face / repositorios LeRobot |
| Políticas Diffusion Policy | Diffusion Policy | variable | no aplica | variable | Hugging Face / repositorios académicos |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una política de imitación entrenada con un dataset concreto, reproduce los sesgos y la distribución de las demostraciones; puede fallar ante variaciones de iluminación, posición de la caja o del brazo no vistas en entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erráticas fuera de distribución.
- Limitaciones de contexto o idioma: no procesa lenguaje ni texto; no tiene ventana de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue en un robot real requiere validación de seguridad independiente.
- Caveats para producción: la tarea está acotada al desembalaje de la caja RDK con un Agilex Piper; no se garantiza generalización a otras tareas, objetos o configuraciones de cámara. El modelo está orientado a un SoC específico (R-Car V4H) y su rendimiento en otras plataformas no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/renesas-rdk/act-agilex-piper-unbox-rdk-rcar-v4h
- Dataset de entrenamiento: https://huggingface.co/datasets/renesas-rdk/unbox_rdk
- Repositorio original rev-v2: https://huggingface.co/thanhnguyen23/unbox_rdk_policy_2
- Repositorio original rev-v3: https://huggingface.co/thanhnguyen23/unbox_rdk_policy_3
- Repositorio original rev-v4: https://huggingface.co/thanhnguyen23/unbox_rdk_policy_4
- Repositorio original rev-v5: https://huggingface.co/thanhnguyen23/unbox_rdk_policy_5
- Repositorio original rev-v6: https://huggingface.co/thanhnguyen23/unbox_rdk_policy_6
