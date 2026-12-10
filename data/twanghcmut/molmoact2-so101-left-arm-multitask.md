# twanghcmut/molmoact2-so101-left-arm-multitask

## Resumen

MolmoAct2 SO101 Left Arm Multitask es un modelo de visión-lenguaje-acción (VLA) para robótica, desarrollado por el usuario twanghcmut sobre el modelo base allenai/MolmoAct2-SO100_101 de AllenAI. Se trata de un ajuste fino completo (full finetune) del modelo base sobre 11 tareas de manipulación con un brazo robótico SO101, unificadas en un único conjunto multitarea. El modelo resuelve el problema de controlar un brazo robótico de 5 articulaciones más pinza a partir de instrucciones en lenguaje natural e imágenes de cámara, generando trayectorias de articulaciones absolutas.

La relevancia de este modelo radica en que un único checkpoint cubre las 11 tareas, seleccionando el comportamiento mediante la instrucción de lenguaje, lo que simplifica el despliegue en comparación con mantener un modelo por tarea. Está implementado como política dentro del ecosistema LeRobot de Hugging Face, lo que facilita su entrenamiento y uso con flujos de trabajo estándar.

El modelo cuenta con aproximadamente 5.440 millones de parámetros totales (5.05B entrenables), opera a 30 fps con dos cámaras (vista superior y vista de muñeca) y genera chunks de 30 pasos de acción. El repositorio ocupa 12 GB en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en MolmoAct2, política LeRobot molmoact2 |
| Parámetros totales | 5.442.196.272 (~5.44B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (instrucciones en inglés en el entrenamiento) |
| Licencia | no disponible (derivado de allenai/MolmoAct2-SO100_101; aplican sus términos) |
| Formato de pesos | safetensors |
| Dimensión estado/acción | 6 (5 articulaciones + pinza) |
| Cámaras | observation.images.top (360×640), observation.images.wrist (480×640) |
| Chunk de acción | 30 pasos (n_action_steps=30) |
| Frecuencia de control | 30 fps |
| Tipo de acción | objetivos absolutos de articulación |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del VLM-acción MolmoAct2-SO100_101 de AllenAI, implementado como política `molmoact2` dentro de LeRobot. La arquitectura combina un modelo de visión-lenguaje con un experto de acción que genera chunks de 30 pasos de objetivos absolutos de articulación. El estado y la acción se normalizan mediante cuantiles q01/q99 propios del dataset, almacenados en los ficheros de pre/post-procesado; no se usan joint_signs ni joint_offsets.

El entrenamiento se realizó con el trainer upstream de LeRobot (commit b6ec0060 del 10 de septiembre de 2026), con full finetune (train_mode_vlm=fft) y embeddings congelados, sumando 5.05B parámetros entrenables. Se ejecutaron 24.000 pasos con batch size 32 (768k muestras, equivalentes a 3.0 épocas) sobre 551 episodios y 253.745 fotogramas. Se usó AdamW con LR coseno (200 warmup, pico 1e-5 para el VLM y 5e-5 para el experto de acción, decaimiento a 1e-6), flow matching con 8 pasos de flujo por muestra y knowledge insulation desactivado. El mismo presupuesto de datos y muestras se empleó en los modelos hermanos pi05 y gr00t-n1d7 del mismo autor.

## Capacidades

- Control robótico de un brazo SO101 (izquierdo) de 5 articulaciones más pinza mediante instrucciones en lenguaje natural.
- Ejecución de 11 tareas de manipulación distintas con un único checkpoint, seleccionadas por la instrucción textual exacta.
- Percepción visual dual: cámara superior (overhead) y cámara de muñeca (wrist).
- Generación de chunks de acción de 30 pasos de objetivos absolutos de articulación a 30 fps.
- Tareas de pick-and-place: recoger cubos (rojo, azul, amarillo, naranja) y colocarlos en una olla de acero.
- Tareas de apilamiento: apilar cubo amarillo sobre naranja, bloques naranjas, cubos rojos o azules.
- Tareas de razonamiento espacial simple: equilibrar cubos rojos y azules en una tabla de madera, ordenar cubos azules de menor a mayor.
- Tareas de manipulación compuesta: introducir un cubo en un cubo hueco naranja y recolocarlo, cerrar la tapa de la olla.
- No soporta tool calling ni function calling en el sentido de LLM; la interfaz es la política de acción.
- No se documentan capacidades multilingües; las instrucciones de entrenamiento están en inglés y el modelo no ha sido entrenado con paráfrasis.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo recoge cubos de colores y los deposita en una olla de acero siguiendo la instrucción exacta, adecuado para prototipos de manipulación con el brazo SO101 en entornos controlados.
- Apilamiento de objetos: permite apilar cubos y bloques (amarillo sobre naranja, bloques naranjas) usando la cámara superior y de muñeca para localizar y alinear las piezas, útil en tareas de ensamblaje simple.
- Clasificación y ordenación por tamaño: la tarea de ordenar cubos azules de menor a mayor demuestra capacidad de razonamiento visual sobre atributos de los objetos, aplicable a líneas de selección.
- Manipulación de contenedores: introducir un cubo en un cubo hueco y recolocarlo, o cerrar la tapa de una olla, sirve para validar habilidades de manipulación compuesta en investigación robótica.
- Razonamiento espacial con restricciones: la tarea de equilibrar el número de cubos rojos y azules en una tabla de madera es útil para estudiar planificación guiada por instrucciones en entornos de benchmark.
- Base para ajuste fino en nuevas tareas: al ser un full finetune sobre MolmoAct2-SO100_101 integrado en LeRobot, puede servir como punto de partida para entrenar variantes con `lerobot-train --policy.type=molmoact2` en otros conjuntos de datos.
- Evaluación comparativa de políticas VLA: al compartir datos y presupuesto de muestras con las variantes pi05 y gr00t-n1d7 del mismo autor, permite comparar el rendimiento de distintas arquitecturas en las mismas 11 tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5.44B parámetros en safetensors (12 GB de repositorio), la inferencia en precisión completa requiere aproximadamente 11 GB solo para pesos, más memoria para activaciones y las dos cámaras de entrada.
- GPU recomendadas: no disponible; por tamaño, una GPU con al menos 16-24 GB de VRAM sería necesaria para precisión completa, y una A100 o H100 para entrenamiento o inferencia con mayor margen.
- ¿Cabe en GPU de consumo? No confirmado; probablemente en GPUs de 24 GB (RTX 3090/4090) en precisión reducida, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot (librería `lerobot`, política `MolmoAct2Policy`), con `from_pretrained` y `make_pre_post_processors`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles; el control opera a 30 fps con chunks de 30 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twanghcmut/molmoact2-so101-left-arm-multitask | ~5.44B | no disponible | 11 tareas SO101 | no disponible (derivado de AllenAI) | Hugging Face, LeRobot |
| twanghcmut/pi05-so101-left-arm-multitask | no disponible | no disponible | 11 tareas SO101 | no disponible | Hugging Face, LeRobot |
| twanghcmut/gr00t-n1d7-so101-left-arm-multitask | no disponible | no disponible | 11 tareas SO101 | no disponible | Hugging Face, LeRobot |
| allenai/MolmoAct2-SO100_101 | ~5.44B (base) | no disponible | pretraining SO100/101 | no disponible | Hugging Face |

Los tres modelos del mismo autor comparten datos y presupuesto de muestras (768k), lo que permite una comparación controlada de arquitecturas; no se dispone de métricas de rendimiento publicadas para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo responde a las instrucciones exactas de las 11 tareas, incluida la puntuación final; no ha sido entrenado con paráfrasis, por lo que variaciones en el texto pueden degradar el comportamiento.
- Está especializado en un único robot (SO101 izquierdo) y una configuración de cámaras concreta; no es transferible directamente a otros brazos o montajes sin reentrenamiento.
- La normalización depende de las estadísticas q01/q99 del dataset de entrenamiento; el despliegue debe usar los ficheros de pre/post-procesado del repositorio.
- Riesgo de alucinación y errores de manipulación en escenarios fuera de la distribución de entrenamiento (objetos, iluminación o posiciones distintas).
- Sesgos conocidos: no documentados; al entrenarse con 551 episodios de un único operador y entorno, puede heredar sesgos de esa configuración.
- Licencia no disponible explícitamente; al ser derivado de allenai/MolmoAct2-SO100_101, aplican los términos del modelo base, que deben verificarse antes de uso comercial.
- Idiomas: las instrucciones están en inglés; no se documenta soporte multilingüe.
- El modelo está pensado para investigación y prototipado; no se documentan garantías de seguridad para operación en entornos reales con personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/molmoact2-so101-left-arm-multitask
- Modelo base: https://huggingface.co/allenai/MolmoAct2-SO100_101
- Repositorio oficial de MolmoAct2: https://github.com/allenai/molmoact2
- LeRobot: https://github.com/huggingface/lerobot
- Colección de datasets SO101 LeftArmOnly Task: https://huggingface.co/collections/hungho77/so101-leftarmonly-task
- Modelo hermano pi05: https://huggingface.co/twanghcmut/pi05-so101-left-arm-multitask
- Modelo hermano gr00t-n1d7: https://huggingface.co/twanghcmut/gr00t-n1d7-so101-left-arm-multitask
