# nerako/pi05-spatial-reasoning-vla-sft-25k

## Resumen

π0.5 Spatial Reasoning VLA SFT · 25k es un policy de robótica de tipo vision-language-action (VLA) publicado por el usuario nerako en Hugging Face. Se trata de un fine-tuning del checkpoint π0.5 DROID joint-position de JSLdr, entrenado durante 25.000 actualizaciones del optimizador para una tarea concreta: seleccionar y agarrar el objeto indicado mediante una instrucción en inglés en escenas de mesa simuladas con cuatro objetos. El modelo se distribuye como pesos PyTorch compatibles con el framework openpi.

El modelo resuelve el problema de mapear una instrucción en lenguaje natural, dos vistas RGB (externa y de muñeca) y el estado articular de un brazo Panda a una secuencia de comandos de control. Es relevante para quien investiga en manipulación robótica guiada por lenguaje y necesita un checkpoint reproducible con datos de entrenamiento publicados, estadísticas de normalización incluidas y metadatos de entrenamiento portables.

Con 3.616.757.520 parámetros (unos 3,6 mil millones), el modelo se apoya en la arquitectura π0.5 de Physical Intelligence, adaptada a la interfaz DROID. La licencia del checkpoint no está declarada en la información disponible, aunque los datasets de entrenamiento se publican bajo CC BY-NC 4.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 de openpi, en PyTorch |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (instrucciones en inglés) |
| Licencia | no disponible en el checkpoint; los datasets de entrenamiento son CC BY-NC 4.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `optimizer.pt`, `metadata.pt`, `training_config.json` y `assets/droid/norm_stats.json` |
| Entradas | Imagen RGB externa 224 × 224, imagen RGB de muñeca 224 × 224, instrucción en inglés, 7 posiciones articulares Panda en radianes, estado del gripper |
| Salidas | Chunk de 15 pasos de control a 15 Hz; 7 coordenadas de articulaciones relativas + 1 comando de gripper (0 abierto, 1 cerrado); cabeza de acción con padding a 32 dimensiones |
| Framework | openpi (revisión `215abfb217dbac7d5f1273282331b9b1866c0479`) |
| Tamaño del repo | 20,9 GB |

## Arquitectura y entrenamiento

El modelo es un policy VLA construido sobre la configuración π0.5 de openpi en PyTorch. Recibe dos imágenes RGB de 224 × 224 (vista externa y vista de muñeca), una instrucción textual, siete posiciones articulares del brazo Panda y el estado del gripper. La salida es un chunk de 15 acciones a 15 Hz: las siete primeras coordenadas son objetivos articulares relativos a las posiciones medidas al inicio del chunk y la octava es el comando del gripper. La cabeza de acción está rellenada hasta 32 dimensiones, pero solo las ocho primeras fueron supervisadas. La inferencia aplica las estadísticas de normalización DROID de `assets/droid/norm_stats.json`; tras invertir la normalización hay que sumar las posiciones articulares observadas para recuperar los objetivos absolutos.

El fine-tuning parte del checkpoint DROID joint-position π0.5 de JSLdr (revisión `8f3d40c02b2d39fc38d52153ae9eaf0c5ef03dbf`) y se ejecutó durante 25.000 actualizaciones. Los dos releases de Stage 2 suman 20.800 demostraciones; el split agrupó identificadores de caso repetidos y disposiciones repetidas de assets en los slots de la escena, y luego estratificó por escena y tarea. El conjunto de entrenamiento contiene 18.720 demostraciones y 1.292.133 ventanas de acción completas; validación y test contienen 1.040 demostraciones cada uno. Se usó batch global de 64, bfloat16, AdamW, warmup de 300 actualizaciones y schedule coseno con pico de `1e-5`; el schedule guardado estaba configurado para 30.000 actualizaciones y este checkpoint corresponde al estado tras la actualización 25.000.

## Capacidades

- Selección y agarre de objetos guiado por instrucción en inglés en escenas de mesa simuladas con cuatro objetos.
- Percepción visual multimodal mediante dos cámaras RGB (externa y de muñeca) a 224 × 224.
- Generación de chunks de acción de 15 pasos a 15 Hz con control articular relativo y comando binario de gripper.
- Control de un brazo Panda de 7 grados de libertad en posición articular.
- Comprensión de instrucciones en lenguaje natural para desambiguar el objeto objetivo entre varios candidatos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en manipulación guiada por lenguaje: el modelo sirve como policy de referencia para experimentos de grasping condicionado por instrucción en entornos simulados de cuatro objetos, con datos de entrenamiento y estadísticas de normalización publicados.
- Reproducción de experimentos: al incluir `optimizer.pt`, `metadata.pt` y `training_config.json`, permite reanudar el entrenamiento desde la actualización 25.000 y replicar el schedule configurado.
- Evaluación de fine-tuning sobre DROID: útil para medir cómo un ajuste de 25.000 pasos sobre el checkpoint DROID joint-position afecta al comportamiento de grasping en escenas controladas.
- Benchmarking de políticas VLA: sirve como baseline en comparativas de éxito de agarre en mesa con cuatro objetos, siempre que se mida el éxito en bucle cerrado, algo que el autor indica que aún no se ha medido.
- Docencia y prototipado en robótica: permite montar un pipeline openpi completo (cámaras, estado articular, normalización DROID) sin entrenar desde cero.
- Desarrollo de sistemas de control articular: el formato de salida relativo con recuperación de objetivos absolutos sirve de plantilla para integrar el policy en un controlador de brazo Panda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el éxito de agarre en bucle cerrado de este checkpoint no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3,6 mil millones de parámetros en bfloat16 los pesos ocupan en torno a 7,2 GB, más el estado del optimizador si se reanuda el entrenamiento (que eleva el requisito muy por encima del de inferencia).
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs de 16 GB o más en precisión completa de inferencia, aunque el autor no publica requisitos.
- Cabe en GPU de consumo: previsiblemente en modelos con 16 GB o más de VRAM, aunque no está confirmado por el autor.
- Opciones de despliegue: openpi en PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son frameworks de LLM, no de políticas VLA).
- Latencia y throughput: no disponible; el control opera a 15 Hz con chunks de 15 pasos, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nerako/pi05-spatial-reasoning-vla-sft-25k | 3,62 B | no disponible | VLA de grasping guiado por instrucción | no disponible (datasets CC BY-NC 4.0) | Hugging Face, 0 descargas |
| JSLdr/pi05-droid-jointpos-agentic-vla-v2 (modelo base) | no disponible | no disponible | VLA DROID joint-position | no disponible | Hugging Face |
| π0.5 original (Physical Intelligence) | no disponible en la información | no disponible | VLA generalista | no disponible en la información | Referencia de arquitectura, sin datos de descarga en esta ficha |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- El éxito de agarre en bucle cerrado no se ha medido; no hay evidencia publicada de rendimiento real en el entorno objetivo.
- El modelo está entrenado exclusivamente para escenas simuladas de mesa con cuatro objetos; no se documenta generalización a otros entornos, números de objetos o tareas.
- Solo admite instrucciones en inglés y un brazo Panda de 7 grados de libertad con gripper binario; no es un modelo de propósito general.
- La licencia del checkpoint no está declarada; los datasets de entrenamiento son CC BY-NC 4.0, lo que restringe el uso comercial de los datos y condiciona cualquier explotación del modelo derivado.
- Riesgo de alucinación y sesgos: no documentado por el autor; al ser un policy de acciones, el fallo se manifiesta como comandos incorrectos o agarres fallidos, no como texto inventado.
- El checkpoint corresponde a la actualización 25.000 de un schedule configurado para 30.000; no es el estado final del entrenamiento previsto.
- Requiere descargar el modelo y los assets en el mismo directorio e instanciar `PI0Pytorch` con la configuración de `training_config.json`; un uso incorrecto de la normalización DROID invalida las acciones.
- El repositorio ocupa 20,9 GB e incluye estado del optimizador, lo que complica el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerako/pi05-spatial-reasoning-vla-sft-25k
- Modelo base: https://huggingface.co/JSLdr/pi05-droid-jointpos-agentic-vla-v2
- Dataset Stage 2, parte uno: https://huggingface.co/datasets/nerako/Spatial-Reasoning-VLA-SFT
- Dataset Stage 2, parte dos: https://huggingface.co/datasets/nerako/Spatial-Reasoning-VLA-SFT-Stage2-Part2
