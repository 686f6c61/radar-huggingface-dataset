# Superstar111/pour_videoprior_1cmd_zedaug_5k

## Resumen

`Superstar111/pour_videoprior_1cmd_zedaug_5k` es un checkpoint de política visión-lenguaje-acción (VLA) de la familia π0.5, ajustado mediante el framework openpi de Physical Intelligence para un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones. El modelo ejecuta tres habilidades encadenadas en un único episodio —coger la cuchara, recoger garbanzos y verterlos en la olla— bajo una sola instrucción en lenguaje natural, sin agitado posterior.

Se trata de un ajuste completo (full fine-tune) desde la base π0.5, entrenado íntegramente en simulación con 300 trayectorias y 115.135 filas de entrenamiento tras el filtro de inactividad del empaquetador. El checkpoint publicado corresponde al paso 5.000 de 17.000 de un schedule coseno con batch 64, ejecutado sobre 2 NVIDIA H200 en paralelo de datos.

Su relevancia es doble: por un lado, documenta una metodología reproducible de entrenamiento VLA con aumentación de imagen de openpi y priors semánticos extraídos por agente; por otro, la model card incluye un análisis inusualmente detallado de la brecha sim-a-real, incluida una limitación física medida en el hardware real (la mano no puede ejecutar el agarre entrenado). Es un caso de estudio útil para quien evalúe políticas robóticas antes de desplegarlas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 (openpi), con vistas head, wrist y cam1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de acción, no modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de ejemplo en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (bundle de openpi; tamaño del repo 12,4 GB) |

## Arquitectura y entrenamiento

El modelo es una política π0.5 ajustada con openpi (commit `cbad60bbd1ac50c471e204bdfff1b87d53f29290`, configuración `pi05_maggie_2skill_hcw_openpiaug`) sobre tres vistas de cámara: head, wrist y cam1. El ajuste es completo desde la base π0.5, con batch 64, 17.000 pasos, schedule coseno con pico de 5e-5 a 5e-6, warmup de 500 pasos, EMA de 0,999, semilla 43 y estadísticas de normalización calculadas sobre este dataset. El entrenamiento se ejecutó en 2 NVIDIA H200 con paralelismo de datos (32 por GPU). La pérdida registrada pasa de 0,4154 en el primer paso logueado a 0,0028 en el paso 5.000.

Los datos son las mismas 300 trayectorias del modelo `Superstar111/pour_videoprior_1cmd`, recortadas al final del vertido (121.135 de 166.925 pasos conservados; 396, 398 y 426 pasos por episodio), lo que deja 115.135 filas tras el filtro de inactividad. Las tres vistas se re-renderizaron con el modelo 3D oficial de la cámara ZED Mini de Stereolabs como cámara de muñeca, sustituyendo el dibujo anterior (4 mm más alto y con las lentes mal situadas); la lente de renderizado se desplazó 2,15 mm a lo largo del eje de la muñeca según un ajuste a los frames de muñeca del rig de los días 23 y 27 de noviembre. Se aplica la aumentación de imagen por defecto de openpi: color jitter (brillo, contraste, saturación) en todas las vistas y un recorte aleatorio del 95 % con rotación de hasta 5 grados en la vista head, con una única tirada aleatoria compartida por las tres vistas.

## Capacidades

- Generación de acciones robóticas de 28 articulaciones (brazo YAM Ultra 2 + mano Sharpa Wave) condicionadas por una instrucción en lenguaje natural.
- Ejecución de secuencias multi-habilidad en un solo episodio: prensión de la cuchara, scoop de garbanzos y vertido en la olla, sin agitado.
- Política multi-vista: consume simultáneamente las imágenes de cabeza, muñeca y cámara auxiliar cam1.
- Condicionamiento por comando único para todo el episodio, sin segmentación explícita de subtareas.
- Entrenada con priors semánticos extraídos por agente a partir de vídeo (rama "Video + agent-extracted semantic priors").
- No se documentan capacidades de tool calling, razonamiento textual, visión generalista ni multilingüismo: es una política de control, no un asistente conversacional.

## Casos de uso

- Investigación en manipulación robótica de precisión: el modelo sirve como referencia reproducible para estudiar cómo una política π0.5 afronta una tarea compuesta de tres habilidades con una sola instrucción, y para medir la brecha sim-a-real con un protocolo de evaluación explícito (50 episodios, 25 inicios retenidos, dos muestras cada uno).
- Benchmark de aumento de imagen en VLA: la configuración `pi05_maggie_2skill_hcw_openpiaug` permite comparar directamente contra el modelo sin aumentación (`Superstar111/pour_videoprior_1cmd`) manteniendo fila a fila las juntas, objetivos, comando y orden de episodios, lo que aísla el efecto del color jitter y del recorte aleatorio.
- Estudio de fidelidad de cámara en simulación: al incorporar el modelo 3D oficial de la ZED Mini y documentar el desplazamiento de 2,15 mm y el error residual de unos 7 px sobre 284, el checkpoint sirve para cuantificar cuánto afecta el modelo de cámara al rendimiento de la política.
- Diseño de datasets de imitación: las cifras de recorte (121.135 de 166.925 pasos, 396/398/426 por episodio) y el filtro de inactividad (115.135 filas finales) son un ejemplo concreto de cómo dimensionar un dataset de trayectorias para fine-tuning VLA con batch 64.
- Análisis de límites articulares antes de desplegar: la model card documenta que el pulgar real no alcanza el agarre entrenado (el lado `right_thumb_CMC_AA` llega como máximo a 4,0 + 0,32 × `right_thumb_CMC_FE` grados y la flexión se detiene en -5 grados), lo que convierte este modelo en un caso práctico de validación de factibilidad física previa al despliegue.
- Formación y auditoría de pipelines de seguridad robótica: el modelo está pensado para ejecutarse con una persona en el botón de parada de emergencia, y su evaluación en simulación (29/50 cogidos, 26/50 scoops, 15/50 vertidos, 2/50 con todas las filas del juez salvo Stir) ofrece un punto de partida realista para definir umbrales de aceptación.

## Benchmarks y rendimiento

Evaluación en simulación del 28 de noviembre, en la escena de entrenamiento (dextool `1f403e4`), con 7 filas ejecutadas por consulta (ajuste del rig runner): 25 inicios retenidos `test_00` a `test_24` × 2 muestras = 50 episodios de 900 pasos, un único comando y juez propio.

| Metrica | Resultado |
|---|---|
| Agarrar la cuchara | 29 de 50 |
| Scoop de garbanzos | 26 de 50 |
| Vertido en la olla | 15 de 50 |
| Todas las filas del juez excepto Stir | 2 de 50 |

Filas del juez falladas (excluyendo Stir): Pour 35, End 34, Handle end 33, Scoop 24, Pot 9, Clearance to the rest 7, Hand links 1, Clearance to the tray 1, Robot limits 1.

Comprobación previa a la subida: un servidor nuevo responde 12 consultas registradas con una diferencia de 0,003163 rad respecto a las respuestas del clúster de entrenamiento (tolerancia 0,005 rad).

## Requisitos de hardware

- Entrenamiento: 2 NVIDIA H200 con paralelismo de datos (32 de batch por GPU), batch 64, 17.000 pasos.
- VRAM de inferencia: no disponible en la información proporcionada; el repo ocupa 12,4 GB, pero no se especifica el tamaño en memoria del bundle desplegado.
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: bundle de openpi (servidor de políticas); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. Se menciona un "speed clip" de 0,4 en el rig runner que en simulación detuvo todos los scoops del modelo de vídeo de 4 habilidades (0 de 5 inicios), mientras el modelo `b1_v2` del 23 de noviembre siguió haciendo scoop; no se dan cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Relación | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Superstar111/pour_videoprior_1cmd` | Modelo base de la misma familia, sin re-render con ZED Mini ni aumentación openpi | no disponible | no disponible | no disponible en esta ficha | no disponible | público en Hugging Face |
| `Superstar111/pour_videoprior_1cmd_zedaug_10k` | Mismo pipeline, checkpoint en el paso 10.000 | no disponible | no disponible | Cierre del pulgar medido en el rig: palma 449-458 mm adelantada (4 ejecuciones) frente a 356-366 mm en simulación | no disponible | público en Hugging Face |
| `Superstar111/stir_videoprior_1cmd` | Modelo de agitado cuyos episodios alimentan este dataset | no disponible | no disponible | no disponible en esta ficha | no disponible | público en Hugging Face |
| π0.5 base (Physical Intelligence) | Modelo base sobre el que se hace el full fine-tune | no disponible | no disponible | no disponible en esta ficha | no disponible | vía openpi |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a la relación de linaje y a las observaciones cualitativas documentadas.

## Limitaciones y advertencias

- El pulgar de la mano real no puede ejecutar el agarre entrenado: el lado `right_thumb_CMC_AA` alcanza como máximo 4,0 + 0,32 × `right_thumb_CMC_FE` grados y la flexión se detiene en -5 grados, mientras que las 300 trayectorias mantienen el pulgar fuera de esos límites en el 97 % de sus pasos hasta el final del vertido (pre-grasp con el lado a unos +13,6 grados, hasta +15,9, y flexión en torno a -6,6, donde el pulgar real solo llega a +2,2). Ningún ajuste del rig corrige esto: hay que regenerar las trayectorias dentro de los límites.
- En el rig, un modelo de esta familia cierra demasiado adelante y falla la cuchara: `pour_videoprior_1cmd_zedaug_10k` cerró con la palma entre 449 y 458 mm adelantada (4 ejecuciones), frente a 356-366 mm en simulación.
- La pose de la cámara de muñeca proviene del modelo oficial en la ranura del soporte, no de una calibración; frente a los frames de muñeca del rig del 23 y 27 de noviembre, la mano simulada queda unos 7 px (de 284) desplazada lateralmente respecto a la real.
- No aplicar la conversión de la articulación 6 de los cinco checkpoints anteriores: se entrenó con el soporte de mano girado.
- Entrenado solo en simulación; los resultados publicados son de simulación (2 de 50 episodios superan todas las filas del juez salvo Stir), no de robot real.
- El rig runner aplica un recorte de velocidad (0,4) que en simulación detuvo todos los scoops del modelo de vídeo de 4 habilidades (0 de 5 inicios).
- Debe ejecutarse con una persona en el botón de parada de emergencia.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sesgos conocidos, riesgo de alucinación y cobertura idiomática: no disponibles; al ser una política de control, el riesgo relevante es el fallo de ejecución física, no la generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pour_videoprior_1cmd_zedaug_5k
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Modelo base sin re-render ni aumentación: https://huggingface.co/Superstar111/pour_videoprior_1cmd
- Checkpoint del paso 10.000: https://huggingface.co/Superstar111/pour_videoprior_1cmd_zedaug_10k
- Modelo de agitado: https://huggingface.co/Superstar111/stir_videoprior_1cmd
