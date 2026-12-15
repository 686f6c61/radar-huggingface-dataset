# Superstar111/stir_v2

## Resumen

`Superstar111/stir_v2` es una política de vision-language-action (VLA) basada en π0.5, entrenada con el framework openpi de Physical Intelligence para un brazo robótico YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones. El modelo ejecuta una tarea de manipulación de cuatro etapas encadenadas en un único episodio de 62,9 segundos a 10 Hz: coger la cuchara, recoger garbanzos, verterlos en una olla y removerlos. Cada etapa se activa mediante un comando de lenguaje distinto que se conmuta durante el episodio.

El entrenamiento se realizó íntegramente en simulación (Isaac Lab, simulador dextool) a partir de 300 episodios aceptados generados por un controlador maestro escrito por un agente de código (Codex, "Astra"), no por vídeo humano ni por un planificador scriptado. El modelo se entrenó sobre NVIDIA H200 con 188.700 filas de datos y 12.100 pasos de optimización (pesos EMA en el paso 12.099). Su relevancia radica en que demuestra un pipeline completo de destilación de un controlador programático a una política VLA de lenguaje natural, con criterios de éxito verificables y medidos por un evaluador propio.

El repositorio ocupa 12,4 GB y no se ha ejecutado todavía sobre el robot real; todos los resultados proceden de simulación. Existe un gemelo, `Superstar111/stir_v2_1cmd`, entrenado con las mismas demostraciones pero con un único comando para toda la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 (openpi) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (episodios de 629 observaciones a 10 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (comandos en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 12,4 GB) |

## Arquitectura y entrenamiento

El modelo es una política π0.5 ajustada con openpi (commit `eca022d`, configuración `pi05_maggie_2skill_hcw_nojit`, semilla 43) partiendo de la base pi0.5. Procesa tres vistas de cámara (head, wrist y cam1) a resolución 284 x 160 renderizadas en simulación, junto con el comando de lenguaje activo, y produce acciones de control a 10 Hz. El entrenamiento se realizó en una NVIDIA H200 con 12.100 pasos sobre 188.700 filas, equivalentes a 2,052 pasadas con batch 32; los pesos publicados son los EMA del paso 12.099.

Los datos provienen del pack `astra_sa_n300`: 1.200 segmentos y 188.700 filas repartidas en pickup (35.854), scoop (62.846), pour (45.000) y stir (45.000). El maestro fue un controlador escrito por un agente Codex tras 500 rollouts de ajuste, que superó 25 de 25 arranques reservados antes de la recolección; de 390 episodios ejecutados se aceptaron 381 (332 de 340 en arranques de entrenamiento). La cobertura de layouts se verificó por bins (posición de la cuchara respecto a la bandeja, giro de la cuchara, altura del lecho de garbanzos y desplazamiento de la olla), con tasas de aceptación entre el 93 % y el 100 % en todos los bins.

## Capacidades

- Control robótico de manipulación en cuatro etapas encadenadas: pickup, scoop, pour y stir, con conmutación de comando por etapa ("pick up the spoon", "scoop the beans", "pour the beans into the pot", "stir the beans in the pot").
- Condicionamiento por instrucción de lenguaje natural en inglés para seleccionar la etapa activa.
- Percepción multimodal con tres cámaras (head, wrist, cam1) a 284 x 160.
- Ejecución de agarre de potencia cerrado sobre el mango de la cuchara con restricciones geométricas verificadas (al menos 80 % de fotogramas sostenidos, 5 a 20 mm del extremo libre, mano a 30 mm o más sobre la mesa).
- Control de fuerza: el scorer limita la presión de la cuchara sobre la olla a 5 N por observación.
- Evitación de colisiones: sin solapamiento entre eslabones no adyacentes superior a 1,0 mm y todos los eslabones a 10 mm o más de la bandeja.
- No dispone de tool calling, agentes multi-paso textuales, visión generalista fuera del dominio de la tarea ni capacidades multilingües documentadas.

## Casos de uso

- Automatización de cocina simulada: el modelo ejecuta la secuencia completa de preparación de garbanzos en un episodio de 62,9 s, útil como banco de pruebas para políticas de manipulación de largo horizonte antes de transferir a hardware real.
- Investigación en destilación de controladores: sirve como caso de estudio de cómo destilar un controlador programático (escrito por un agente de código) en una política VLA condicionada por lenguaje, con métricas de éxito reproducibles.
- Evaluación de robustez a variaciones de layout: los bins de cobertura (posición de la cuchara, giro, altura del lecho, desplazamiento de la olla) permiten medir la generalización ante perturbaciones controladas de hasta 20 mm y 5 grados.
- Benchmarking de políticas VLA en simulación: el evaluador `evaluate_chain_pour_stir_pot` y los criterios geométricos y de fuerza proporcionan una métrica objetiva para comparar políticas de manipulación.
- Desarrollo de gemelos con distinto condicionamiento: la comparación con `stir_v2_1cmd` (un solo comando) permite estudiar el efecto de la granularidad del lenguaje en el rendimiento de la política.
- Generación de datos sintéticos para entrenamiento posterior: los 1.200 segmentos y 188.700 filas del pack `astra_sa_n300` pueden reutilizarse para entrenar variantes o políticas auxiliares.
- Validación de pipelines openpi: el modelo sirve como referencia de configuración (`pi05_maggie_2skill_hcw_nojit`) y de reglas de pasos por pasadas para reproducir entrenamientos equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son las tasas de aceptación del maestro durante la recolección (381 de 390 episodios aceptados; 332 de 340 en arranques de entrenamiento) y la cobertura por bins de layout descrita en la sección de arquitectura y entrenamiento. No hay métricas del estudiante sobre episodios de evaluación independientes en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 12,4 GB, lo que sugiere que la inferencia en precisión nativa requiere al menos esa huella de memoria más los buffers de las tres cámaras.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA H200; para inferencia no se especifican GPU.
- Cabe en GPU de consumo: no disponible; no se documenta cuantización ni despliegue en GPUs consumer.
- Opciones de despliegue: openpi (commit `eca022d`) con la configuración `pi05_maggie_2skill_hcw_nojit`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: control a 10 Hz (paso de control de 0,1 s); no se publican cifras de latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Superstar111/stir_v2` | VLA π0.5 (openpi) | no disponible | no disponible | solo métricas del maestro en simulación | no disponible | Hugging Face, 0 descargas |
| `Superstar111/stir_v2_1cmd` | VLA π0.5 (openpi) | no disponible | no disponible | no disponible | no disponible | Hugging Face (gemelo, un comando) |
| `Superstar111/b1_v2` | VLA π0.5 (openpi) | no disponible | no disponible | no disponible | no disponible | Hugging Face (maestro previo de la cadena) |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para ninguno de los tres modelos, por lo que la comparativa se limita a la categoría y al linaje de entrenamiento.

## Limitaciones y advertencias

- El modelo se ha entrenado únicamente en simulación (Isaac Lab) y no se ha ejecutado sobre el robot real; el rendimiento en hardware físico es desconocido.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni la redistribución.
- El modelo está especializado en una única tarea de cuatro etapas y un único entorno; no es un VLA generalista.
- Los comandos de lenguaje están en inglés y limitados a cuatro frases concretas; no hay soporte multilingüe documentado.
- El repositorio no tiene descargas ni likes, y la información de parámetros, cuantización y formato de pesos no está publicada.
- El éxito de la política depende de un evaluador con umbrales muy específicos (fuerza máxima de 5 N, desplazamiento de la olla dentro de 5 mm y 5 grados, velocidad mínima de 100 mm de los garbanzos, etc.), lo que dificulta comparaciones directas con otras políticas.
- Riesgo de alucinación y sesgos: no aplica en el sentido de generación de texto, pero no hay análisis de sesgos ni de robustez fuera de los bins de layout documentados.
- El maestro se generó con un agente de código y 500 rollouts de ajuste; la calidad del estudiante está acotada por la del maestro y por la cobertura de los 300 episodios aceptados.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/stir_v2
- openpi (repositorio): https://github.com/Physical-Intelligence/openpi
- Gemelo con un comando: https://huggingface.co/Superstar111/stir_v2_1cmd
- Maestro previo de la cadena: https://huggingface.co/Superstar111/b1_v2
