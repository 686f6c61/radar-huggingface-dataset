# XleMobileManipulationMemoryBenchMark/pi05_none_carry_the_code_40k

## Resumen

pi05_none_carry_the_code_40k es una política robótica (visión-lenguaje-acción) obtenida por ajuste fino del modelo base lerobot/pi05_base, publicada por el usuario XleMobileManipulationMemoryBenchMark. Resuelve una tarea concreta de manipulación móvil con memoria: el robot debe observar el color de una tarjeta, desplazarse, recoger un bloque y depositarlo en la papelera del color correspondiente, sin poder ver la tarjeta durante buena parte del recorrido. El modelo forma parte del benchmark DetourMem, diseñado para medir la capacidad de memoria a corto plazo en políticas robóticas.

Se trata de la variante sin memoria explícita (plain pi0.5), entrenada hasta 40.000 pasos totales en simulación (Isaac Sim / Isaac Lab) sobre el robot XLeRobot, compuesto por dos brazos SO-101, una base omnidireccional y una cabeza con cámara pan-tilt. El checkpoint se distribuye en formato safetensors con 3.616.757.520 parámetros y un tamaño de repositorio de 7,5 GB, y se carga mediante la librería LeRobot con un tipo de política personalizado (pi05_mem) que no forma parte del núcleo de LeRobot.

Su relevancia es metodológica más que de producto: sirve como referencia negativa frente a la variante con memoria (pi05_framesamp_modul_carry_the_code_40k), y sus resultados en simulación (14 % de éxito frente al 26 % de un experto que adivina) cuantifican cuánto aporta —o no— la memoria en esta tarea. No hay datos de idiomas, benchmarks de texto ni uso en robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción pi0.5 (pi05_mem) sobre lerobot/pi05_base; transformer multimodal con codificador visual congelado y chunk de acciones de 50 |
| Parámetros totales | 3.616.757.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bfloat16 en entrenamiento; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (heredada de lerobot/pi05_base) |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del policy pi0.5 de LeRobot (revisión a538eb273274eb30f126a118f39dbc0ee212c883), con tipo de política pi05_mem. La entrada combina tres cámaras (head, left_wrist, right_wrist) a 640x360 y 30 fps con un estado de 17 dimensiones (12 posiciones de brazos y pinzas, 2 de motores de cabeza y 3 velocidades de base: x.vel, y.vel y theta.vel). La salida es una acción de 17 dimensiones con chunk de 50 acciones; el codificador visual permanece congelado durante el entrenamiento.

Los datos son 639 demostraciones de un experto programado en simulación con ruido de recuperación DART. El entrenamiento se hizo en dos fases de 20.000 pasos cada una: la primera desde pi05_base con warmup de 1.000 pasos y decaimiento coseno sobre 30.000; la segunda desde los pesos de la fase 1 con optimizador nuevo, warmup de 500 y decaimiento de 20.000. Se usó bfloat16, batch 16, learning rate 2,5e-5 con decaimiento coseno hasta 2,5e-6, weight decay 0,01 y semilla 1000. La única diferencia con la variante con memoria es el flag --policy.memory.

## Capacidades

- Control robótico de manipulación móvil: genera acciones de brazo, pinza, cabeza y base a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa simultáneamente vista de cabeza y muñecas izquierda y derecha.
- Ejecución de tareas de largo horizonte con re-planificación cada 10 acciones.
- Memoria: ninguna; es la variante de referencia sin memoria explícita del benchmark DetourMem.
- Tool calling / function calling: no disponible (no es un modelo de lenguaje conversacional).
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: ninguna documentada más allá del control visuomotor; no hay modo thinking, visión general ni audio.

## Casos de uso

- Referencia de ablación en investigación: usar este checkpoint como línea base sin memoria frente a pi05_framesamp_modul_carry_the_code_40k para medir el efecto de la memoria en tareas con información fuera de vista.
- Evaluación de políticas visuomotoras en simulación: ejecutar los 50 episodios con semillas 10000–10049 y límite de 60 s para reproducir el 14 % de éxito reportado.
- Estudio de tareas dependientes de memoria: analizar por qué la primera papelera elegida es correcta solo el 33 % de las veces, cerca del azar (1/3), y diseñar variantes de arquitectura.
- Desarrollo de pipelines de entrenamiento en Isaac Sim / Isaac Lab: reutilizar la configuración de dos fases y el ruido DART como plantilla para otras tareas de manipulación móvil.
- Integración en LeRobot: cargar el checkpoint con el tipo pi05_mem del repositorio XLeRobot-Mobile-Manipulation-With-Robo-MME para probar el flujo de inferencia con estado y acción de 17 dimensiones.
- Base para ajuste fino en el robot real: partir de estos pesos para un posterior entrenamiento o calibración en el XLeRobot físico, dado que el autor indica que no se ha probado fuera de simulación.

## Benchmarks y rendimiento

| Métrica (50 episodios, semillas 10000–10049, 60 s, re-planificación cada 10 acciones) | Resultado (intervalo Wilson 95 %) |
|---|---|
| Éxito | 14 % [7–26] |
| Primera papelera elegida correctamente | 33 % [17–55] |
| Experto que adivina (referencia) | 26 % [16–40] |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3.616.757.520 parámetros en bfloat16 el peso ronda los 7,2 GB, por lo que se necesita al menos ese margen más memoria para activaciones y las tres cámaras.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 16 GB o más (RTX 4090, A100, H100) es un punto de partida razonable, aunque no está confirmado.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas de 16 GB o más en bfloat16, sin datos oficiales; no se documentan cuantizaciones que reduzcan el requisito.
- Opciones de despliegue: LeRobot con el código de política xle_policies/pi05_mem del repositorio XLeRobot-Mobile-Manipulation-With-Robo-MME; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria | Éxito en CarryTheCode | Licencia |
|---|---|---|---|---|---|
| pi05_none_carry_the_code_40k (este) | 3.616.757.520 | no disponible | ninguna | 14 % [7–26] | Gemma Terms of Use |
| pi05_framesamp_modul_carry_the_code_40k | no disponible | no disponible | framesamp modular | no disponible en esta ficha | Gemma Terms of Use |
| Experto que adivina (referencia del benchmark) | no aplica | no aplica | no aplica | 26 % [16–40] | no aplica |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación (Isaac Sim / Isaac Lab); el autor indica que no se ha probado en el robot real.
- Rendimiento bajo: 14 % de éxito y 33 % de acierto en la primera papelera, por debajo del experto que adivina (26 %); no es apto para producción.
- Sin memoria explícita: la tarea exige recordar un color fuera de vista y esta variante no lo resuelve de forma fiable.
- Requiere código externo: el tipo pi05_mem no está en LeRobot; sin el repositorio XLeRobot-Mobile-Manipulation-With-Robo-MME el checkpoint no se puede cargar.
- Rutas de config.json y train_config.json con prefijo $XLE_WORK apuntan a la máquina de entrenamiento y deben ignorarse en inferencia.
- Licencia Gemma Terms of Use: revisar las restricciones de uso comercial antes de cualquier despliegue.
- Sesgos, alucinación y limitaciones de idioma: no disponibles (no es un modelo de lenguaje de propósito general).
- Sin descargas ni likes en el momento de la consulta; no hay validación comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/XleMobileManipulationMemoryBenchMark/pi05_none_carry_the_code_40k
- Variante con memoria: https://huggingface.co/XleMobileManipulationMemoryBenchMark/pi05_framesamp_modul_carry_the_code_40k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
