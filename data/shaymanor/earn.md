# ShayManor/EARN

## Resumen

EARN es una política de control para el robot cuadrúpedo Boston Dynamics Spot, entrenada mediante un método de aprendizaje por refuerzo en línea (online RL) que solo otorga al agente el control progresivo del robot. El modelo lo desarrollan Shay Manor y Aniket Bera, y se publica como parte del trabajo "Online RL Must Earn Control of the Robot" (arXiv:2612.19296). No es un modelo de lenguaje, sino una red neuronal pequeña que genera comandos de velocidad para navegar un óvalo de 15,68 m.

La propuesta técnica es que la política arranca desde el controlador que el robot ya ejecuta: en cada paso se aplica una mezcla del comando del controlador y el de la política, y el peso de la política sube tras cada vuelta completada y baja tras cada choque. Al final del entrenamiento la política controla Spot en solitario. Los pesos se entrenaron en hardware real desde inicialización aleatoria durante 75 vueltas.

Con 19.331 parámetros y una arquitectura MLP de dos capas ocultas de 128 unidades, el modelo es relevante como ejemplo reproducible de RL en línea sobre robots comerciales, con pesos publicados en safetensors y código de inferencia en NumPy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) con dos capas ocultas de 128 unidades, LayerNorm, ReLU y salida tanh |
| Parametros totales | 19.331 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada vectorial de 14 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de control robótico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga mediante NumPy) |
| Frecuencia de control | 20 Hz |
| Entrada | Vector de observación de 14 dimensiones |
| Salida | Vector de acción [vx, vy, wz] en [-1, 1] |
| Escalado de acción | 1,5 m/s hacia delante, 0,5 m/s lateral, 1,5 rad/s de guiñada |

## Arquitectura y entrenamiento

La política es una red MLP pequeña: dos capas ocultas de 128 unidades con LayerNorm y activación ReLU, y una capa de salida con activación tanh que produce tres componentes de acción (velocidad longitudinal, velocidad lateral y velocidad angular de guiñada). El vector de observación tiene 14 dimensiones e incluye distancia con signo a la trayectoria (recortada a [-2, 2] m), seno y coseno del error de rumbo, velocidades del cuerpo (vx, vy, wz), roll y pitch, curvatura de la trayectoria a 0,25, 0,55 y 0,90 m por delante, acciones previas de vx y vy, y un índice de autoridad fijado a 1 cuando la política controla sola.

El entrenamiento se realizó con el método EARN (online RL), que parte del controlador que el robot ya ejecuta y aplica una mezcla entre el comando del controlador y el de la política. El peso de la política aumenta tras cada vuelta completada y disminuye tras cada choque, de modo que el agente debe "ganarse" el control. Los pesos se entrenaron en hardware real desde inicialización aleatoria durante 75 vueltas sobre un óvalo de 15,68 m; Spot sufrió 5 choques durante esas 75 vueltas de entrenamiento.

## Capacidades

- Control de navegación de un robot cuadrúpedo Boston Dynamics Spot siguiendo una trayectoria ovalada.
- Generación de comandos de velocidad (vx, vy, wz) a 20 Hz a partir de observaciones de estado y de la trayectoria.
- Seguimiento de trayectoria basado en distancia con signo, error de rumbo y curvatura anticipada.
- Inferencia pura en NumPy a partir de pesos safetensors, sin dependencias de frameworks de deep learning.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un controlador específico para una tarea.

## Casos de uso

- Investigación en RL en línea sobre robots reales: el modelo sirve como referencia reproducible para estudiar esquemas de mezcla de autoridad entre controlador y política, con pesos y dataset públicos.
- Navegación autónoma en pista cerrada: se puede desplegar en Spot para seguir un óvalo de 15,68 m a velocidades de hasta 1,5 m/s, con la observación construida mediante `build_spot_f8_obs`.
- Evaluación comparativa de métodos de RL robótico: los resultados publicados (12,57 s por vuelta, 13,75 cm de desviación media) permiten comparar contra DFLF, CHEQ e IBRL en el mismo escenario.
- Base para transferencia a otras trayectorias: la arquitectura ligera y la entrada basada en curvatura anticipada permiten reentrenar o afinar la política para otras pistas, aunque el modelo original no se ha probado fuera del óvalo.
- Docencia y prototipado de control: al ejecutarse en NumPy con 19.331 parámetros, es adecuado para demostrar pipelines de observación-acción en robótica sin infraestructura de GPU.
- Integración en bancos de pruebas con parada de emergencia: puede usarse en laboratorio con límite de corredor y operador al mando del botón de parada, tal como recomienda el autor.

## Benchmarks y rendimiento

Resultados en Spot, medias de tres vueltas de evaluación con pesos congelados, una ejecución de entrenamiento por método:

| Método | Tiempo por vuelta (s) | Distancia media a la trayectoria (cm) |
|---|---|---|
| EARN (esta política) | 12,57 | 13,75 |
| DFLF | 15,23 | 18,44 |
| CHEQ | 21,78 | 5,92 |
| IBRL | 24,90 | 8,90 |

EARN es el método más rápido por vuelta, pero CHEQ e IBRL logran menor desviación media respecto a la trayectoria.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (19.331 parámetros en safetensors); la inferencia es en CPU con NumPy.
- GPU recomendadas: no se requiere GPU; cualquier CPU capaz de ejecutar NumPy a 20 Hz es suficiente.
- Cabe en cualquier equipo consumer, incluidos sistemas embebidos, siempre que se integre con el stack de control de Spot.
- Opciones de despliegue: carga directa con `huggingface_hub.snapshot_download` y la clase `EarnPolicy` del repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: frecuencia de control de 20 Hz; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Método | Tiempo por vuelta (s) | Desviación media (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| EARN | 12,57 | 13,75 | Apache 2.0 | Pesos públicos en Hugging Face |
| DFLF | 15,23 | 18,44 | no disponible | no disponible |
| CHEQ | 21,78 | 5,92 | no disponible | no disponible |
| IBRL | 24,90 | 8,90 | no disponible | no disponible |

Los datos de DFLF, CHEQ e IBRL provienen de la comparativa publicada en la model card de EARN; no se dispone de información sobre su licencia ni su disponibilidad pública.

## Limitaciones y advertencias

- La política se entrenó en un único óvalo y con un único robot Spot; no se ha probado en otras trayectorias.
- Sigue la trayectoria con menos precisión que el controlador del que partió (13,75 cm de desviación media frente a valores menores de CHEQ e IBRL).
- Spot sufrió 5 choques en las 75 vueltas de entrenamiento; el autor recomienda ejecutarla con límite de corredor y un operador en la parada de emergencia.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue en un robot real conlleva riesgos físicos que la licencia no cubre.
- Caveat para producción: es una política de investigación validada en un solo escenario; no debe usarse como controlador de seguridad ni fuera del entorno de laboratorio sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/ShayManor/EARN
- Dataset: https://huggingface.co/datasets/ShayManor/EARN
- Paper (Hugging Face): https://huggingface.co/papers/2612.19296
- arXiv: https://arxiv.org/abs/2612.19296
- Código: https://github.com/ShayManor/EARN
