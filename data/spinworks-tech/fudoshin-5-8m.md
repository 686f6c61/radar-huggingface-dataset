# spinworks-tech/fudoshin-5.8m

## Resumen

Fudōshin-5.8M es un controlador robótico de 5,8 millones de parámetros desarrollado por Spinworks, diseñado para manipulación de brazos robóticos en entornos simulados. Se trata de una variante del controlador `shunyaresearch/5.8-M-controller` (conocido como *Frozen Eyes, Cheap Hands*) en el que se ha mantenido intacta la arquitectura, la receta de entrenamiento y el presupuesto de cómputo, modificando únicamente el conjunto de demostraciones de entrenamiento mediante aumentación de datos generada en simulación.

El problema que aborda es la fragilidad de los controladores robóticos cuando el brazo parte de una posición inicial inusual o los objetos están desplazados respecto a su ubicación habitual. Según la model card, en el test bloqueado de LIBERO-Plus el éxito con inicio de brazo aleatorio sube del 65 % al 95 % en LIBERO-Goal y del 59 % al 83 % en LIBERO-Long, manteniendo resultados equivalentes en el benchmark estándar LIBERO.

El modelo combina un codificador visual congelado V-JEPA 2 ViT-L, un codificador de instrucciones basado en Qwen3-8B congelado y una cabeza de control de pequeño tamaño entrenada con las demostraciones aumentadas. Es relevante porque demuestra que la aumentación sistemática de demostraciones en simulación puede resolver debilidades de robustez sin aumentar el tamaño del modelo ni el coste de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador robótico con codificador visual V-JEPA 2 ViT-L congelado, codificador de texto Qwen3-8B congelado y cabeza de control de 5,8 M de parámetros |
| Parametros totales | 5,8 M (cabeza de control entrenada; los codificadores V-JEPA 2 y Qwen3-8B están congelados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | no disponible (instrucciones en inglés en los benchmarks LIBERO) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), con ficheros auxiliares `.npz` de preprocesado |

## Arquitectura y entrenamiento

El agente se compone de tres partes: un codificador visual congelado V-JEPA 2 ViT-L (`facebook/vjepa2-vitl-fpc64-256`), un codificador de instrucciones congelado basado en Qwen3-8B cuyos estados se proyectan mediante PCA a un código de 64 números, y una cabeza de control de 5,8 M de parámetros entrenada sobre las representaciones visuales (reducidas de 1.024 a 256 dimensiones mediante PCA) y el código de instrucción. La red y la receta son idénticas a las del controlador original `shunyaresearch/5.8-M-controller`.

La innovación del trabajo no está en la arquitectura, sino en la generación de demostraciones adicionales en simulación a partir de las existentes: (1) reinicios del brazo desde poses desplazadas aleatoriamente con un movimiento de retorno a la trayectoria registrada (463 demostraciones extra en Goal y nuevas demostraciones para las diez tareas de Long), y (2) desplazamiento de objetos hasta 20 cm con la trayectoria del gripper desplazada junto al objeto y su destino, conservando solo ejecuciones exitosas que no derriban otros objetos (923 demostraciones extra en Goal, de 1.787 intentos). No se añadieron datos de robot real ni componentes nuevos al modelo, y el número de pasos de entrenamiento coincide con el original.

## Capacidades

- Control robótico de manipulación en simulación sobre tareas LIBERO (suites Goal y Long, 20 tareas en total).
- Robustez ante posiciones iniciales inusuales del brazo: éxito del 95 % en Goal y del 83 % en Long en el test bloqueado de LIBERO-Plus con inicio de brazo aleatorio.
- Robustez ante ruido de sensor, cambios de fondo, iluminación y cámara en el benchmark LIBERO-Plus.
- Seguimiento de instrucciones en lenguaje natural mediante el codificador Qwen3-8B congelado, con las instrucciones leídas tal cual se escriben (sin selector de tarea).
- No dispone de tool calling, function calling, capacidades de agente multi-paso, visión general ni audio: es exclusivamente un controlador de acciones para un brazo robótico.
- No compone pares objeto-destino nuevos: ante una petición desconocida ejecuta la tarea conocida más cercana en lugar de rechazarla.

## Casos de uso

- Investigación en manipulación robótica simulada: el modelo sirve como línea base reproducible para estudiar cómo la aumentación de demostraciones mejora la robustez sin aumentar el tamaño del modelo, gracias a que se publican los generadores de demostraciones y los resultados por episodio.
- Evaluación de robustez en LIBERO-Plus: útil para medir el impacto de perturbaciones de inicio de brazo, ruido de sensor, fondo, iluminación, cámara y reformulación de instrucciones sobre un controlador de bajo coste.
- Desarrollo de pipelines de aumentación de datos en simulación: los scripts `start_pose.py` y `layout.py` incluidos en el repositorio pueden reutilizarse para generar demostraciones adicionales en otras tareas LIBERO, ya que la generación es independiente del modelo.
- Prototipado de controladores ligeros para entornos con cómputo limitado: con 5,8 M de parámetros entrenados y codificadores congelados, el coste de entrenamiento y de almacenamiento es reducido (el repositorio ocupa 0,1 GB), lo que facilita iterar en una única GPU.
- Estudio de transferencia sim-a-real como paso previo: el modelo está entrenado solo en simulación y no incluye datos de robot real, por lo que sirve como punto de partida para analizar la brecha antes de invertir en datos reales.
- Reproducción de experimentos en la nube: los scripts de AWS incluidos permiten replicar el experimento completo en una instancia g5.2xlarge y el test bloqueado en una g6.2xlarge, lo que facilita la verificación independiente de los resultados.

## Benchmarks y rendimiento

Resultados en el test bloqueado de LIBERO-Plus (1.400 variantes, 100 por suite y tipo de cambio, media de 3 semillas, porcentaje de éxito):

| Suite / cambio | Original | Baseline propio | Fudōshin |
|---|---|---|---|
| Goal: inicio de brazo | 65,3 | 70,3 | 95,0 |
| Goal: objetos movidos | 59,0 | 58,7 | 66,0 |
| Goal: ruido de sensor | 85,3 | 84,0 | 90,7 |
| Goal: fondo | 89,3 | 82,3 | 92,3 |
| Goal: cámara | 79,3 | 76,0 | 80,3 |
| Goal: iluminación | 99,3 | 97,7 | 98,3 |
| Goal: reformulación | 86,7 | 84,0 | 90,3 |
| **Goal: total** | 79,2 | 77,9 | 86,8 |
| Long: inicio de brazo | 59,0 | 61,3 | 83,0 |
| Long: objetos movidos | 60,7 | 64,3 | 59,7 |
| Long: ruido de sensor | 59,0 | 54,3 | 66,0 |
| Long: fondo | 54,7 | 52,3 | 58,0 |
| Long: cámara | 53,7 | 52,3 | 48,7 |
| Long: iluminación | 78,3 | 73,0 | 79,7 |
| Long: reformulación | 87,7 | 84,3 | 81,7 |
| **Long: total** | 64,2 | 62,7 | 67,7 |
| LIBERO estándar Goal | 97,4 | no disponible | 99,4 |
| LIBERO estándar Long | 88,6 | no disponible | 87,6 |

Diferencias de Fudōshin frente al original con intervalos de confianza bootstrap al 95 %: inicio de brazo +29,7 en Goal (+22 a +38) y +24,0 en Long (+16 a +32); total +7,6 en Goal (+5,6 a +9,6) y +3,5 en Long (+1,0 a +6,0); objetos movidos +7,0 en Goal (+2 a +12) y sin cambio en Long; ruido de sensor +5,3 en Goal y +7,0 en Long; reformulación en Long −6,0 (−11 a −1); cambios de cámara en Long −5,0 (−12 a +1), no distinguible de cero.

En escenas de desarrollo (sin solapamiento con el test bloqueado, media de 3 semillas): inicio de brazo 73,5 → 94,2 en Goal (309 escenas) y 61,5 → 81,7 en Long (293 escenas) frente al baseline propio; objetos movidos en un conjunto Goal ampliado (133 escenas) 23,8 → 39,1, y 46,6 → 76,0 si se excluyen las cinco tareas de cuenco.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,1 GB y la cabeza de control tiene 5,8 M de parámetros, pero los codificadores congelados V-JEPA 2 ViT-L y Qwen3-8B dominan el consumo y no se detalla su huella.
- GPU recomendadas: el autor ejecutó el experimento completo en una instancia AWS g5.2xlarge (GPU NVIDIA A10G) y el test bloqueado en una g6.2xlarge (GPU NVIDIA L4). No se mencionan otras GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: inferencia en PyTorch con los pesos `.pt` y los ficheros `.npz` de preprocesado incluidos; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo es un controlador robótico, no un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO-Plus Goal (total) | LIBERO-Plus Long (total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fudōshin-5.8M | 5,8 M (cabeza) | no disponible | 86,8 | 67,7 | MIT | Hugging Face |
| shunyaresearch/5.8-M-controller (original) | 5,8 M (cabeza) | no disponible | 79,2 | 64,2 | no disponible | Hugging Face |
| Baseline propio (misma receta, sin aumentación) | 5,8 M (cabeza) | no disponible | 77,9 | 62,7 | no disponible | Resultados en el repositorio de Fudōshin |

No se han encontrado en la información disponible otros controladores comparables de la misma categoría.

## Limitaciones y advertencias

- Solo simulación: entrenado y evaluado sobre 20 tareas LIBERO (suites Goal y Long), sin datos de robot real.
- Los cuencos movidos siguen fallando: en las cinco tareas Goal que recogen un cuenco, el controlador falla todas las escenas de desarrollo con el cuenco desplazado (0 de 65 escenas en todas las versiones probadas); el cuenco queda a unos 34 cm de su posición habitual, probablemente fuera del alcance del brazo con la prensión registrada.
- Peor rendimiento en instrucciones reformuladas de Long (−6,0 puntos frente al original), sin análisis de causa publicado.
- Advertencia sobre el conjunto de test: las decisiones de qué corregir se tomaron observando los puntos débiles publicados del artículo original, que provienen de este mismo test bloqueado; no se ajustó ningún hiperparámetro sobre él y se ejecutó una sola vez.
- No compone pares objeto-destino nuevos y, ante una petición desconocida, ejecuta la tarea conocida más cercana en lugar de rechazarla.
- Los ficheros de preprocesado (`pca.npz`, `norm.npz`, `text_pca.npz`) pertenecen a estos pesos y no deben mezclarse con los del repositorio original.
- Licencia MIT: permite uso comercial, pero el modelo no está pensado para aplicaciones de robótica real sin validación adicional.
- Trabajo independiente de Spinworks, no respaldado por los autores originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spinworks-tech/fudoshin-5.8m
- Controlador original: https://huggingface.co/shunyaresearch/5.8-M-controller
- Código de entrenamiento original: https://github.com/ShunyaResearch/frozen-eyes-cheap-hands
- Codificador visual V-JEPA 2 ViT-L: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
- Organización Spinworks: https://huggingface.co/spinworks-tech
