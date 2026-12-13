# Superstar111/pi05-yam-sharpa-spoon-scoop-c0

## Resumen

π0.5 two-skill student, run C0 es una política visión-lenguaje-acción (VLA) derivada de π0.5, el modelo base de Physical Intelligence, y ajustada con el framework openpi. La desarrolla el usuario Superstar111 y está especializada en una tarea robótica concreta de dos habilidades secuenciales: coger una cuchara y servir judías, sobre un brazo YAM Ultra 2 equipado con una mano Sharpa Wave de 22 articulaciones (28 grados de libertad en total contando el brazo).

El modelo se ha entrenado exclusivamente en simulación con Isaac Lab y no se ha probado todavía en el robot real. C0 actúa como control experimental del run A: parte del checkpoint del paso 5999 de la ronda y continúa 3000 pasos adicionales solo con las demostraciones del planificador, con un learning rate que sube hasta 2.5e-5 y decae hasta 5e-6. El run A es la misma continuación pero con 328 demostraciones de scoop reetiquetadas.

Su relevancia es acotada: es un artefacto de investigación reproducible (incluye código fuente de openpi, tokenizer, script de servido y un test de respuesta conocida) para estudiar el efecto del reetiquetado de datos y del número de filas ejecutadas por consulta en políticas VLA de dos habilidades. El repositorio ocupa 12.4 GB y no registra descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, transformer con entrada multimodal (imagen + estado) y salida de acciones; config `pi05_maggie_2skill_hcw_nojit` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada por consulta: 3 imagenes de 160x284x3 + estado de 28 articulaciones + prompt) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts del entrenamiento son dos frases en ingles: `pick up the spoon` y `scoop the beans`) |
| Licencia | no disponible (el modelo base `pi05_base` se rige por los terminos de openpi) |
| Formato de pesos | checkpoint de openpi (`params/` + norm stats en `assets/local/main_hcw_nom_n300/`), empaquetado en el repo junto con `openpi_src.tar.gz` y `openpi_data.tar.gz` |

## Arquitectura y entrenamiento

Se trata de una política π0.5 de openpi, es decir, un modelo visión-lenguaje-acción que recibe tres cámaras (cabeza, muñeca derecha y extremo de la mesa), el estado articular medido (28 ángulos en radianes) y el último comando aceptado, y emite una secuencia de 10 filas de 28 acciones a 10 Hz. Las seis columnas del brazo son offsets respecto al último objetivo aceptado; las 22 de la mano son absolutas. El prompt selecciona la habilidad: `pick up the spoon` o `scoop the beans`.

El entrenamiento es una continuación del checkpoint del paso 5999 de la ronda durante 3000 pasos adicionales, solo con las demostraciones del planificador (300 episodios de profesor), con learning rate en warmup hasta 2.5e-5 y decaimiento hasta 5e-6. Todo el entrenamiento se realizó en simulación con Isaac Lab y no hay datos de ajuste con RLHF ni DPO en la información disponible. El detalle técnico más relevante es un problema conocido del simulador: no impide que los eslabones del propio robot se atraviesen, y el agarre depende de ello.

## Capacidades

- Generación de acciones robóticas de dos habilidades encadenadas: coger la cuchara y servir judías.
- Control de un brazo de 6 grados de libertad más una mano de 22 articulaciones (28 dimensiones de acción).
- Percepción multimodal con tres vistas simultáneas (cabeza, muñeca y extremo de la mesa).
- Condicionamiento por instrucción en lenguaje natural entre dos habilidades mediante el campo `prompt`.
- Ejecución de múltiples filas de acción por consulta (se evaluaron 2 y 5 filas), lo que afecta de forma medible al éxito.
- Servido como política remota por websocket con `scripts/serve_policy.py` de openpi.
- Verificación de respuesta conocida mediante `golden.py` y `golden.npz`.
- No dispone de tool calling, razonamiento multi-paso genérico, capacidades de audio ni modo thinking.

## Casos de uso

- Investigación sobre reetiquetado de datos en VLA: C0 es el control exacto del run A, de modo que comparar ambos aísla el efecto de añadir 328 demostraciones de scoop reetiquetadas, que según la model card no aporta mejora medible.
- Estudio del horizonte de ejecución: los resultados en simulación permiten analizar cuánto importa ejecutar 5 filas por consulta frente a 2 (de 7/10 a 9/10 en layouts nominales), un parámetro clave para diseñar el bucle de control en robots reales.
- Reproducción de experimentos de robótica con openpi: el bundle incluye el código fuente en el commit exacto, el tokenizer y sumas sha256, lo que permite reconstruir el entorno de inferencia sin depender de versiones externas.
- Prueba de integración de políticas servidas por websocket: `serve_vla.sh` levanta el checkpoint en el puerto 8000 con unos 10 GB de VRAM, útil para validar pipelines de comunicación robot-servidor antes de desplegar en hardware.
- Análisis de sim-to-real en agarres: el fallo documentado de colisión entre eslabones de la mano (solapamiento de 9.2 a 9.6 mm en el 67-73 % de los fotogramas) sirve como caso de estudio de por qué un agarre válido en simulación puede no serlo en la mano real.
- Docencia y evaluación de modelos VLA pequeños: al ser un checkpoint de dos habilidades con métricas acotadas y un test de respuesta conocida, resulta adecuado para prácticas de evaluación reproducible de políticas.

## Benchmarks y rendimiento

Resultados en simulación declarados en la model card. Validación sobre 25 escenas aleatorizadas, con 2 y 5 filas ejecutadas por consulta y dos muestras por configuración:

| Configuracion | 2 filas/consulta | 5 filas/consulta |
|---|---|---|
| C0 (este modelo), muestra 1 | 14/25 | 15/25 |
| C0 (este modelo), muestra 2 | 12/25 | 21/25 |
| Run A, muestra 1 | 14/25 | 19/25 |
| Run A, muestra 2 | 14/25 | 16/25 |
| Run 1 (punto de partida), muestra 1 | 7/25 | 14/25 |
| Run 1 (punto de partida), muestra 2 | 8/25 | 18/25 |

Sobre 10 layouts nominales:

| Configuracion | 2 filas/consulta | 5 filas/consulta |
|---|---|---|
| C0 | 7/10 | 9/10 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje en la información disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 10 GB libres según el script `serve_vla.sh`; requiere GPU NVIDIA.
- GPU recomendadas: cualquier NVIDIA con al menos 10 GB libres (por ejemplo RTX 4090, RTX 3090, A100, H100); no se especifican modelos validados.
- Cabe en GPU de consumo con 12 GB o más de VRAM; no se indica soporte de CPU.
- Despliegue: servidor websocket de openpi mediante `scripts/serve_policy.py`; se necesita `uv` para construir el entorno en la primera ejecución.
- Latencia y throughput: salida de 10 filas de 28 acciones a 10 Hz; no se publican medidas de latencia ni throughput del servidor.
- Almacenamiento: el repositorio completo ocupa 12.4 GB, más el espacio del entorno de openpi.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 C0 (este) | no disponible | no disponible | 12-14/25 y 15-21/25 en validacion | no disponible | Hugging Face, 0 descargas |
| π0.5 run A | no disponible | no disponible | 14/25 y 16-19/25 en validacion | no disponible | Hugging Face (`Superstar111/pi05-yam-sharpa-spoon-scoop-runA`) |
| π0.5 run 1 (paso 5999) | no disponible | no disponible | 7-8/25 y 14-18/25 en validacion | no disponible | checkpoint de partida de la ronda |
| π0.5 base (`pi05_base`) | no disponible | no disponible | no aplica (modelo general) | terminos de openpi | openpi / Physical Intelligence |

No se dispone de datos de benchmarks comparables con otros modelos VLA de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo en simulación (Isaac Lab) y no ejecutado todavía en el robot real; el rendimiento real es desconocido.
- Fallo conocido de simulación: los eslabones de la mano se atraviesan entre sí y el agarre depende de ello. En 30 de 30 episodios de profesor medidos, los eslabones se solapan entre 9.2 y 9.6 mm en el 67-73 % de los fotogramas (pulgar a través de índice, corazón y anular; dos segmentos del meñique; meñique y anular). En la mano real esto no puede ocurrir: el pulgar presiona contra los dedos y las articulaciones se quedan cortas respecto a lo que la política ordena. Hay que vigilar corriente y temperatura de los motores de la mano.
- El reetiquetado de 328 demostraciones de scoop del run A no aporta mejora medible; ejecutar 5 filas por consulta es el factor que más influye.
- Montaje de la mano: entrenado con el montaje original; en el montaje girado del banco de pruebas la articulación 6 se lee 90 grados más alta y hay que restarle 90 grados en `observation/state` y `observation/previous_command_rad`.
- Solo dos habilidades y dos prompts en inglés; no es un modelo general y no soporta otras tareas ni idiomas.
- Licencia no disponible en el repositorio; el modelo base se rige por los términos de openpi, que hay que revisar antes de cualquier uso comercial.
- Riesgo de sobreajuste a las condiciones de simulación (iluminación, texturas, dinámica) no cuantificado.
- Las tiradas de evaluación del propio checkpoint ya no se conservan; solo se midieron sus demostraciones.
- Sin descargas registradas, por lo que no hay validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-spoon-scoop-c0
- Run A (comparación): https://huggingface.co/Superstar111/pi05-yam-sharpa-spoon-scoop-runA
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Modelo base π0.5 de Physical Intelligence: `pi05_base` en openpi (referenciado en la model card)
