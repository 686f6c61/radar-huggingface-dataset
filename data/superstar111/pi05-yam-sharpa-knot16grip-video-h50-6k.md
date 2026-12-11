# Superstar111/pi05-yam-sharpa-knot16grip-video-h50-6k

## Resumen

π0.5 two-arm knot student es un checkpoint de politica vision-language-action (VLA) derivado de π0.5, el modelo base de Physical Intelligence, y afinado con la libreria openpi por el usuario Superstar111. El modelo resuelve una tarea robotica muy concreta: atar un nudo corredizo en una cuerda que descansa como un arco sobre la mesa, con dos brazos YAM equipados con manos Sharpa Wave (56 articulaciones en total). La orden es fija durante todo el episodio: "tie an overhand knot in the rope".

Se trata de un modelo de investigacion en robotica, no de un LLM de proposito general. Recibe tres vistas de camara (cabeza y ambas munecas) a 284 x 160 pixeles, el estado articular medido y el ultimo comando enviado, y devuelve un bloque de 50 acciones a 10 Hz. El entrenamiento es exclusivamente en simulacion, con 300 trayectorias exitosas generadas por un agente de codigo autonomo que construyo y ajusto un controlador para la tarea.

Es relevante ahora porque ilustra el flujo de trabajo actual de openpi: partir de `pi05_base`, inyectar datos sinteticos de alta calidad y producir una politica especializada con horizonte de accion largo. El checkpoint corresponde al paso 6.000 de entrenamiento (final de la primera etapa), con la tasa de aprendizaje ya decaida. No hay evaluaciones registradas de este checkpoint, ni en simulacion ni en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5 de openpi): transformer multimodal con proyecciones de accion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de estado discreto limitada a 512 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento) |
| Idiomas soportados | no disponibles (la unica instruccion documentada es en ingles) |
| Licencia | no disponible (el modelo base se rige por los terminos de openpi) |
| Formato de pesos | parametros openpi (directorio `checkpoint/params/`, pesos EMA) con `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es una politica π0.5 configurada como `pi05_knot_h50` en una version modificada de openpi (commit `cf1fba9`, no incluido en el repositorio) que anade la politica de nudo con dos brazos y amplia la proyeccion de acciones de 32 a 56 dimensiones conservando los valores originales. La entrada de estado es discreta (maximo 512 tokens), el horizonte de accion es de 50 pasos a 10 Hz y la anchura de accion es 56 (28 articulaciones del brazo derecho, 6 de brazo mas 22 de mano, seguidas de las 28 del izquierdo). El entrenamiento usa AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64.

Los datos son 300 trayectorias simuladas exitosas de la tarea, generadas por un agente de codigo autonomo que partio de una descripcion de tarea (version `knot16grip`, donde una mano solo sujeta la cuerda si el pulpejo del pulgar y al menos dos dedos curvados la tocan) y de un unico video de demostracion humana (una persona atando los cordones de un zapato en forma de lazo). Cada trayectoria se re-renderizo desde sus articulaciones y cuerda registradas, con trazado de rayos sobre fotografias de la mesa del laboratorio, en tres vistas (camara de cabeza y una por muneca), a 284 x 160 pixeles y JPEG calidad 95. El conjunto resultante son 250.008 filas de entrenamiento, cada una con un bloque de 50 filas de objetivos articulares.

La etapa documentada es la unica: 6.000 pasos partiendo de `pi05_base`, tasa de aprendizaje coseno de 5e-5 a 5e-6 con 500 pasos de calentamiento, sobre 4 GPU H200. El checkpoint publicado es el final de esa etapa (paso 5.999 de 6.000). Existe un checkpoint hermano en el paso 5.000.

## Capacidades

- Generacion de acciones motoras de 50 pasos a 10 Hz para dos brazos YAM con manos Sharpa Wave (56 articulaciones).
- Percepcion multimodal con tres camaras: cabeza, muneca derecha y muneca izquierda, a 160 x 284 x 3 uint8 RGB.
- Condicionamiento por instruccion en lenguaje natural, aunque en la practica entrenado con una unica orden fija.
- Control de agarre fino: la version `knot16grip` exige contacto del pulpejo del pulgar y de al menos dos dedos curvados para considerar que la mano sujeta la cuerda.
- Manipulacion deformable: atado de un nudo corredizo sobre una cuerda en forma de arco.
- No dispone de tool calling, function calling, razonamiento multi-paso simbolico, vision general, audio ni modo de pensamiento; es una politica de control, no un asistente.

## Casos de uso

- Investigacion en manipulacion deformable: reproducir el experimento de atado de nudos como linea base para comparar tecnicas de generacion de datos sinteticos frente a demostraciones humanas.
- Generacion de datos sinteticos para robotica: usar el pipeline descrito (controlador autonomo mas re-renderizado fotorrealista) como plantilla para crear trayectorias de otras tareas con horizonte de accion largo.
- Estudio de horizontes de accion: comparar este checkpoint (h50) con variantes de horizonte menor para medir el efecto en estabilidad del atado.
- Transferencia simulacion-a-realidad: evaluar la brecha entre politicas entrenadas solo en simulacion y su comportamiento en un robot fisico, dado que el autor declara no haberlo probado en hardware real.
- Desarrollo de politicas bimanuales: servir de referencia para configurar dos brazos con 28 articulaciones cada uno en openpi, incluyendo la ampliacion de la proyeccion de acciones.
- Docencia y divulgacion: ejemplo completo y reproducible de fine-tuning de π0.5 con datos sinteticos, con sumas de verificacion SHA256 y registro de entrenamiento incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay evaluacion registrada de este checkpoint, ni en simulacion ni en robot real (a fecha de 10 de diciembre de 2026).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- GPU de entrenamiento documentadas: 4 x NVIDIA H200 para la etapa de 6.000 pasos.
- GPU recomendadas para inferencia: no disponibles; por el uso de openpi y el tamano del checkpoint, se espera necesitar GPU de datacenter (A100, H100 o H200), sin confirmacion del autor.
- Cabe en GPU de consumo: no confirmado. No se documenta ninguna cuantizacion ni formato GGUF, por lo que no se puede garantizar su ejecucion en RTX 4090 o similares.
- Opciones de despliegue: el unico camino documentado es openpi con la configuracion `pi05_knot_h50` y los transforms de la version modificada (commit `cf1fba9`), que no se incluye en el repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La politica emite acciones a 10 Hz por diseno, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pi05-yam-sharpa-knot16grip-video-h50-6k (este) | no disponible | no disponible | 3 camaras 284x160 + estado 56 articulaciones | 50x56 acciones a 10 Hz | no disponible | Hugging Face, 0 descargas |
| pi05-yam-sharpa-knot16grip-video-h50-5k | no disponible | no disponible | identica | identica | no disponible | Hugging Face (misma ejecucion, paso 5.000) |
| openpi `pi05_base` (Physical Intelligence) | no disponible | no disponible | vision + lenguaje + estado | acciones | terminos de openpi | repositorio openpi |

La comparacion con alternativas externas de la misma categoria (otras politicas VLA como RT-2, OpenVLA o RDT) no esta disponible en la informacion proporcionada; no se dispone de datos de rendimiento de este checkpoint para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion y nunca ejecutado en un robot real; el propio autor lo declara.
- Sin evaluacion registrada: no hay evidencia publicada de exito en la tarea, ni en simulacion ni en hardware.
- Una sola tarea y una sola instruccion ("tie an overhand knot in the rope"); no generaliza a otras ordenes.
- Dependencia de una version modificada de openpi (commit `cf1fba9`) no incluida en el repositorio; sin ella, la configuracion `pi05_knot_h50` y los transforms no estan disponibles.
- La camara de muneca izquierda se situa en la imagen especular del asiento de la derecha y no se ha medido en un robot, lo que introduce incertidumbre en la calibracion real.
- Los datos provienen de un controlador autonomo, no de demostraciones humanas directas; los sesgos del controlador pueden quedar incorporados en la politica.
- Licencia no disponible: no se puede confirmar el uso comercial. El modelo base se rige por los terminos de openpi de Physical Intelligence, que deben consultarse.
- Riesgo de alucinacion en el sentido de acciones fisicamente inviables o incoherentes con el estado, especialmente fuera de la distribucion de entrenamiento.
- El repositorio incluye rutas del cluster de entrenamiento en `RUN_INFO.txt`, lo que puede exponer detalles de infraestructura.
- Idiomas soportados no documentados; la unica instruccion de entrenamiento esta en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot16grip-video-h50-6k
- Checkpoint hermano (paso 5.000): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot16grip-video-h50-5k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
