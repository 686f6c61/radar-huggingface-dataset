# Superstar111/stir_v2_1cmd

## Resumen

`Superstar111/stir_v2_1cmd` es una política de vision-language-action (VLA) basada en π0.5, ajustada con la librería openpi de Physical Intelligence para un brazo robótico YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones. El modelo resuelve una tarea de manipulación de cuatro etapas encadenadas en un único episodio de 62,9 s a 10 Hz: coger la cuchara, recoger garbanzos, verterlos en una olla y remover, todo ello con una sola instrucción en lenguaje natural ("pick up the spoon, scoop the beans, pour them into the pot and stir").

Su relevancia radica en que la política se ha entrenado exclusivamente en simulación (Isaac Lab) a partir de demostraciones generadas por un controlador escrito por un agente de código (Codex, apodado "Astra"), no por vídeo humano ni por un planificador scriptado. El modelo tiene un gemelo, `Superstar111/stir_v2`, entrenado con las mismas demostraciones pero con una instrucción por etapa. El repositorio ocupa 12,4 GB y no se ha ejecutado todavía sobre el robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π0.5, ajustada con openpi |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (episodio de 629 observaciones a 10 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de ejemplo en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 12,4 GB) |

## Arquitectura y entrenamiento

La política parte del modelo base π0.5 de Physical Intelligence y se ajusta con openpi (commit `eca022d`, configuración `pi05_maggie_2skill_hcw_nojit`, semilla 43) sobre NVIDIA H200. El entrenamiento usa el paquete de datos `astra_sb_n300`: 300 segmentos y 188.700 filas de la tarea `chain_pour_stir`, con tres vistas (cabeza, muñeca y cámara 1) renderizadas a 284 x 160 en simulación. Se realizaron 12.100 pasos (2,052 pasadas con batch 32) y se publican los pesos EMA del paso 12.099.

Las demostraciones provienen de un controlador escrito por un agente de código, no de un humano ni de un planificador scriptado. De 390 episodios generados se aceptaron 381 (332 de 340 en inicios de entrenamiento), y se reservaron 25 inicios de validación. El profesor mantuvo la mano a 72,9 mm de media sobre la mesa en la fase de recogida (mínimo 69,2 mm) y la máxima superposición entre eslabones no vecinos fue de 0,58 mm. La cobertura por bin de layout (posición de la cuchara, inclinación, altura del lecho de garbanzos y desplazamiento de la olla) superó el 93 % en todos los casos y fue del 100 % en varios.

## Capacidades

- Ejecución de una tarea de manipulación de cuatro etapas (pickup, scoop, pour, stir) con una única instrucción en lenguaje natural.
- Control de un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones, incluyendo agarre de potencia cerrado sobre el mango de la cuchara.
- Percepción multimodal con tres vistas de cámara (cabeza, muñeca y cámara 1) a 284 x 160.
- Cumplimiento de restricciones físicas y de seguridad: fuerza máxima de 5 N sobre la olla, distancia mínima de 10 mm a la bandeja, olla inmóvil (5 mm y 5 grados) y límites físicos del robot.
- Generalización a variaciones de escena: altura del lecho de garbanzos (4,5 a 6,0 capas), 12 a 36 garbanzos sueltos, desplazamientos de hasta 20 mm y giros de hasta 5 grados de los objetos, y giro de la cuchara hasta 20 grados.
- No se documentan capacidades de tool calling, agentes multi-paso fuera del episodio robótico, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de cocina en simulación: el modelo ejecuta la secuencia completa de recogida, vertido y remezcla en un episodio de 62,9 s, lo que permite validar políticas de manipulación de largo horizonte antes de transferirlas al robot real.
- Generación de datos sintéticos para entrenamiento: al estar entrenado en Isaac Lab, puede servir como política de referencia para generar trayectorias adicionales o evaluar controladores alternativos.
- Investigación en VLA de una sola instrucción: permite comparar directamente con su gemelo `stir_v2` (una instrucción por etapa) el efecto de la composición de tareas en el mismo conjunto de demostraciones.
- Evaluación de robustez a variaciones de layout: los bins de cobertura (posición de la cuchara, inclinación, altura del lecho, desplazamiento de la olla) ofrecen un protocolo reproducible para medir generalización.
- Benchmarking de controladores escritos por agentes: el modelo encapsula un profesor generado por Codex con 25 de 25 inicios reservados superados, útil como línea base para comparar controladores sintéticos.
- Validación de restricciones de seguridad en simulación: las reglas de fuerza (5 N), distancia a la bandeja (10 mm) y estabilidad de la olla permiten probar políticas antes de arriesgar hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son del profesor y de la cobertura del conjunto de datos:

| Metrica | Valor |
|---|---|
| Episodios aceptados del profesor | 381 de 390 (97,7 %) |
| Episodios aceptados en inicios de entrenamiento | 332 de 340 (97,6 %) |
| Inicios reservados superados antes de la recogida | 25 de 25 |
| Episodios con eslabón del robot sobre la bandeja | 0 de 390 |
| Episodios de entrenamiento aceptados excluidos | 0 |
| Pasos de entrenamiento | 12.100 (2,052 pasadas, batch 32) |
| Filas de entrenamiento | 188.700 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario.
- GPU de entrenamiento documentada: NVIDIA H200.
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: openpi (commit `eca022d`, configuración `pi05_maggie_2skill_hcw_nojit`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el episodio se ejecuta a 10 Hz con 629 observaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Superstar111/stir_v2_1cmd` | no disponible | no disponible | 381/390 episodios aceptados del profesor | no disponible | Hugging Face, 0 descargas |
| `Superstar111/stir_v2` | no disponible | no disponible | mismas demostraciones, una instrucción por etapa | no disponible | Hugging Face |
| `Superstar111/b1_v2` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| π0.5 (base, Physical Intelligence) | no disponible | no disponible | no disponible | no disponible | openpi |

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación (Isaac Lab); no se ha probado en el robot real.
- El repositorio no declara licencia, por lo que el uso comercial queda sin autorización explícita.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación; al ser una política robótica, el riesgo relevante es de fallo físico (colisiones, fuerza excesiva) si se traslada sin validación.
- Las poses de cámara, la iluminación, la posición inicial del brazo y la mesa no se variaron en el entrenamiento, lo que limita la generalización fuera de esa configuración.
- La model card se interrumpe en la sección "Before running it on the rig", en el punto sobre el montaje de la mano y la articulación 6; faltan advertencias de despliegue.
- El modelo depende de una configuración y un commit concretos de openpi (`eca022d`, `pi05_maggie_2skill_hcw_nojit`), lo que puede complicar la reproducibilidad.
- Solo se ha validado con una instrucción concreta en inglés; no hay evidencia de robustez ante paráfrasis.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/stir_v2_1cmd
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Gemelo con una instrucción por etapa: https://huggingface.co/Superstar111/stir_v2
- Modelo relacionado: https://huggingface.co/Superstar111/b1_v2
