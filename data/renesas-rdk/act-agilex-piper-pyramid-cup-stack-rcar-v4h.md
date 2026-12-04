# renesas-rdk/act-agilex-piper-pyramid-cup-stack-rcar-v4h

## Resumen

act-agilex-piper-pyramid-cup-stack-rcar-v4h es una política robótica basada en ACT (Action Chunking Transformer) publicada por el perfil renesas-rdk. No es un modelo de lenguaje: es un controlador de imitación entrenado con LeRobot que hace que un brazo robótico Agilex Piper coja vasos uno a uno y los apile formando una pirámide de tres vasos. El modelo recibe imágenes de una cámara lateral y otra montada en la muñeca, junto con el estado articular y la pose del efector final, y emite trozos de acción de 7 dimensiones con tamaño de chunk 30.

El modelo tiene 28.020.359 parámetros (unos 28 millones) y se distribuye en formato safetensors con un repositorio de 0,4 GB. Su interés radica en que está orientado explícitamente al despliegue sobre el SoC Renesas R-Car V4H, un chip de automoción con aceleración para visión y deep learning, lo que lo convierte en un ejemplo de política de manipulación de baja huella computacional para robótica embebida.

La licencia es Apache 2.0 y la librería de referencia es LeRobot. El repositorio incluye etiquetas de versión (rev-v1 a rev-v4) que mapean a repositorios originales de otro autor, lo que permite trazabilidad de las iteraciones del entrenamiento. No hay información publicada sobre idiomas, benchmarks ni datos de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación de LeRobot |
| Parametros totales | 28.020.359 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada multimodal por paso de control) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una arquitectura de aprendizaje por imitación que combina un codificador visual con un transformer que predice secuencias de acciones (chunks) en lugar de acciones individuales. En este caso, el modelo consume imágenes de dos cámaras (lateral y de muñeca), el estado articular y la pose del efector final, y produce chunks de 7 dimensiones con tamaño 30. Esta predicción por chunks reduce el error de compounding y suaviza el control, algo habitual en políticas ACT para manipulación.

El entrenamiento se realizó con LeRobot sobre el dataset renesas-rdk/pyramid_cup_stack, que contiene demostraciones de la tarea de apilado de vasos con el brazo Agilex Piper. No se dispone de información sobre el número de tokens, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en este dominio). La model card documenta cuatro versiones (rev-v1 a rev-v4) que corresponden a repositorios originales distintos, lo que sugiere iteraciones sucesivas del entrenamiento. No se detalla ninguna innovación técnica adicional más allá del uso estándar de ACT con múltiples cámaras y chunking de acciones.

## Capacidades

- Manipulación robótica de precisión: apilado de vasos en pirámide de tres unidades mediante agarre y colocación secuencial.
- Percepción multimodal: procesa imágenes de cámara lateral y de muñeca junto con estado propioceptivo (articulaciones y efector final).
- Predicción de acciones por chunks: emite secuencias de 7 dimensiones con tamaño de chunk 30, lo que permite control suave y reduce la frecuencia de inferencia.
- Aprendizaje por imitación: reproduce comportamientos demostrados en el dataset de entrenamiento.
- Despliegue en hardware embebido: orientado al SoC Renesas R-Car V4H.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Automatización de líneas de montaje ligera: el modelo puede integrarse en una celda con brazo Agilex Piper para apilar vasos o piezas cilíndricas similares, usando las dos cámaras para corregir la posición en tiempo real.
- Prototipado de políticas de imitación en robótica embebida: sirve como referencia para desplegar ACT en el R-Car V4H, evaluando latencia y consumo en un SoC de automoción.
- Investigación en aprendizaje por imitación: permite reproducir el pipeline de LeRobot con un dataset concreto y comparar variantes (rev-v1 a rev-v4) para estudiar la evolución del entrenamiento.
- Demostraciones de manipulación multi-cámara: útil para validar la fusión de cámara lateral y de muñeca en tareas de agarre y colocación.
- Benchmarking de despliegue en hardware Renesas: el modelo puede usarse como carga de trabajo representativa para medir throughput de inferencia en R-Car V4H frente a GPU de escritorio.
- Formación y docencia: ejemplo didáctico de política ACT con chunking de acciones y dataset público para prácticas de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 28 millones de parámetros en safetensors, la huella de pesos es de aproximadamente 0,11 GB en FP32, aunque el consumo real depende del codificador visual y de los buffers de inferencia.
- GPU recomendadas: no especificadas. El modelo está orientado al SoC Renesas R-Car V4H, no a GPU de escritorio.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de parámetros cabría en GPUs de consumo, pero no hay datos de latencia ni de requisitos de memoria del pipeline completo.
- Opciones de despliegue: LeRobot (librería de referencia), con descarga vía `hf download` y ejecución sobre el stack de LeRobot. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otras políticas ACT comparables ni métricas de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Especialización estrecha: el modelo solo está entrenado para la tarea de apilar vasos en pirámide; no generaliza a otras tareas sin reentrenamiento.
- Dependencia del entorno: el rendimiento depende de la configuración de cámaras, iluminación y del brazo Agilex Piper; cambios en el setup pueden degradar la política.
- Sin datos de benchmarks: no hay métricas publicadas de éxito, robustez ni latencia, lo que dificulta evaluar su fiabilidad en producción.
- Riesgo de alucinación no aplicable en el sentido de lenguaje, pero sí de acciones incorrectas fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución, pero no se detallan restricciones adicionales sobre el dataset ni sobre el hardware objetivo.
- Sin información sobre sesgos, idiomas ni contexto: al no ser un modelo de lenguaje, estas categorías no aplican, pero tampoco se documenta el dominio de validez.
- Despliegue en R-Car V4H: no se aportan cifras de consumo, latencia ni herramientas de compilación específicas para ese SoC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/renesas-rdk/act-agilex-piper-pyramid-cup-stack-rcar-v4h
- Dataset de entrenamiento: https://huggingface.co/datasets/renesas-rdk/pyramid_cup_stack
- Repositorio original rev-v1: https://huggingface.co/thanhnguyen23/pyramid_cup_stack_v1
- Repositorio original rev-v2: https://huggingface.co/thanhnguyen23/pyramid_cup_stack_v2
- Repositorio original rev-v3: https://huggingface.co/thanhnguyen23/pyramid_cup_stack_v3
- Repositorio original rev-v4: https://huggingface.co/thanhnguyen23/pyramid_cup_stack_v4
