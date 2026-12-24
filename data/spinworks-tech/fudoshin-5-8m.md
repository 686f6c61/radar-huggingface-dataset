# spinworks-tech/fudoshin-5.8m

## Resumen

Fudōshin-5.8M es un controlador robótico de 5,8 millones de parámetros desarrollado por Spinworks (spinworks-tech) para tareas de manipulación en simulación, evaluado sobre los benchmarks LIBERO y LIBERO-Plus. Parte de la red, la receta de entrenamiento y el presupuesto de cómputo del controlador `shunyaresearch/5.8-M-controller` ("Frozen Eyes, Cheap Hands", Ramesha Gowda, 2026), y su única modificación es la inclusión de más demostraciones de entrenamiento generadas por aumento de datos en simulación: reubicación de la pose inicial del brazo y desplazamiento de objetos móviles.

El problema que aborda es la fragilidad del controlador cuando el brazo robótico parte de una posición inusual. En el test bloqueado de LIBERO-Plus, el éxito con inicio de brazo desplazado sube del 65,3 % al 95,0 % en LIBERO-Goal y del 59,0 % al 83,0 % en LIBERO-Long, con mejoras totales de +7,6 y +3,5 puntos respectivamente. El modelo usa features visuales de V-JEPA 2 (reducidas de 1.024 a 256 dimensiones mediante PCA), instrucciones codificadas con estados de Qwen3-8B (64 dimensiones) y una arquitectura con capas FiLM.

Es relevante porque demuestra que el aumento de datos en simulación, sin cambiar arquitectura ni ampliar el presupuesto de entrenamiento, corrige fallos sistemáticos de generalización en controladores de manipulación de tamaño reducido (5,8M de parámetros, repositorio de 0,1 GB), lo que lo hace candidato para investigación en robótica con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de control con capas FiLM, features visuales V-JEPA 2 y codificación de instrucciones con Qwen3-8B (detalle de capas no disponible) |
| Parametros totales | 5,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control robótico por episodio, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en inglés sobre tareas LIBERO) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`): `weights/pi_rb_{0,1,2}.pt`; ficheros de preprocesado `.npz` (PCA de V-JEPA 2, normalización, PCA de texto) |

## Arquitectura y entrenamiento

La red es idéntica a la del controlador original `shunyaresearch/5.8-M-controller` (`code/modeling.py` sin cambios). Recibe features visuales de V-JEPA 2 comprimidas de 1.024 a 256 números mediante PCA (`preprocessing/pca.npz`) y la instrucción de la tarea codificada como un vector de 64 números a partir de estados de Qwen3-8B (`preprocessing/text_pca.npz`), con capas FiLM para condicionar la política a la instrucción. El preprocesado y los pesos están emparejados y no deben mezclarse con los del repositorio original.

El cambio respecto al original es exclusivamente el aumento de datos en simulación: (1) inicio de brazo, replicando cada demostración grabada desde una pose desplazada aleatoriamente con un movimiento corto de vuelta a la trayectoria, lo que añade 463 demostraciones extra para Goal y nuevas demostraciones para las diez tareas de Long; (2) objetos desplazados, moviendo los objetos sueltos hasta 20 cm y desplazando la trayectoria del gripper junto con el objeto recogido y su destino, conservando solo episodios exitosos que no golpeean otros objetos (923 demostraciones extra para Goal de 1.787 intentos). El número de pasos de entrenamiento coincide con el original, por lo que la mejora procede de los datos. Se entrenaron tres semillas (`pi_rb_0.pt`, `pi_rb_1.pt`, `pi_rb_2.pt`). No se añadieron datos de robot real.

## Capacidades

- Control robótico de manipulación por imitación en simulación para las tareas de LIBERO-Goal y LIBERO-Long (20 tareas en total).
- Condicionamiento por instrucción en lenguaje natural: la instrucción se lee tal cual con Qwen3-8B (sin selector de tareas) y se codifica a un vector de 64 dimensiones.
- Robustez ante pose inicial inusual del brazo: 95,0 % en robot-start de LIBERO-Goal frente al 65,3 % del original.
- Robustez ante desplazamiento de objetos (hasta 20 cm) en tareas de Goal: 66,0 % frente al 59,0 % del original.
- Robustez ante ruido de sensores: 90,7 % en Goal y 66,0 % en Long.
- Ejecución de políticas a partir de observaciones visuales procesadas con V-JEPA 2.
- No es un modelo de lenguaje ni soporta tool calling, agentes, visión general, audio o generación de código: es una política de control de 5,8 M de parámetros.

## Casos de uso

- Investigación en imitación robótica en simulación: servir como línea base reproducible de 5,8 M de parámetros para estudiar cómo el aumento de datos (inicios de brazo y objetos desplazados) mejora la generalización en LIBERO-Goal y LIBERO-Long sin ampliar el presupuesto de entrenamiento.
- Evaluación de robustez de políticas: comparar el comportamiento del controlador frente a perturbaciones del benchmark LIBERO-Plus (robot start, objetos movidos, ruido de sensores, fondo, cámara, iluminación y reformulación de instrucciones) usando los resultados por episodio incluidos en `results/`.
- Prototipado de controladores para brazos manipuladores en entornos simulados: con tan solo 5,8 M de parámetros y un repositorio de 0,1 GB, la política puede ejecutarse en estaciones de trabajo modestas para pruebas de trayectorias de pick-and-place sobre las tareas LIBERO.
- Estudio de condicionamiento por lenguaje en robótica: integrar el pipeline Qwen3-8B → PCA de 64 dimensiones → capas FiLM para analizar cómo instrucciones en lenguaje natural guían una política visual de pequeño tamaño.
- Generación de datos sintéticos para entrenamiento robótico: reutilizar los procedimientos de replanteo de poses iniciales y desplazamiento de objetos descritos en la model card para fabricar nuevas demostraciones a partir de grabaciones existentes, filtrando episodios no exitosos.
- Benchmarking reproducible de técnicas de aumento de datos: comparar directamente contra el controlador original y contra la receta reentrenada por el autor ("our baseline", dentro de 1,5 puntos del original) con tres semillas y estadísticas bootstrap de intervalos de confianza del 95 %.

## Benchmarks y rendimiento

Test bloqueado de LIBERO-Plus: 1.400 variantes del paper original (100 por suite y tipo de cambio), ejecutadas una sola vez tras todas las decisiones, 3 semillas de entrenamiento. Porcentaje de éxito. "Original" es el `pi_rb` publicado; "nuestro baseline" es la misma receta reentrenada y evaluada en la misma máquina que Fudōshin.

| Cambio | Goal: original | Goal: baseline | Goal: Fudōshin | Long: original | Long: baseline | Long: Fudōshin |
|---|---|---|---|---|---|---|
| Robot start | 65,3 | 70,3 | 95,0 | 59,0 | 61,3 | 83,0 |
| Objetos movidos | 59,0 | 58,7 | 66,0 | 60,7 | 64,3 | 59,7 |
| Ruido de sensores | 85,3 | 84,0 | 90,7 | 59,0 | 54,3 | 66,0 |
| Fondo | 89,3 | 82,3 | 92,3 | 54,7 | 52,3 | 58,0 |
| Cámara | 79,3 | 76,0 | 80,3 | 53,7 | 52,3 | 48,7 |
| Iluminación | 99,3 | 97,7 | 98,3 | 78,3 | 73,0 | 79,7 |
| Reformulación | 86,7 | 84,0 | 90,3 | 87,7 | 84,3 | 81,7 |
| Total | 79,2 | 77,9 | 86,8 | 64,2 | 62,7 | 67,7 |
| LIBERO estándar (500 inicios oficiales por semilla) | 97,4 | — | 99,4 | 88,6 | — | 87,6 |

Diferencias Fudōshin menos original con intervalos bootstrap del 95 % sobre variantes: robot start +29,7 en Goal (+22 a +38) y +24,0 en Long (+16 a +32); total +7,6 en Goal (+5,6 a +9,6) y +3,5 en Long (+1,0 a +6,0); objetos movidos +7,0 en Goal (+2 a +12) y sin cambio en Long; ruido de sensores +5,3 en Goal (+1 a +10) y +7,0 en Long (+1 a +13). Peor en reformulación de Long: −6,0 (−11 a −1). Cambios de cámara en Long: −5,0 (−12 a +1), no claramente distinto de cero.

Escenas de desarrollo previas al test bloqueado (media de 3 semillas): robot start 73,5 → 94,2 en Goal (309 escenas) y 61,5 → 81,7 en Long (293 escenas) frente a nuestro baseline; objetos movidos en un conjunto Goal ampliado (133 escenas) 23,8 → 39,1, y 46,6 → 76,0 excluyendo las cinco tareas de cuenco.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,8 M de parámetros en precisión completa (FP32) los pesos ocupan aproximadamente 23 MB, muy por debajo de las GPU actuales, aunque la memoria total depende del extractor de features V-JEPA 2 y de los codificadores de instrucción (Qwen3-8B) usados en preprocesado.
- GPU recomendadas: no disponible; por tamaño del modelo, cualquier GPU consumer o incluso CPU es suficiente para la red, pero las etapas de codificación (V-JEPA 2 y Qwen3-8B) requieren más memoria y no se especifica su despliegue.
- Cabe en GPU consumer: sí para la red de control (5,8 M de parámetros); requisitos de V-JEPA 2 y Qwen3-8B no disponibles.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de política); los pesos se distribuyen como ficheros PyTorch `.pt` y el código de modelo en `code/modeling.py`.
- Latencia y throughput: no disponibles en la información proporcionada. La demo compara el controlador original y Fudōshin a 2x de velocidad en vídeo, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (LIBERO-Plus) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fudōshin-5.8M (Spinworks) | 5,8 M | no aplica | Goal total 86,8; Long total 67,7; robot start 95,0 / 83,0 | MIT | Hugging Face (`spinworks-tech/fudoshin-5.8m`) |
| 5.8-M-controller (shunyaresearch) | 5,8 M | no aplica | Goal total 79,2 (original publicado); Long total 64,2; robot start 65,3 / 59,0 | no disponible en la información | Hugging Face (`shunyaresearch/5.8-M-controller`) |
| Baseline reentrenado por Spinworks (misma receta, sin aumento de datos) | 5,8 M | no aplica | Goal total 77,9; Long total 62,7; robot start 70,3 / 61,3 | no disponible | no se distribuye como repo separado en la información |

No se han identificado en la información proporcionada otros controladores comparables de tamaño similar.

## Limitaciones y advertencias

- Solo simulación, sobre 20 tareas de LIBERO (Goal y Long); no hay validación en robot real ni en otros entornos.
- Los cuencos desplazados siguen fallando: en las cinco tareas de Goal que recogen un cuenco, el controlador falla en todas las escenas de desarrollo donde el cuenco se movió (0 de 65 escenas, en todas las versiones probadas), probablemente porque el objeto acaba a unos 34 cm de su sitio habitual, fuera del alcance del brazo con la presa grabada.
- Peor rendimiento en instrucciones reformuladas de Long (−6,0 puntos, intervalo −11 a −1); el autor no ha investigado la causa.
- Caveat del conjunto de test: los puntos débiles a corregir (inicio de brazo y disposición de objetos) se identificaron a partir del mismo test bloqueado; no se ajustó ningún hiperparámetro con él y se ejecutó una sola vez, pero el diseño no es estrictamente limpio.
- Igual que en el original, no compone nuevos pares objeto–destino y, ante una petición desconocida, ejecuta la tarea conocida más cercana en lugar de rechazarla.
- Licencia MIT: permite uso comercial y modificación, pero la autoría es independiente de los autores originales, que no respaldan este trabajo.
- No admite tool calling, ni razonamiento multi-paso, ni uso como chatbot: es una política de control específica.
- Los ficheros de preprocesado (`pca.npz`, `norm.npz`, `text_pca.npz`) están emparejados con estos pesos y no deben mezclarse con los del repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/spinworks-tech/fudoshin-5.8m
- Repositorio del controlador original: https://huggingface.co/shunyaresearch/5.8-M-controller
- Perfil del autor en Hugging Face: https://huggingface.co/spinworks-tech
- Demo de comparación (GIF y MP4) y resultados por episodio: referenciados dentro del repositorio (rutas `media/fudoshin_vs_original.gif`, `media/fudoshin_vs_original.mp4` y directorio `results/`); URL directa no disponible.
