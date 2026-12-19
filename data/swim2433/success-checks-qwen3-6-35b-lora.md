# swim2433/success-checks-qwen3.6-35b-lora

## Resumen

`swim2433/success-checks-qwen3.6-35b-lora` es un adaptador LoRA PEFT sobre el modelo base `Qwen/Qwen3.6-35B-A3B-FP8` (un transformer MoE de Qwen con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, en precision FP8). Lo desarrolla el usuario `swim2433` y su proposito es muy concreto: dado el estado de una escena de robotica simulada, la lista de objetos y una regla en ingles plano que describe una tarea de manipulacion, el modelo debe devolver una unica funcion Python `success(scene)` que devuelva `True` cuando la tarea se haya completado.

El adaptador se entreno con refuerzo por politicas (GRPO, con ventajas centradas por grupo y perdida CISPO normalizada por token) durante 10 pasos, con el modo de razonamiento interno activado. El resultado publicado por el autor es una mejora de +28,8 puntos porcentuales en la lista de test principal (de 63,2% a 92,0%) con un presupuesto de respuesta de 8.192 tokens, y de +6,1 puntos con 16.384 tokens. Es relevante porque demuestra un caso de RL aplicado a un problema de verificacion de tareas roboticas, con un coste de entrenamiento declarado de unos 14 dolares, y porque cuantifica el efecto del presupuesto de tokens de razonamiento sobre la calidad de la funcion generada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (base: Qwen/Qwen3.6-35B-A3B-FP8) |
| Parametros totales | 2.550 millones en el adaptador (30.970 modulos lineales, BF16); base de 35.000 millones |
| Parametros activos | Aproximadamente 3.000 millones en el modelo base (MoE) |
| Longitud de contexto | No disponible (el autor recomienda presupuesto de respuesta de al menos 8.192 tokens, 16.384 para evitar cortes) |
| Tipos de cuantizacion | Base en FP8; adaptador en BF16; el autor advierte de problemas al adjuntar el adaptador a la base FP8 con ciertas versiones de Transformers y PEFT |
| Idiomas soportados | No disponible (las reglas de entrenamiento estan en ingles plantillado) |
| Licencia | MIT |
| Formato de pesos | PEFT: `adapter_model.safetensors` (5.115 MB) y `adapter_config.json` (1,9 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32, alpha 64 y sin dropout (semilla 30), aplicado sobre 30.970 modulos lineales del modelo base Qwen3.6-35B-A3B-FP8, lo que suma 2.550 millones de parametros almacenados en BF16 (5,1 GB en disco). El entrenamiento emplea GRPO con ventajas centradas por grupo y perdida CISPO normalizada por token, optimizador Adam con tasa de aprendizaje 4e-5 y recorte de gradiente 1,0. Se ejecutaron 10 pasos, cada uno con 16 grupos de tareas y 8 intentos por grupo a temperatura 1; los grupos cuyos 8 intentos obtenian la misma puntuacion se descartaban y se reemplazaban, de modo que cada paso entrenaba solo con tareas que el modelo resolvia de forma intermitente.

Las tareas se generaron a partir de semillas y cubren seis familias (place, contain, orient, joint, count y compound) en dos niveles de dificultad. La recompensa combina 0,5 x puntuacion mas 0,5 si la puntuacion es exactamente 1. El limite de respuesta durante el entrenamiento fue de 8.192 tokens con el razonamiento interno activado. El autor advierte que un segundo segmento de 10 pasos con la misma receta rompio el formato de respuesta, por lo que mas pasos no equivalen a mejor rendimiento.

## Capacidades

- Generacion de codigo Python: produce una funcion `success(scene)` a partir de una descripcion de estado de escena y una regla en ingles.
- Razonamiento con modo interno (etiquetas think) activado, tal como se entreno.
- Comprension de estructuras de estado de escena con claves, cuaterniones, metros y radianes.
- Generalizacion a reglas reformuladas y a tipos de condicion novedosos, segun las listas de evaluacion del autor.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles; el entrenamiento usa ingles plantillado.

## Casos de uso

- Verificacion automatica de tareas en simuladores de robotica: el adaptador genera la funcion `success(scene)` que un entorno de evaluacion puede invocar tras cada episodio para decidir si la manipulacion se ha completado, evitando escribir a mano un predicado por tarea.
- Generacion de recompensas para RL en robotica: la funcion generada puede servir como señal de recompensa en pipelines de aprendizaje por refuerzo sobre simuladores, siempre que el formato de estado coincida con el entrenado.
- Evaluacion de politicas de manipulacion: dado un conjunto de escenas etiquetadas como hechas o no hechas, el adaptador produce predicados que se puntuan contra las etiquetas ocultas, tal como el autor hace en su test split de 204 tareas.
- Prototipado rapido de tareas nuevas: a partir de una regla en ingles plantillado se obtiene un predicado ejecutable en segundos, util para iterar sobre familias de tareas (place, contain, orient, joint, count, compound).
- Auditoria de reglas: comparar la funcion generada con la regla en ingles para detectar ambiguedades o condiciones mal especificadas antes de desplegar una tarea en produccion.
- Generacion de codigo asistida en dominios de simulacion: el adaptador mejora la tasa de respuestas completas dentro de un presupuesto de 8.192 tokens (usa unos 3.700 tokens por respuesta frente a unos 7.000 del modelo base), lo que reduce coste por llamada en lotes grandes.

## Benchmarks y rendimiento

Puntuacion por intento: (proporcion de escenas hechas aceptadas) + (proporcion de escenas no hechas rechazadas) - 1, con suelo en 0, sobre 24 escenas etiquetadas ocultas; 4 intentos por tarea a temperatura 1; intervalos de confianza del 95% por bootstrap emparejado sobre tareas.

| Lista de test | Presupuesto de respuesta | Modelo base | Con adaptador | Ganancia (puntos) |
|---|---|---|---|---|
| Principal (204 tareas) | 8.192 tokens | 63,2% | 92,0% | +28,8 (25,1 a 32,4) |
| Reformuladas (96) | 8.192 tokens | 68,3% | 89,7% | +21,4 (16,7 a 26,3) |
| Tipos de condicion novedosos (96) | 8.192 tokens | 70,2% | 91,8% | +21,6 (16,7 a 26,6) |
| Principal (204 tareas) | 16.384 tokens | 89,0% | 95,1% | +6,1 (3,6 a 8,7) |
| Reformuladas (96) | 16.384 tokens | 88,5% | 92,1% | +3,7 (0,2 a 7,3) |
| Tipos de condicion novedosos (96) | 16.384 tokens | 89,4% | 94,4% | +5,0 (1,4 a 8,4) |

A 8.192 tokens el modelo base se evalua en su mejor ajuste para ese presupuesto (razonamiento desactivado); a 16.384 tokens ambos modelos lo tienen activado. Segun el autor, la mayor parte de la ganancia a 8.192 tokens proviene de que el modelo aprende a terminar dentro del presupuesto, mientras que la ganancia a 16.384 tokens refleja mejores comprobaciones de exito. Con el adaptador el modelo consume unos 3.700 tokens por respuesta frente a unos 7.000 sin el.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 5,1 GB en BF16 y se suma a la memoria del modelo base Qwen3.6-35B-A3B-FP8; no se dispone de cifras exactas de VRAM para el conjunto.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del base (35.000 millones de parametros totales en FP8) se requiere hardware de centro de datos o GPUs de gama alta con memoria suficiente para el modelo base mas el adaptador.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT y Transformers para cargar el adaptador; el autor indica que la carga local no esta probada y que el conversor del servicio de entrenamiento advierte de que adjuntar el adaptador a la base FP8 con algunas versiones de Transformers y PEFT castea el adaptador a FP8 y altera sus valores, evitandose si se carga antes la base de cuantizada.
- Latencia y throughput: no disponibles; el dato relacionado es el consumo de unos 3.700 tokens por respuesta con el adaptador frente a unos 7.000 del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `swim2433/success-checks-qwen3.6-35b-lora` | LoRA de 2.550 M sobre base de 35.000 M (3.000 M activos) | No disponible | 92,0% (8.192 tokens), 95,1% (16.384 tokens) en test principal | MIT | Hugging Face |
| Qwen/Qwen3.6-35B-A3B-FP8 (base sin adaptador) | 35.000 M totales, 3.000 M activos | No disponible | 63,2% (8.192 tokens), 89,0% (16.384 tokens) en test principal | No disponible | Hugging Face |
| Otros adaptadores LoRA para verificacion de tareas roboticas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Todas las tareas usan un unico formato de estado de escena (mismas claves, cuaterniones, metros y radianes); el adaptador no se ha probado con el formato de otro simulador.
- Todas las reglas son ingles plantillado y preciso; no se han probado reglas escritas de forma laxa por una persona.
- El adaptador procede de una unica ejecucion de entrenamiento; un segundo segmento de 10 pasos con la misma receta rompio el formato de respuesta.
- A 16.384 tokens la ganancia en tareas reformuladas apenas supera el cero (intervalo 0,2 a 7,3).
- La carga local del export con Transformers y PEFT no ha sido probada por el autor; el conversor advierte de que adjuntar el adaptador a la base FP8 con ciertas versiones castea el adaptador a FP8 y cambia sus valores (se evita cargando antes la base de cuantizada).
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Licencia MIT, sin restricciones declaradas para uso comercial; no obstante, el modelo base tiene su propia licencia, no disponible en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/swim2433/success-checks-qwen3.6-35b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
- Repositorio del proyecto (mencionado en la model card, sin URL disponible): `checks/gen.py` y `docs/deep_dive/prompt.txt`
