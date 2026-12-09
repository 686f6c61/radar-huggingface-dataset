# yeonnni/MOSA

## Resumen

MOSA (Multi-Object Scene Affordance Grounding) es un modelo de investigación académica para el anclaje de affordances 3D basado en lenguaje, desarrollado por el autor yeonnni. Extiende el trabajo previo LASO, que abordaba el anclaje de affordances de un único objeto, hacia escenas con múltiples objetos. El modelo toma nubes de puntos y descripciones en lenguaje natural y predice qué regiones de la escena son funcionalmente relevantes para la acción descrita.

El repositorio contiene diez checkpoints principales correspondientes a las variantes A/B/C/D/E en sus particiones Seen y Unseen, construidos sobre una base derivada de Espresso-3D. La innovación central es la incorporación de aprendizaje multiobjeto junto con un refinamiento de características residuales locales, que emplea vecinos espaciales de 8 y 24 puntos sobre características PartField fijadas.

Es relevante en el contexto de la robótica y la interacción 3D, donde la localización de regiones manipulables a partir de instrucciones verbales es un paso previo a la planificación de acciones. El repositorio ocupa 21,6 GB y no incluye los datos originales de LASO ni la caché de características, por lo que su uso requiere clonar el repositorio de código y descargar los checkpoints complementarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo sobre base derivada de Espresso-3D; backbone de características PartField) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en precisión original, formato .pt) |
| Idiomas soportados | no disponible (las descripciones de lenguaje se emplean como entrada de grounding; el dataset LASO se basa en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

MOSA se construye sobre una arquitectura derivada de Espresso-3D, un modelo de anclaje de affordances 3D que combina una nube de puntos con una consulta en lenguaje natural para producir una predicción de regiones relevantes. El modelo emplea características PartField congeladas como representación geométrica base y añade un módulo de refinamiento de características residuales locales que agrega información de los 8 y 24 vecinos espaciales más cercanos a cada punto. Esta combinación permite pasar de un anclaje de objeto único a un anclaje de escena multiobjeto.

El entrenamiento se realiza sobre datos sintéticos derivados de Espresso-3D y LASO, con particiones Seen y Unseen para evaluar la generalización a objetos no vistos. Los checkpoints se seleccionan por validación y se distribuyen sin conversión desde el formato original. El repositorio no incluye los datos de entrenamiento ni la caché de características; el autor remite al repositorio de código para los comandos de reproducción, instalación del entorno y regeneración de resultados. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Anclaje de affordances 3D multiobjeto: predice regiones funcionalmente relevantes en una escena de nube de puntos a partir de una descripción en lenguaje natural.
- Grounding de lenguaje sobre geometría 3D: asocia instrucciones verbales con regiones espaciales concretas.
- Refinamiento local de características: incorpora contexto espacial de 8 y 24 vecinos para mejorar la precisión del anclaje.
- Generalización a objetos no vistos: los checkpoints Unseen permiten evaluar el comportamiento ante categorías no presentes durante el entrenamiento.
- No es un modelo generativo de texto ni un LLM: no soporta tool calling, function calling, razonamiento multi-paso ni agentes.
- No dispone de capacidades de visión 2D, audio ni modo thinking.

## Casos de uso

- Robótica de manipulación asistida: dado un comando como "agarra el asa de la taza", el modelo localiza la región de la escena 3D correspondiente para que el planificador del robot genere la trayectoria de agarre.
- Investigación en anclaje de affordances: sirve como checkpoint de referencia para comparar variantes single-object frente a multi-object y con o sin refinamiento local, gracias a los diez checkpoints publicados.
- Evaluación de generalización 3D: los pares Seen/Unseen permiten medir la capacidad del modelo ante objetos no vistos en el conjunto de entrenamiento, útil para estudiar sesgos de generalización en datasets sintéticos.
- Anotación semiautomática de escenas 3D: el modelo puede predecir regiones de interacción sobre nubes de puntos para acelerar el etiquetado en pipelines de datos de robótica.
- Interacción humano-robot en entornos domésticos: con una escena reconstruida por sensores de profundidad, el modelo traduce instrucciones verbales en regiones de actuación concretas.
- Reproducción de experimentos académicos: el repositorio incluye inventario de checkpoints, SHA256 y dependencias de fuente, lo que facilita replicar los resultados del paper en un entorno controlado.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a aIoU (%) medido sobre un conjunto de test sintético de 14.496 muestras. Todos los checkpoints se seleccionaron por validación.

| Modelo | Seen | Unseen |
|---|---:|---:|
| Single-object baseline | 6,1131 | 5,1085 |
| Single-object adaptation | 6,1131 | 5,2328 |
| Multi-object adaptation | 15,5916 | 12,9315 |
| Single-object + Local | 6,1644 | 5,3822 |
| Multi-object + Local (Ours) | 16,2208 | 13,5285 |

La variante propuesta (Multi-object + Local) obtiene la mejor puntuación tanto en Seen como en Unseen, con una mejora de aproximadamente 10,1 puntos de aIoU en Seen y 8,4 puntos en Unseen respecto al baseline de objeto único.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint completo A pesa 5,342 GB y los checkpoints compactos B/C/D/E pesan 1,366 GB cada uno, por lo que se requiere al menos esa cantidad de memoria más el espacio para activaciones y la caché de características PartField.
- GPU recomendadas: no disponible. Por el tamaño de los pesos, una GPU con 16-24 GB de VRAM (RTX 4090, A100, H100) debería ser suficiente para inferencia, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: probablemente sí en modelos con 16 GB o más, dado el tamaño de los checkpoints, aunque no se especifica oficialmente.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo se ejecuta mediante el repositorio de código del autor con PyTorch y variables de entorno `AFFORDANCE_CHECKPOINT_DIR` y `AFFORDANCE_CHECKPOINT_MANIFEST`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Multiobjeto | Refinamiento local | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSA (Ours) | Anclaje de affordances 3D con lenguaje | Sí | Sí (8 y 24 vecinos) | no disponible | Hugging Face + GitHub |
| LASO | Anclaje de affordances 3D de objeto único | No | No | no disponible | Referenciado como trabajo previo |
| Espresso-3D | Base de anclaje de affordances 3D | No | No | no disponible | Base del modelo |

No se dispone de datos de benchmarks de LASO ni de Espresso-3D en la información proporcionada, por lo que la comparación cuantitativa se limita a las variantes internas del propio repositorio.

## Limitaciones y advertencias

- Modelo de investigación académica: no está pensado para producción ni para uso comercial sin verificar la licencia, que no se especifica.
- Entrenado sobre datos sintéticos (Espresso-3D y LASO): el rendimiento en escenas reales capturadas con sensores puede diferir del reportado en el test sintético.
- Los valores absolutos de aIoU son bajos (16,22 en Seen y 13,53 en Unseen en la mejor variante), lo que indica margen de mejora y riesgo de predicciones imprecisas en escenas complejas.
- Dependencia de checkpoints complementarios: los checkpoints B/C/D/E requieren el checkpoint A correspondiente (Seen o Unseen) para funcionar, lo que complica el despliegue.
- No incluye datos de entrenamiento ni caché de características en el repositorio, por lo que la reproducción completa exige descargar recursos externos.
- Riesgo de alucinación en el sentido de regiones predichas sin correspondencia real con la instrucción, especialmente en objetos no vistos.
- Sesgos conocidos: no documentados en la información disponible; al entrenar sobre datasets sintéticos, es probable que herede los sesgos de composición de dichos datasets.
- Idiomas: no se especifica el conjunto de idiomas soportados para las descripciones de entrada; el dataset de referencia está en inglés.
- Sin soporte de tool calling, agentes ni generación de texto: no debe confundirse con un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeonnni/MOSA
- Página del proyecto: https://yeonnnnni.github.io/MOSA/
- Repositorio de código: https://github.com/yeonnnnni/MOSA
- Documentación del dataset: https://github.com/yeonnnnni/MOSA/blob/main/DATASET.md
- Guía de reproducibilidad: https://github.com/yeonnnnni/MOSA/blob/main/REPRODUCIBILITY.md
- Checkpoint A Seen: https://huggingface.co/yeonnni/MOSA/resolve/main/weights/A_seen.pt
- Checkpoint A Unseen: https://huggingface.co/yeonnni/MOSA/resolve/main/weights/A_unseen.pt
- Checkpoint E Seen (Ours): https://huggingface.co/yeonnni/MOSA/resolve/main/weights/E_scene_full_seen_s42.pt
- Checkpoint E Unseen (Ours): https://huggingface.co/yeonnni/MOSA/resolve/main/weights/E_scene_full_unseen_s42.pt
