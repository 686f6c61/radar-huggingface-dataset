# woozziam/pi05_r1lite_foldhoodie_joint_120k

## Resumen

pi05_r1lite_foldhoodie_joint_120k es un checkpoint de robótica que consiste en un ajuste fino del modelo base lerobot/pi05_base, la implementación de π0.5 en LeRobot v0.7.0. Lo publica el usuario woozziam y está especializado en una única tarea de manipulación: doblar una sudadera con capucha (FoldHoodie) con el robot Galaxea R1 Lite, un manipulador bimanual de 14 grados de libertad en espacio articular. El modelo consume observaciones multimodales (tres cámaras y el estado articular) y produce secuencias de acciones absolutas en el espacio de articulaciones.

El entrenamiento se realizó sobre 50 episodios (72.474 fotogramas a 31 fps) capturados el 13 de abril de 2026, con 120.000 pasos de optimización (unas 53 épocas), batch de 32, precisión bfloat16 y chunking de acciones de 30 pasos. El checkpoint corresponde al paso final del entrenamiento; el autor indica que, frente al checkpoint de 40k, la mejora se limita a reducir el error sobre los propios datos de entrenamiento, lo que sugiere saturación en la capacidad de generalización.

Es relevante como ejemplo de política visuomotora de tipo vision-language-action (VLA) ajustada a una tarea concreta y publicada con pesos abiertos en formato safetensors, lo que permite reproducir la inferencia con la librería LeRobot. No obstante, no se ha validado en el robot real, solo en evaluación de bucle abierto, y no se declara licencia, lo que limita su uso comercial sin aclaración previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5, implementación LeRobot v0.7.0); transformer multimodal con flujo de acciones |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible (las instrucciones de tarea están en inglés: "fold hoodie in half", "fold hood inward", "fold bottom inward") |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot); tokenizador incluido en la carpeta tokenizer/ |
| Espacio de estado/acción | 14 dimensiones: brazo izquierdo 6, brazo derecho 6, pinza izquierda 1, pinza derecha 1 |
| Entradas visuales | cabeza 720×1280, muñecas izquierda y derecha 360×640 |
| Chunk de acciones | 30 pasos |
| Tamaño del repositorio | 9,4 GB |

## Arquitectura y entrenamiento

El modelo se basa en π0.5, una política visuomotora que combina un codificador visual y lingüístico con un cabezal de generación de acciones, implementada en LeRobot v0.7.0. La salida es un chunk de 30 acciones absolutas de 14 dimensiones, que el autor describe como objetivos articulares; el entrenamiento usa acciones relativas excepto en las pinzas, y la inferencia se realiza recalculando cada 16 fotogramas y concatenando los fragmentos.

Los datos de entrenamiento provienen de la plataforma Galaxea R1 Lite con la tarea FoldHoodie (13 de abril de 2026): 50 episodios, 72.474 fotogramas a 31 fps, con instrucciones de subtarea por fotograma. La configuración es batch 32, 120.000 pasos (aproximadamente 53 épocas), bfloat16 y chunking de acciones de 30. No se documenta el uso de RLHF, DPO ni otras fases de alineación; se trata de un ajuste fino supervisado por imitación sobre el modelo base.

## Capacidades

- Generación de acciones motoras bimanuales de 14 dimensiones (6+6 articulaciones de brazo y 1+1 pinzas) condicionadas a observaciones visuales y al estado articular.
- Percepción multimodal con tres cámaras simultáneas (cabeza y dos muñecas) en resolución 720×1280 y 360×640.
- Seguimiento de instrucciones de tarea en lenguaje natural en inglés, con subtareas por fotograma ("fold hoodie in half", "fold hood inward", "fold bottom inward").
- Predicción de chunks de acción de 30 pasos con recálculo periódico cada 16 fotogramas.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso genérico ni otras capacidades de texto; es una política robótica, no un modelo conversacional.
- No se documenta capacidad multilingüe distinta del inglés para las instrucciones.

## Casos de uso

- Doblado automatizado de prendas con capucha: el modelo ejecuta la secuencia de plegado sobre el robot R1 Lite usando las tres cámaras y el estado articular de 14 dimensiones; es el escenario para el que fue entrenado y el único con datos de validación.
- Investigación en imitación visuomotora: sirve como referencia reproducible de un ajuste fino de π0.5 sobre un dataset pequeño (50 episodios), útil para estudiar sobreajuste y saturación entre checkpoints (40k frente a 120k).
- Evaluación de políticas en bucle abierto: el protocolo del autor (recalcular cada 16 fotogramas y medir error absoluto medio) puede replicarse para comparar variantes de entrenamiento o de preprocesado.
- Base para ajuste fino en tareas de manipulación bimanual similares: al partir de lerobot/pi05_base y publicar pesos en safetensors, puede reentrenarse con nuevos datasets de LeRobot manteniendo la interfaz de inferencia.
- Pruebas de integración en pipelines LeRobot: el código de carga con PI05Policy y make_pre_post_processors permite incorporar el modelo a un bucle de control con límites de velocidad articular.
- Docencia y divulgación sobre VLA: ejemplo concreto de cómo se estructura un checkpoint de robótica (observaciones, estado, tarea, chunk de acciones) para quienes se inician en LeRobot.
- No se recomienda su uso en producción sin validación en robot real, dado que el autor no lo ha probado físicamente.

## Benchmarks y rendimiento

Evaluación de bucle abierto del autor: recálculo cada 16 fotogramas y error absoluto medio frente a la referencia; brazos en grados, pinzas en escala 0-100.

| Condición | Brazos | Pinzas |
|---|---|---|
| Datos no vistos (2026-07-08, 5 episodios) | 2,05° | 1,91 |
| Datos de entrenamiento (2026-04-13, 10 episodios) | 0,29° | 0,20 |
| GR00T N1.6 entrenado 120k con los mismos datos, datos no vistos | 2,97° | 9,18 |
| Línea base de mantener la postura actual, datos no vistos | 3,41° | 8,45 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni métricas de éxito en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.143 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 8,3 GB, por lo que se necesita margen adicional para activaciones y tres flujos de cámara.
- GPU recomendadas: no documentadas por el autor; por tamaño, una GPU con 16 GB o más (RTX 4090, A100, H100) es un punto de partida razonable, aunque no está verificado.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas de 16-24 GB en bfloat16, sin confirmación del autor; no se documentan cuantizaciones alternativas.
- Opciones de despliegue: LeRobot (PI05Policy.from_pretrained) sobre CUDA; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El autor solo indica que la inferencia se recalcula cada 16 fotogramas y que conviene activar límites de velocidad articular porque la primera predicción puede desviarse unos 5° de la postura actual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (bucle abierto, datos no vistos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_r1lite_foldhoodie_joint_120k | 4.143 M | no disponible | 2,05° / 1,91 | no disponible | Hugging Face (woozziam) |
| GR00T N1.6 (120k, mismos datos) | no disponible | no disponible | 2,97° / 9,18 | no disponible | Referencia en la model card |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (lerobot) |

La comparación se limita a los datos aportados por el autor; no hay información sobre otros checkpoints de FoldHoodie ni sobre el rendimiento del modelo base sin ajuste.

## Limitaciones y advertencias

- No validado en robot real: todas las métricas son de bucle abierto; el autor advierte que la primera predicción puede desviarse unos 5° de la postura actual y recomienda límites de velocidad articular.
- Sobreajuste probable: la comparación 40k frente a 120k solo reduce el error sobre datos de entrenamiento (0,29° / 0,20), mientras que en datos no vistos el error es de 2,05° / 1,91.
- Dataset muy pequeño y de una sola sesión (50 episodios, 72.474 fotogramas del 13 de abril de 2026), lo que limita la generalización a otras prendas, posiciones o iluminaciones.
- Especialización estrecha: solo tres instrucciones de subtarea en inglés relacionadas con doblar una sudadera; no es un modelo de propósito general.
- Licencia no declarada: no se puede asumir uso comercial sin autorización explícita del autor.
- Riesgo de alucinación motora: como toda política de imitación, puede generar trayectorias plausibles pero incorrectas fuera de la distribución de entrenamiento.
- Sin información sobre sesgos, idiomas adicionales, cuantizaciones ni latencia; no apto para producción sin evaluación propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin revisión comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woozziam/pi05_r1lite_foldhoodie_joint_120k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- LeRobot (librería): https://github.com/huggingface/lerobot
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
