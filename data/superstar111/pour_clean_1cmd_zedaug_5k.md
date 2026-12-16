# Superstar111/pour_clean_1cmd_zedaug_5k

## Resumen

`Superstar111/pour_clean_1cmd_zedaug_5k` es un checkpoint de la política vision-language-action π0.5 (desarrollada originalmente por Physical Intelligence) afinada con el framework openpi por el usuario Superstar111. El modelo resuelve una tarea robótica concreta: una secuencia de tres habilidades (coger la cuchara, recoger garbanzos y verterlos en una olla) ejecutada con un único comando de lenguaje natural en un brazo YAM Ultra 2 equipado con mano Sharpa Wave de 28 articulaciones.

El checkpoint corresponde al paso 5.000 de un entrenamiento de 17.000 pasos, con pesos EMA, realizado íntegramente en simulación sobre 300 trayectorias (99.623 filas tras el filtro de inactividad). La relevancia radica en que documenta de forma inusualmente detallada el proceso de aumento de datos (re-renderizado de las tres vistas con el modelo 3D oficial de la cámara ZED Mini y augmentación de imagen de openpi) y expone explícitamente las discrepancias entre simulación y robot real, lo que resulta útil para investigaciones de sim-to-real.

No se dispone de datos sobre el tamaño de parámetros del modelo base π0.5 en la información proporcionada, aunque el repositorio ocupa 12,4 GB e incluye el checkpoint completo, el código fuente de openpi y los artefactos de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5, transformer multimodal con entrada de imágenes y texto y salida de acciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en precisión de entrenamiento, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (comandos en inglés en los ejemplos de la model card) |
| Licencia | no disponible |
| Formato de pesos | checkpoint openpi (`params/` + estadísticas de normalización en `assets/local/pour_clean_zed_n300/`) |
| Pipeline | robotics |
| Tamaño del repositorio | 12,4 GB |
| Paso de entrenamiento | 5.000 de 17.000 (pesos EMA) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de la base π0.5 mediante openpi (commit `cbad60bbd1ac50c471e204bdfff1b87d53f29290`, configuración `pi05_maggie_2skill_hcw_openpiaug`). Recibe tres vistas de cámara (head, wrist y cam1) junto con el estado articular y el comando textual, y produce acciones articulares para el brazo y la mano. El entrenamiento se realizó con batch 64 durante 17.000 pasos con schedule coseno (pico 5e-5 a 5e-6, warmup 500), EMA 0.999, semilla 43 y estadísticas de normalización calculadas sobre este dataset, en 2 GPU NVIDIA H200 con paralelismo de datos (32 por GPU). La pérdida pasó de 0,4988 en el primer paso registrado a 0,0031 en el paso 5.000, momento en el que cada fila se había visto 3,21 veces.

La innovación principal respecto al checkpoint anterior (`Superstar111/pour_clean_1cmd`) es el aumento de datos: las tres vistas se re-renderizaron usando el modelo 3D oficial de la cámara ZED Mini de Stereolabs como cámara de muñeca (sustituyendo un modelo previo 4 mm más alto y con las lentes mal situadas), con la cámara situada en la lente del extremo del cable y desplazada 2,15 mm a lo largo del eje de la muñeca. Además se aplicó la augmentación de imagen por defecto de openpi: color jitter (brillo, contraste, saturación) en todas las vistas y un recorte aleatorio del 95 % con rotación de hasta 5 grados en la vista head, con un único sorteo aleatorio para todas las vistas. Las trayectorias subyacentes (300 episodios, 99.623 filas de entrenamiento) son las mismas que en el checkpoint anterior, cortadas al final del vertido.

## Capacidades

- Ejecución de una política robótica de tres habilidades encadenadas (coger cuchara, recoger garbanzos, verter en olla) bajo un único comando en lenguaje natural.
- Control de brazo YAM Ultra 2 y mano Sharpa Wave de 28 articulaciones.
- Fusión de tres vistas de cámara (head, wrist, cam1) con estado articular como entrada.
- Seguimiento de instrucciones textuales (prompt only, sin condicionamiento adicional).
- Generalización a posiciones iniciales no vistas en entrenamiento (evaluación sobre `test_00` a `test_24`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del comando en inglés.

## Casos de uso

- Investigación en sim-to-real para manipulación: el checkpoint incluye un análisis explícito de las discrepancias medidas en el robot real (límite de la articulación 6, desalineación de 7 px de la cámara de muñeca), lo que permite estudiar el impacto de cada discrepancia en el éxito de la tarea.
- Replicación de experimentos de augmentación de imagen: al publicarse junto al código de openpi y las listas sha256, sirve como referencia para comparar configuraciones de augmentación (color jitter, recorte aleatorio) en políticas VLA.
- Benchmark de políticas VLA en simulación: el protocolo de evaluación (50 episodios de 900 pasos, 7 filas de juez por consulta) es reproducible y permite comparar checkpoints intermedios del mismo entrenamiento.
- Desarrollo de pipelines de servicio openpi: el bundle incluye `serve_vla.sh`, `golden.py` y `golden.npz`, útiles para validar una instalación de servicio (las 12 consultas registradas responden con una diferencia máxima de 0,002362 rad respecto al clúster de entrenamiento).
- Base para fine-tuning de tareas de cocina robótica: el dataset de 300 trayectorias y el checkpoint en el paso 5.000 pueden servir de punto de partida para tareas relacionadas (por ejemplo, añadir el removido que falta).
- Evaluación de robustez frente a límites articulares: los datos de la articulación 6 permiten diseñar experimentos sobre saturación de límites en el robot real antes de desplegar.

## Benchmarks y rendimiento

Evaluación en simulación (28 de noviembre, escena de entrenamiento `dextool 1f403e4`, 50 episodios de 900 pasos sobre 25 posiciones iniciales retenidas × 2 muestras):

| Métrica | Resultado |
|---|---|
| Episodios con cuchara cogida | 44 / 50 |
| Episodios con garbanzos recogidos | 22 / 50 |
| Episodios con vertido completado | 20 / 50 |
| Éxito completo (todas las filas del juez salvo Stir) | 0 / 50 |

Filas del juez falladas (excluyendo Stir): Clearance to the tray 47, Pot 39, Handle end 34, End 32, Pour 30, Scoop 28, Hand height 12, Robot limits 8, Hand links 4, Clearance to the rest 1.

No se han publicado resultados de benchmarks en la información disponible más allá de esta evaluación en simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario para el checkpoint).
- GPU de entrenamiento: 2 × NVIDIA H200 con paralelismo de datos (32 muestras por GPU).
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint, no es esperable que quepa en GPU de consumo sin cuantización, pero no hay datos publicados.
- Opciones de despliegue: openpi (script `serve_vla.sh` incluido en el bundle), con verificación de integridad mediante listas sha256.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Superstar111/pour_clean_1cmd_zedaug_5k` | π0.5 fine-tune (openpi) | 3 habilidades, 1 comando, simulación | no disponible | Hugging Face |
| `Superstar111/pour_clean_1cmd` | π0.5 fine-tune (openpi) | 3 habilidades, 1 comando, cámara anterior | no disponible | Hugging Face |
| `Superstar111/stir_clean_1cmd` | π0.5 fine-tune (openpi) | Episodios con removido | no disponible | Hugging Face |
| π0.5 base (Physical Intelligence) | VLA base | Manipulación general | no disponible en la información | openpi / Physical Intelligence |

La diferencia principal frente a `pour_clean_1cmd` es el re-renderizado con el modelo oficial de la cámara ZED Mini y la augmentación de imagen de openpi, manteniendo idénticas trayectorias, estados articulares y orden de episodios.

## Limitaciones y advertencias

- Evaluado solo en simulación, no en robot real: 0 de 50 episodios superan todas las filas del juez (excepto Stir).
- Articulación 6: el brazo real se detiene en +92 grados mientras el simulador permite hasta +120; 121 de las 300 trayectorias de entrenamiento superan +92 grados (hasta +117), en un 8 % de sus pasos desde aproximadamente el scoop hasta el final del vertido. Se espera que el brazo real se detenga en su límite.
- No aplicar la conversión de la articulación 6 de los cinco checkpoints anteriores: este modelo se entrenó con el montaje de mano girado.
- La pose de la cámara de muñeca proviene del modelo oficial en la ranura del montaje, no de una calibración; frente a los frames de muñeca del robot real (23 y 27 de noviembre) la mano simulada queda unos 7 px (de 284) desplazada lateralmente.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Licencia no disponible: no se puede confirmar el uso comercial.
- El modelo está especializado en una única tarea y un único comando; no se documenta generalización a otras instrucciones.
- Ejecutar siempre con una persona en el botón de parada de emergencia.
- El checkpoint corresponde al paso 5.000 de 17.000, por lo que no es el modelo final del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pour_clean_1cmd_zedaug_5k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Checkpoint anterior: `Superstar111/pour_clean_1cmd` (referenciado en la model card, sin URL directa en la información proporcionada)
- Modelo de removido: `Superstar111/stir_clean_1cmd` (referenciado en la model card, sin URL directa en la información proporcionada)
