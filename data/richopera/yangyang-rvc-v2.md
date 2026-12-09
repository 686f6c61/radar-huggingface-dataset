# Richopera/Yangyang-rvc-v2

## Resumen

Yangyang-rvc-v2 es un modelo de conversión de voz (voice conversion, VC) basado en la arquitectura RVC v2 (Retrieval-based Voice Conversion) y entrenado con el framework Applio. Lo desarrolla el usuario Richopera y convierte pistas vocales existentes en la voz de Yangyang, personaje del videojuego Wuthering Waves, con doblaje en chino a cargo de 虫虫. A diferencia de los modelos texto-a-voz como GPT-SoVITS, este modelo recibe audio como entrada, no texto, y su aplicación principal es la conversión de voz cantada (singing voice conversion, SVC) para producir covers a partir de voces aisladas.

El modelo parte de los pesos preentrenados oficiales de RVC v2 y se ha afinado con 119,6 minutos de audio de diálogos y perfiles del personaje, segmentados en unas 3.294 clips. El resultado es un modelo de 40 kHz con vocoder HiFi-GAN, extracción de tono RMVPE y embeddings de contenido ContentVec, empaquetado en 20 checkpoints (uno cada 10 épocas) junto con un índice de recuperación completo de 991 MB y una versión comprimida de 31,6 MB.

Es relevante para quienes trabajan en pipelines de conversión de voz para doblaje, producción musical amateur o preservación de voces de personajes, porque ofrece un caso bien documentado de entrenamiento con Applio sobre hardware de consumo (RTX 5090) y unas guías de ajuste de tono calibradas por escucha. Su licencia propia restringe el uso comercial, lo que limita su adopción en producción sin acuerdo previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion) con vocoder HiFi-GAN, 40 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo audio-audio, no secuencial de texto) |
| Tipos de cuantizacion | no disponible (checkpoints .pth de ~55 MB; no se documentan variantes cuantizadas) |
| Idiomas soportados | chino (zh) |
| Licencia | Richopera Voice Model License v2.0 (uso personal no comercial) |
| Formato de pesos | .pth (checkpoints) e índices .index de recuperación |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RVC v2, un sistema de conversión de voz que combina un encoder de contenido (ContentVec) para extraer representaciones lingüísticas independientes del hablante, un extractor de tono RMVPE para el F0, y un decoder con vocoder HiFi-GAN que sintetiza la forma de onda a 40 kHz. La recuperación (retrieval) se apoya en un índice de vecinos que sustituye features del hablante de entrada por los del hablante objetivo, lo que mejora la similitud tímbrica. La inicialización usa los pesos preentrenados oficiales de RVC v2 y el entrenamiento se realizó con Applio.

El dataset consta de 1.269 archivos (119,6 minutos, unos 3.294 clips tras segmentación automática) extraídos de diálogos de historia y perfiles del personaje, curado por jugadores. Se entrenaron 200 épocas y 82.400 pasos con batch size 8, en una instancia cloud con RTX 5090 (24 GB) durante aproximadamente 3 horas y 20 minutos. La pérdida final del generador fue 25,572, con mínimo de 16,473 en la época 80. No se documenta uso de RLHF ni DPO, al no tratarse de un modelo generativo de texto. El índice completo contiene 313.847 frames; el comprimido usa 10.000 centroides.

## Capacidades

- Conversión de voz audio-a-audio: transforma una pista vocal aislada en la voz del personaje objetivo.
- Conversión de voz cantada (SVC): permite generar covers a partir de voces secas.
- Extracción de tono con RMVPE, con mediana de 238 Hz y rango p10–p90 de 188–310 Hz en el conjunto de entrenamiento.
- Ajuste de tono por semitonos y formant shifting (recomendado desactivado).
- Procesado de grabaciones largas mediante la opción Split Audio.
- Soporte de dos índices de recuperación intercambiables (completo y comprimido) con los 20 checkpoints.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de audio.
- Capacidad multilingüe limitada al chino; no se documentan otros idiomas.

## Casos de uso

- Producción de covers musicales: convertir una voz aislada de una canción en la voz de Yangyang, ajustando el tono según la guía del autor (por ejemplo, −4 semitonos para voces femeninas medias o +7 para voces masculinas) y añadiendo la instrumentación después de la conversión.
- Doblaje de personajes en proyectos de fans: generar líneas de voz para mods o cortometrajes usando grabaciones secas de actores y el checkpoint de 150e o 200e según la calidad percibida.
- Creación de contenido para vídeo: convertir narraciones o voces en off a la voz del personaje para vídeos de comunidad, siempre que se respete la licencia no comercial.
- Investigación en conversión de voz: usar el modelo como referencia reproducible de un pipeline Applio entrenado con datos de un solo personaje y comparar checkpoints (80e, 150e, 200e) para estudiar la relación entre pérdida de entrenamiento y calidad perceptual.
- Pruebas de robustez de RVC: evaluar cómo afectan la reverberación, la mezcla con acompañamiento o los pasajes agudos a la inteligibilidad y al timbre, dado que el autor documenta estas limitaciones con rangos de frecuencia concretos.
- Educación y demostraciones: mostrar en talleres o clases el flujo completo de Applio (colocación de checkpoints en `logs/Yangyang/`, refresco de modelos, selección de índice y conversión) con un caso real y bien documentado.
- Prototipado de herramientas de accesibilidad o entretenimiento: integrar la conversión en un pipeline local que reciba voces secas y devuelva audio convertido, asumiendo las restricciones de licencia para uso no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento: pérdida final del generador de 25,572, mínimo de 16,473 en la época 80, 200 épocas y 82.400 pasos, y un rango de tono medido con RMVPE (mediana 238 Hz, p10–p90 188–310 Hz). No hay comparaciones numéricas con otros modelos de conversión de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó con una RTX 5090 de 24 GB, y la inferencia de RVC v2 suele requerir bastante menos, aunque el autor no publica cifras.
- GPU recomendadas: RTX 5090 (usada en entrenamiento); para inferencia se puede usar cualquier GPU consumer con suficiente VRAM, si bien no se documentan mínimos.
- Cabe en GPU consumer: probablemente sí, pero no se confirma en la información disponible.
- Opciones de despliegue: Applio (WebUI), con checkpoints colocados en `logs/Yangyang/`; también es compatible con el ecosistema RVC (Retrieval-based Voice Conversion WebUI), aunque el autor solo documenta Applio.
- Latencia y throughput: no disponibles. El entrenamiento tardó unas 3 horas y 20 minutos (aproximadamente 1 minuto por época).
- Almacenamiento: el repositorio ocupa 2,1 GB, de los cuales 991 MB corresponden al índice completo y unos 55 MB por cada uno de los 20 checkpoints.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Contexto / frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yangyang-rvc-v2 | RVC v2 (SVC/VC) | Audio | 40 kHz, índice de 313.847 frames | Richopera Voice Model License v2.0 (no comercial) | Hugging Face, 49 descargas |
| Yangyang-gpt-sovits-v2proplus | GPT-SoVITS (TTS) | Texto | no disponible | no disponible en la información | Hugging Face (mismo autor) |
| RVC v2 preentrenado oficial | RVC v2 (base) | Audio | 40 kHz | licencia del proyecto RVC | GitHub / Hugging Face |

La comparación con el modelo GPT-SoVITS del mismo autor es la más directa: aquel genera voz desde texto y este desde audio, por lo que cubren tareas complementarias. Frente al RVC v2 preentrenado, este modelo aporta el timbre específico del personaje y un índice de recuperación entrenado, pero hereda las limitaciones de la arquitectura base. No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo entre ellos.

## Limitaciones y advertencias

- Distribución de tono relativamente estrecha: el rango p10–p90 de 188–310 Hz es más limitado que el de otros modelos del proyecto, lo que puede forzar transposiciones y alterar el timbre percibido.
- Poco margen en notas agudas: los pasajes muy por encima de 310 Hz pueden sonar tensos o metálicos; en el análisis de *Riding a White Horse*, entre el 17 % y el 33 % de los frames superaban 310 Hz con −2 o −3 semitonos. Las notas graves pueden sonar apagadas o chirriantes.
- Requiere voces secas: el acompañamiento o la reverberación intensa en la entrada provocan ruido y roturas en el timbre convertido.
- Los pasajes densos y el vibrato pueden reducir la inteligibilidad; las baladas lentas funcionan mejor.
- Los datos de entrenamiento son solo de habla, no de canto: la capacidad de canto proviene del modelo preentrenado RVC v2, lo que limita el rendimiento en notas sostenidas y agudas.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de artefactos y distorsiones en el audio generado.
- Licencia restrictiva: la Richopera Voice Model License v2.0 permite uso personal no comercial y publicación no comercial de obras generadas con la atribución requerida; el uso comercial no está permitido sin acuerdo.
- Idiomas: solo chino; no se documenta soporte para otras lenguas.
- Posibles sesgos derivados del dataset de un único personaje y de las escenas y emociones cubiertas, que pueden no representar todos los registros.
- Para producción, conviene validar el checkpoint y el índice elegidos (el mínimo de pérdida en 80e no garantiza la mejor calidad perceptual) y comprobar la licencia antes de distribuir cualquier resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Richopera/Yangyang-rvc-v2
- Modelo GPT-SoVITS del mismo autor: https://huggingface.co/Richopera/Yangyang-gpt-sovits-v2proplus
- Dataset de voz: https://huggingface.co/datasets/Richopera/Yangyang-voice
- Applio (framework de entrenamiento): https://github.com/IAHispano/Applio
- Applio en Hugging Face: https://huggingface.co/IAHispano/Applio
- RVC WebUI: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- RMVPE (DDSP-SVC): https://github.com/yxlllc/DDSP-SVC
- Wuthering Waves: https://wutheringwaves.kurogames.com/en/main/
- Perfil de la actriz de voz 虫虫 en Bilibili: https://space.bilibili.com/1981409
- Ejemplo de audio (vocales aisladas): https://img.imgbed.dev/file/1795205693456_riding_a_white_horse_yangyang_minus4_vocals.m4a
