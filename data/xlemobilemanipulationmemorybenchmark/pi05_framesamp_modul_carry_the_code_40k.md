# XleMobileManipulationMemoryBenchMark/pi05_framesamp_modul_carry_the_code_40k

## Resumen

pi05_framesamp_modul_carry_the_code_40k es una política de control robótico (visión-lenguaje-acción) derivada de `lerobot/pi05_base`, entrenada por el usuario XleMobileManipulationMemoryBenchMark para la tarea CarryTheCode sobre el robot móvil XLeRobot. El modelo resuelve un problema de manipulación móvil con memoria: el robot debe observar una tarjeta de color, desplazarse, recoger un bloque de una estantería y depositarlo en la papelera cuyo color coincide con la tarjeta, que ya no está a la vista. Es relevante porque forma parte del benchmark DetourMem, que mide explícitamente la capacidad de una política de retener información visual fuera de la ventana de observación actual.

La arquitectura es la de pi0.5 de Physical Intelligence, un modelo de flujo (flow matching) sobre un backbone vision-lenguaje-acción, con un mecanismo de memoria añadido que muestrea frames de la cámara de cabeza (presupuesto de 512 frames, 16 tokens por frame, mean pooling). El checkpoint suma 3.705.222.672 parámetros y corresponde a 40.000 pasos totales de entrenamiento en dos fases. El repositorio ocupa 7,8 GB en safetensors.

El modelo está entrenado exclusivamente en simulación (Isaac Sim / Isaac Lab) y no se ha probado en el robot real. Se distribuye bajo los Términos de Uso de Gemma por herencia de su modelo base, y requiere código de política externo (`xle_policies/pi05_mem`) que no forma parte de LeRobot estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action, flow matching) con memoria de frames; tipo de política `pi05_mem` |
| Parámetros totales | 3.705.222.672 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (memoria visual: 512 frames, 16 tokens por frame) |
| Tipos de cuantización | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` (revisión `a538eb273274eb30f126a118f39dbc0ee212c883`) y se entrena con LeRobot 0.4.2 usando el tipo de política `pi05_mem`. La innovación central es el módulo de memoria `framesamp_modul`: muestrea frames de la cámara de cabeza con un presupuesto de 512 frames, comprime cada frame a 16 tokens y aplica mean pooling para construir un contexto visual persistente. La comparación directa es `pi05_none_carry_the_code_40k`, idéntico salvo en el flag `--policy.memory`, lo que permite aislar el efecto de la memoria.

El entrenamiento usa 639 demostraciones de experto scriptado en simulación con ruido de recuperación DART, a 30 fps, con tres cámaras (`head`, `left_wrist`, `right_wrist`) a 640x360. Se divide en dos fases de 20k pasos cada una: la primera desde pi05_base con warmup de 1000 y decaimiento coseno sobre 30000; la segunda desde los pesos de la fase 1 con optimizador nuevo, warmup de 500 y decaimiento de 20000. Hiperparámetros: bfloat16, batch 16, lr 2.5e-5 con coseno a 2.5e-6, weight decay 0.01, encoder visual congelado, action chunk de 50, semilla 1000.

## Capacidades

- Control robótico de manipulación móvil: navegación con base omnidireccional y manipulación con dos brazos SO-101.
- Memoria visual a corto y medio plazo: retiene el color de una tarjeta observada antes de desplazarse, gracias al módulo `framesamp_modul`.
- Política de acción por chunks: predice secuencias de 50 acciones, con replanificación cada 10 acciones en la evaluación.
- Entrada multimodal: tres cámaras (cabeza, muñeca izquierda, muñeca derecha) más estado propioceptivo de 17 dimensiones.
- Salida de 17 dimensiones con nombres, orden y unidades del XLeRobot real: 12 posiciones de brazo/pinza (brazos −100…100, pinzas 0…100), 2 posiciones de motores de cabeza, y velocidades de base `x.vel`/`y.vel` (m/s) y `theta.vel` (grados/s).
- No soporta tool calling, function calling ni razonamiento multi-paso en lenguaje natural: es una política de robótica, no un modelo conversacional.
- Capacidades multilingües: no aplicables (no genera texto).

## Casos de uso

- Benchmark de memoria en manipulación móvil: sirve como referencia cuantitativa del efecto de la memoria visual en tareas con información oculta, comparándose contra `pi05_none_carry_the_code_40k` y contra el experto adivinador (26 % de acierto).
- Investigación en políticas VLA con memoria: permite estudiar cómo el muestreo de frames y el pooling afectan a la retención de información a lo largo de trayectorias largas.
- Clasificación y transporte por color: base para tareas de picking-and-placing donde el objetivo se determina por un estímulo visual observado previamente.
- Navegación con base omnidireccional en entornos con obstáculos: el modelo aprende a desplazarse por una fila de tres papeleras manteniendo el rumbo.
- Evaluación de robustez ante ruido: el entrenamiento con ruido DART permite analizar la recuperación ante perturbaciones en simulación.
- Punto de partida para fine-tuning en el robot real XLeRobot: al compartir el espacio de estados y acciones del hardware real, puede adaptarse con demostraciones reales.
- Estudio de ablaciones de memoria: al diferir solo en `--policy.memory` respecto a la variante sin memoria, es un control experimental limpio.

## Benchmarks y rendimiento

Resultados en simulación: 50 episodios, semillas 10000–10049, límite de 60 s, replanificación cada 10 acciones.

| Métrica | pi05_framesamp_modul (con memoria) | Experto adivinador |
|---|---|---|
| Éxito (intervalo Wilson 95 %) | 66 % [52–78] | 26 % [16–40] |
| Primera papelera elegida correctamente | 89 % [76–96] | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparación numérica con la variante sin memoria en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.705 millones de parámetros en bfloat16, el peso ronda los 7,4 GB, por lo que se necesita al menos ~8-10 GB de VRAM para cargar el modelo, más el coste de las tres cámaras y el estado.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs de consumo con 12-16 GB o más (RTX 4070 Ti, 4080, 4090) y en GPUs de datacenter (A100, H100) para mayor throughput.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en modelos con 12 GB o más, aunque no está confirmado por el autor.
- Opciones de despliegue: LeRobot 0.4.2 con el código de política `xle_policies/pi05_mem` del repositorio XLeRobot-Mobile-Manipulation-With-Robo-MME; no es compatible con llama.cpp, Ollama ni vLLM (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/memoria | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_framesamp_modul_carry_the_code_40k | 3.705 M | 512 frames, 16 tokens/frame | CarryTheCode con memoria | Gemma | Hugging Face |
| pi05_none_carry_the_code_40k | mismo backbone | sin memoria | CarryTheCode sin memoria | Gemma | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | base VLA general | Gemma | Hugging Face |

La comparación numérica con la variante sin memoria no se ha publicado en la información disponible; solo se aporta el dato del experto adivinador (26 %). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación (Isaac Sim / Isaac Lab); no probado en el robot real, por lo que la transferencia sim-to-real no está validada.
- El éxito en simulación es del 66 %, con un intervalo de confianza amplio [52–78]; no es un modelo de alta fiabilidad para producción.
- Requiere código de política externo (`xle_policies/pi05_mem`) que no forma parte de LeRobot estándar; las rutas con `$XLE_WORK` en `config.json` y `train_config.json` apuntan a la máquina de entrenamiento y deben ignorarse en inferencia.
- Licencia Gemma Terms of Use: restricciones de uso comercial heredadas del modelo base; revisar los términos antes de cualquier despliegue productivo.
- Dependencia de la tarea: el modelo está especializado en CarryTheCode con el XLeRobot; no es un modelo generalista.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí de errores de percepción o de memoria que lleven a elegir la papelera incorrecta (11 % de fallo en la primera elección).
- Idiomas soportados: no aplicable; el modelo no procesa ni genera lenguaje natural.
- Sin datos publicados de benchmarks estándar ni de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XleMobileManipulationMemoryBenchMark/pi05_framesamp_modul_carry_the_code_40k
- Variante sin memoria: https://huggingface.co/XleMobileManipulationMemoryBenchMark/pi05_none_carry_the_code_40k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Repositorio con el código de política: XLeRobot-Mobile-Manipulation-With-Robo-MME (referenciado en la model card; URL no disponible)
