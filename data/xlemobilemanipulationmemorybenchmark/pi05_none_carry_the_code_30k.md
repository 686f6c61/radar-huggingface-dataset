# XleMobileManipulationMemoryBenchMark/pi05_none_carry_the_code_30k

## Resumen

pi05_none_carry_the_code_30k es un checkpoint de política robótica (vision-language-action) afinado a partir de lerobot/pi05_base, publicado por el usuario XleMobileManipulationMemoryBenchMark dentro del benchmark de memoria DetourMem. No es un modelo de lenguaje general, sino una política de control entrenada para una tarea concreta de manipulación móvil sobre el robot XLeRobot (dos brazos SO-101, base omnidireccional y cámara en cabeza con pan-tilt). El sufijo "none" indica que la política no incorpora mecanismo de memoria explícito: es un pi0.5 plano, y sirve como condición de control frente a la variante con memoria del mismo benchmark.

La tarea, llamada CarryTheCode, exige recordar el color de una tarjeta (roja, verde o azul) que el robot ve al inicio y que queda fuera de su campo de visión mientras recoge un bloque de 2 x 2 x 4 cm de una estantería y lo deposita en la papelera del color correcto. Es un test de memoria a corto plazo en políticas VLA, y el checkpoint corresponde a 30.000 pasos totales de entrenamiento en simulación (Isaac Sim / Isaac Lab).

El modelo tiene 3.616.757.520 parámetros (unos 3,6 mil millones, coherente con la base pi0.5) y se distribuye en formato safetensors con la librería LeRobot. Su relevancia es acotada: es material de investigación para evaluar si las políticas VLA retienen información visual tras perderla de vista, no una herramienta de propósito general. Solo se ha validado en simulación y no se ha probado en el robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política vision-language-action pi0.5 (tipo `pi05_mem` en LeRobot), derivada de `lerobot/pi05_base` |
| Parámetros totales | 3.616.757.520 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bfloat16 durante el entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, sin uso lingüístico directo) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

La política se construye sobre `lerobot/pi05_base` (revisión `a538eb273274eb30f126a118f39dbc0ee212c883`), con LeRobot 0.4.2 y tipo de política `pi05_mem`. El codificador visual permanece congelado durante el ajuste fino. La entrada son tres cámaras (`head`, `left_wrist`, `right_wrist`) a 640x360 y 30 fps, y la salida es un vector de 17 dimensiones con nombres, orden y unidades del XLeRobot real: 12 posiciones de brazos y pinzas (brazos en rango −100…100, pinzas 0…100), 2 posiciones de motores de cabeza y velocidades de base `x.vel`/`y.vel` (m/s) y `theta.vel` (grados/s). La política genera chunks de 50 acciones y se re-planifica cada 10 acciones durante la evaluación.

El entrenamiento usó 639 demostraciones de un experto scriptado en simulación con ruido de recuperación DART. Se hizo en dos fases: 20.000 pasos desde pi05_base (warmup 1000, decaimiento coseno sobre 30.000) y otros 20.000 pasos desde los pesos de la fase 1 con optimizador nuevo (warmup 500, decaimiento 20.000); este checkpoint corresponde a los 30.000 pasos totales. Hiperparámetros: bfloat16, batch 16, learning rate 2,5e-5 con decaimiento coseno hasta 2,5e-6, weight decay 0,01, semilla 1000. La única diferencia con la variante con memoria es el flag `--policy.memory`.

## Capacidades

- Control robótico de manipulación móvil: genera acciones de brazo, pinza, cabeza y base a partir de observaciones visuales multicámara.
- Ejecución de la tarea CarryTheCode: identificar el color de una tarjeta, recoger un bloque de una estantería y depositarlo en la papelera correcta.
- Política de imitación entrenada con demostraciones de experto scriptado, no con refuerzo.
- Generación de chunks de acción de 50 pasos con re-planificación periódica.
- Memoria explícita: no (condición de control sin memoria; la tarjeta debe retenerse implícitamente en el estado de la política).
- Tool calling / function calling: no aplica.
- Soporte de agentes o razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica.
- Capacidades especiales: ninguna más allá del control visuomotor; no hay modo de razonamiento, visión general ni audio.

## Casos de uso

- Evaluación de memoria en políticas VLA: sirve como condición base (sin memoria) para medir cuánto retiene una política pi0.5 de la información visual que deja de ver, comparándola con la variante `pi05_framesamp_modul_carry_the_code_30k`.
- Benchmark de referencia en robótica móvil de manipulación: permite reproducir el protocolo DetourMem (50 episodios, semillas 10000–10049, límite de 60 s) y contrastar resultados entre configuraciones.
- Estudio de ablación sobre el flag de memoria: al diferir de la variante con memoria solo en `--policy.memory`, aísla el efecto del mecanismo de memoria en el rendimiento.
- Investigación en imitación con ruido de recuperación: el dataset con ruido DART permite estudiar robustez ante perturbaciones en tareas de recogida y colocación.
- Desarrollo de pipelines de simulación a real: el checkpoint, aunque no probado en hardware, sirve como punto de partida para transferencia al XLeRobot real con las mismas convenciones de estado y acción.
- Docencia y prototipado en laboratorio: ejemplo reproducible de ajuste fino de pi0.5 sobre una tarea concreta con LeRobot 0.4.2, útil para aprender el flujo de entrenamiento de políticas VLA.

## Benchmarks y rendimiento

Resultados en simulación (50 episodios, semillas 10000–10049, límite de 60 s, re-planificación cada 10 acciones):

| Métrica | Resultado (intervalo de Wilson al 95 %) |
|---|---|
| Éxito de la tarea | 10 % [4–21] |
| Primera papelera elegida correctamente | 33 % [15–58] |

Referencia del autor: el experto que adivina al azar alcanza un 26 % [16–40] de éxito. El azar puro en la elección de papelera es 1/3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3,6 mil millones de parámetros en bfloat16 los pesos ocupan unos 7,2 GB, por lo que se necesita margen adicional para activaciones y tres flujos de cámara a 640x360.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 16 GB o más (RTX 4090, A100, H100) es un punto de partida razonable, aunque no está confirmado.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas de 16–24 GB con precisión reducida, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: LeRobot 0.4.2 con el código de política `xle_policies/pi05_mem` del repositorio XLeRobot-Mobile-Manipulation-With-Robo-MME; el tipo `pi05_mem` no forma parte de LeRobot estándar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en CarryTheCode | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_none_carry_the_code_30k (este) | 3,62 B | no disponible | 10 % éxito; 33 % primera papelera correcta | Gemma Terms of Use | Hugging Face |
| pi05_framesamp_modul_carry_the_code_30k | no disponible | no disponible | no disponible en la información | Gemma Terms of Use | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | no aplica (modelo base sin ajuste a la tarea) | Gemma Terms of Use | Hugging Face |

No se dispone de datos de benchmarks de otras políticas comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: 10 % de éxito, por debajo del 26 % del experto que adivina; la política no resuelve la tarea de forma fiable.
- Entrenado solo en simulación (Isaac Sim / Isaac Lab); no se ha probado en el robot real.
- Sin mecanismo de memoria explícito: la tarjeta queda fuera de vista y la política debe retener el color de forma implícita, lo que explica en parte el bajo rendimiento.
- Dependencia de código externo: requiere el tipo de política `pi05_mem` del repositorio XLeRobot-Mobile-Manipulation-With-Robo-MME, no incluido en LeRobot.
- Rutas de `config.json` y `train_config.json` con prefijo `$XLE_WORK` apuntan a la máquina de entrenamiento y no son necesarias para inferencia, pero pueden confundir al desplegar.
- Licencia Gemma Terms of Use: hay que revisar las restricciones de uso comercial antes de cualquier aplicación productiva.
- Riesgo de sobreajuste a la distribución de simulación y a las 639 demostraciones scriptadas; sin datos de generalización a otras tareas, objetos o entornos.
- Sin información sobre sesgos, idiomas o alucinación, porque no es un modelo de lenguaje de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XleMobileManipulationMemoryBenchMark/pi05_none_carry_the_code_30k
- Variante con memoria (run emparejado): https://huggingface.co/XleMobileManipulationMemoryBenchMark/pi05_framesamp_modul_carry_the_code_30k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Repositorio con el código de política `xle_policies/pi05_mem` (XLeRobot-Mobile-Manipulation-With-Robo-MME): no disponible como URL directa en la información proporcionada.
