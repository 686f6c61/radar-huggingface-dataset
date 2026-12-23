# swim2433/success-checks-qwen3.6-35b-lora

## Resumen

`swim2433/success-checks-qwen3.6-35b-lora` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.6-35B-A3B-FP8`, entrenado con aprendizaje por refuerzo (GRPO) para una tarea muy concreta: generar la función Python `success(scene)` que determina si una tarea de manipulación robótica simulada se ha completado. El adaptador recibe la descripción del estado de la escena, los objetos presentes y una regla en inglés, y devuelve una única función que evalúa el éxito de la tarea.

El adaptador tiene rango 32 (alpha 64) sobre 30.970 módulos lineales, lo que supone 2,55 mil millones de parámetros almacenados en BF16 (5,1 GB). Se entrenó durante 10 pasos de GRPO con un presupuesto de respuesta de 8.192 tokens y el modo de razonamiento (thinking) activado, con un coste declarado de unos 14 dólares.

Su relevancia radica en que demuestra una mejora medible y sustancial en una tarea de verificación de código para robótica: en el conjunto principal de 204 tareas, la precisión pasa del 63,2 % al 92,0 % con un presupuesto de 8.192 tokens, y del 89,0 % al 95,1 % con 16.384 tokens, según las métricas reportadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen3.6-35B-A3B (modelo base FP8) |
| Parametros totales | 2,55 mil millones en el adaptador (rango 32, alpha 64, 30.970 módulos lineales); parámetros totales del modelo base: no disponible |
| Parametros activos | no disponible (el modelo base es MoE A3B, pero el dato de activos no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible (presupuesto de respuesta recomendado: 8.192 tokens mínimo, 16.384 para evitar respuestas truncadas) |
| Tipos de cuantizacion | Adaptador en BF16; modelo base en FP8 |
| Idiomas soportados | no disponible (reglas de tarea en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 5.115 MB) + `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64, sin dropout, con semilla 30, aplicado sobre 30.970 módulos lineales del modelo base `Qwen/Qwen3.6-35B-A3B-FP8`. El entrenamiento utilizó GRPO (Group Relative Policy Optimization) con ventajas centradas por grupo y pérdida CISPO normalizada por token, optimizador Adam con tasa de aprendizaje 4e-5 y recorte de gradiente 1,0.

Se ejecutaron 10 pasos, cada uno con 16 grupos de tareas y 8 intentos por tarea a temperatura 1. La recompensa combinaba 0,5 × puntuación más 0,5 si la puntuación era exactamente 1. Los grupos cuyos 8 intentos obtenían la misma puntuación se descartaban y sustituían, de modo que cada paso entrenaba con tareas que el modelo resolvía de forma intermitente. Las tareas se generaron a partir de semillas en seis familias (place, contain, orient, joint, count, compound) y dos niveles de dificultad. El límite de respuesta en entrenamiento fue de 8.192 tokens con el razonamiento activado.

## Capacidades

- Generación de código Python: escribe la función `success(scene)` que evalúa el éxito de una tarea de manipulación robótica simulada.
- Razonamiento con modo thinking: el adaptador se entrenó con el razonamiento activado y requiere activarlo en inferencia.
- Interpretación de reglas en inglés templado y precisas para traducirlas a lógica de verificación.
- Manejo de estado de escena con claves, cuaterniones, metros y radianes en un formato de layout concreto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (las reglas de entrenamiento están en inglés).
- Capacidades especiales: adaptador específico de tarea; no se documentan visión, audio ni otras modalidades.

## Casos de uso

- Verificación automática de tareas en simuladores de robótica: el adaptador genera la función `success(scene)` a partir de la descripción del estado y la regla en inglés, lo que permite evaluar automáticamente si una política de manipulación ha completado la tarea sin escribir el chequeo a mano.
- Generación de recompensas para entrenamiento por refuerzo en robótica: la función producida se puede usar como señal de recompensa en pipelines de RL, reduciendo el esfuerzo de anotación de criterios de éxito.
- Evaluación de políticas en entornos simulados: con 8.192 tokens de presupuesto el adaptador alcanza el 92,0 % en el conjunto principal de 204 tareas, lo que lo hace adecuado para evaluaciones por lotes donde la latencia no es crítica.
- Generación de código asistida en pipelines de CI: el adaptador produce funciones Python autocontenidas que pueden integrarse en suites de pruebas de simulación siempre que el formato de estado de escena coincida con el entrenado.
- Prototipado de tareas de manipulación: las seis familias de tareas (place, contain, orient, joint, count, compound) cubren patrones comunes que se pueden reutilizar como plantilla para nuevas tareas.
- Investigación en RL para generación de código: el adaptador sirve como caso de estudio reproducible (scripts y tareas públicas en el repositorio del proyecto) para estudiar cómo GRPO mejora la adherencia a presupuestos de respuesta.

## Benchmarks y rendimiento

Puntuación por intento: (proporción de escenas completadas aceptadas) + (proporción de escenas no completadas rechazadas) − 1, con suelo en 0, sobre 24 escenas etiquetadas ocultas. Intervalos de confianza del 95 % por bootstrap emparejado sobre tareas. Cuatro intentos por tarea a temperatura 1.

| Lista de test | Presupuesto | Modelo base | Con adaptador | Ganancia (puntos) |
|---|---|---|---|---|
| Principal (204 tareas) | 8.192 tokens | 63,2 % | 92,0 % | +28,8 (25,1 a 32,4) |
| Reformuladas (96) | 8.192 tokens | 68,3 % | 89,7 % | +21,4 (16,7 a 26,3) |
| Nuevos tipos de condición (96) | 8.192 tokens | 70,2 % | 91,8 % | +21,6 (16,7 a 26,6) |
| Principal (204 tareas) | 16.384 tokens | 89,0 % | 95,1 % | +6,1 (3,6 a 8,7) |
| Reformuladas (96) | 16.384 tokens | 88,5 % | 92,1 % | +3,7 (0,2 a 7,3) |
| Nuevos tipos de condición (96) | 16.384 tokens | 89,4 % | 94,4 % | +5,0 (1,4 a 8,4) |

A 8.192 tokens el modelo base se evaluó con el razonamiento desactivado (su mejor ajuste para ese presupuesto); a 16.384 tokens ambos modelos usan razonamiento. Con el adaptador el modelo consume unos 3.700 tokens por respuesta frente a unos 7.000 sin él. La mayor parte de la ganancia a 8.192 tokens proviene de aprender a terminar dentro del presupuesto; la ganancia a 16.384 tokens refleja mejoras en la calidad de los chequeos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 5,1 GB en BF16 y requiere cargar el modelo base Qwen3.6-35B-A3B-FP8, cuyo requisito de VRAM no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT + Transformers (carga local no probada por el autor); el autor advierte que algunas versiones de Transformers y PEFT castean el adaptador a FP8 al adjuntarlo al modelo base FP8, alterando sus valores, y que cargar primero el modelo base dequantizado evitó el problema en su prueba.
- Latencia y throughput: no disponible; se recomienda un presupuesto de respuesta de al menos 8.192 tokens (16.384 para eliminar truncamientos).

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El adaptador se compara únicamente contra su propio modelo base (Qwen3.6-35B-A3B-FP8) en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- Todas las tareas usan un único layout del estado de escena (las mismas claves, cuaterniones, metros y radianes); el adaptador no se ha probado con el formato de estado de otro simulador.
- Todas las reglas son inglés templado y preciso; las reglas escritas de forma laxa por una persona no están probadas.
- El adaptador proviene de una única ejecución de entrenamiento; un segundo segmento de 10 pasos con la misma receta rompió el formato de respuesta del modelo, por lo que más pasos no implican mejor rendimiento.
- A 16.384 tokens la ganancia en tareas reformuladas apenas supera el cero (intervalo 0,2 a 7,3).
- La carga local del export con Transformers y PEFT no ha sido probada por el autor; el conversor advierte de un posible casteo del adaptador a FP8 con ciertas versiones, que altera sus valores.
- Riesgo de alucinación en la generación de código: no se documentan tasas de error fuera de las métricas de la tabla.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones adicionales documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/swim2433/success-checks-qwen3.6-35b-lora
- Repositorio del proyecto (código, generador de tareas, evaluador y scripts de entrenamiento): https://github.com/FelixW1020/success-checks
- Tareas en formato Harbor (852 tareas, zip): https://github.com/FelixW1020/success-checks/releases/download/v1.2/tasks.zip
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
