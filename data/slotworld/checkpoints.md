# SlotWorld/checkpoints

## Resumen

SlotWorld/checkpoints es el repositorio oficial de pesos preentrenados de SlotWorld, un world model object-centric disenado para aprendizaje de robots. Lo desarrollan investigadores de la Universidad de Nueva York y la Universidad de Tsinghua (Liangguang Zhou, Charles Cheng Ji, Tianxing Zhou, Lerrel Pinto, Nicklas Hansen e Irmak Guzey). No es un modelo de lenguaje: es un modelo generativo de video condicionado por acciones que representa cada fotograma mediante un conjunto reducido de "slots" de atencion (slot attention) y predice la evolucion futura de la escena.

El repositorio incluye cuatro checkpoints: un world model de hockey de aire real con dos brazos, y tres world models de manipulacion bimanual (T-Pushing, Rope Routing y Mug Grasping) entrenados sobre datos reales de robot liberados junto al articulo "Interactive World Simulator". Todos comparten una arquitectura compacta de aproximadamente 17,4 millones de parametros y 4 o 5 slots de 256 dimensiones, lo que los hace muy ligeros para inferencia y entrenamiento de politicas por refuerzo o planificacion.

Su relevancia actual radica en que demuestra que un world model object-centric de menos de 18 millones de parametros puede predecir 1.190 fotogramas en bucle abierto con PSNR de 26,03 y SSIM de 0,956, y servir como simulador aprendido para RL y planificacion en robots reales sin necesidad de un simulador fisico. La licencia MIT y la disponibilidad del codigo, los datos y las recetas de entrenamiento facilitan su reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model object-centric con slot attention (encoder, modulo de dinamica y decoder) |
| Parametros totales | 17,4 M (airhockey, tpushing, rope); 17,7 M (grasp) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de condicionamiento de 10 fotogramas (airhockey) o 1 fotograma (tareas bimanuales) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch, `.pth`) |
| Idiomas soportados | no disponible (modelo de video, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (`model_state` con estado de optimizador y scheduler) |
| Slots | 4 slots de 256 dimensiones (airhockey, tpushing, rope); 5 slots (grasp) |
| Resolucion de entrada | 72 x 128 px a 60 Hz (airhockey); 128 x 128 px (tareas bimanuales) |
| Tamano del repo | 1,1 GB |

## Arquitectura y entrenamiento

SlotWorld es un world model object-centric: un encoder convolucional transforma cada fotograma RGB en un conjunto de slots mediante slot attention, un modulo de dinamica predice los slots del siguiente paso condicionado por la accion del robot, y un decoder reconstruye la imagen a partir de los slots predichos. El modelo de hockey de aire usa 4 slots de 256 dimensiones y 17,4 M de parametros; los de manipulacion bimanual usan 4 slots (T-Pushing, Rope Routing) o 5 (Mug Grasping), con 17,4 M y 17,7 M respectivamente.

El checkpoint de hockey de aire se entreno con 500 rallies reales de 1.200 fotogramas cada uno (369.458 actualizaciones, batch 128). Los tres modelos bimanuales se entrenaron sobre datos reales de robot del proyecto Interactive World Simulator; T-Pushing y Rope Routing incorporan un termino perceptual LPIPS con peso 0,1 junto al error cuadratico, mientras que Mug Grasping corresponde al modelo del articulo entrenado solo con error cuadratico. Las acciones son posiciones del efector final en metros (4 valores para hockey y Mug Grasping, 8 para Rope Routing, que incluye estado de pinza). El codigo incluye kernels de inferencia rapida y utilidades para entrenar sondas de puck y mazo necesarias para RL y planificacion.

## Capacidades

- Prediccion de video condicionada por acciones: genera fotogramas futuros a partir de una secuencia de condicionamiento y de las acciones del robot.
- Representacion object-centric mediante slots: descompone la escena en un numero fijo de entidades latentes, lo que facilita el razonamiento sobre objetos y el entrenamiento de sondas.
- Simulacion aprendida para planificacion y aprendizaje por refuerzo: el modelo de dinamica permite evaluar trayectorias de accion sin simulador fisico.
- Prediccion en bucle abierto de largo horizonte: 1.190 fotogramas (20 s a 60 Hz) en hockey de aire y 200 fotogramas en las tareas bimanuales.
- Soporte de multiples tareas de robot: hockey de aire con dos mazos, T-Pushing bimanual, Rope Routing bimanual y Mug Grasping con un brazo.
- No dispone de generacion de texto, codigo, matematicas, vision general ni tool calling: no es un modelo de lenguaje ni un VLM.

## Casos de uso

- Planificacion de trayectorias en hockey de aire: usar el world model para simular en bucle abierto las posiciones de los mazos y evaluar candidatos de accion antes de ejecutarlos en el robot real, gracias a su prediccion de 20 s a 60 Hz.
- Entrenamiento de politicas por refuerzo en simulacion aprendida: entrenar agentes de RL dentro del world model (con las sondas de puck y mazo) y transferir la politica al robot fisico, reduciendo el coste de recoger datos reales.
- Control bimanual de T-Pushing: predecir la evolucion de la escena a partir de las posiciones objetivo de ambos brazos (4 valores de accion) para planificar empujes coordinados.
- Manipulacion de cuerdas (Rope Routing): modelar la deformacion de la cuerda con 4 slots y acciones de 8 valores (posicion y pinza de ambos brazos) para planificar rutas de enrutado.
- Agarrado de tazas (Mug Grasping): predecir el resultado de una trayectoria de agarre con un brazo (4 valores de accion) antes de ejecutarla, usando el checkpoint de 5 slots.
- Generacion de datos sinteticos de video para aumento de datos: producir rollouts de video realistas condicionados por acciones para preentrenar percepcion o politicas en tareas de robot.
- Evaluacion de modelos de mundo: servir como referencia reproducible (codigo, datos y recetas incluidos) para comparar arquitecturas object-centric en prediccion de video.

## Benchmarks y rendimiento

Prediccion en bucle abierto sobre 10 episodios de validacion por tarea (hockey: 10 fotogramas de condicionamiento y 1.190 predichos; bimanuales: 1 fotograma de condicionamiento y 200 predichos).

| Modelo | Slots | Epocas | Parametros | PSNR | SSIM | LPIPS |
|---|---|---|---|---|---|---|
| `airhockey/world/` | 4 | no disponible | 17,4 M | 26,03 | 0,956 | 0,043 |
| `tpushing/world/` | 4 | 4000 | 17,4 M | 29,05 | 0,918 | 0,080 |
| `rope/world/` | 4 | 1000 | 17,4 M | 27,42 | 0,887 | 0,069 |
| `grasp/world/` | 5 | 1000 | 17,7 M | 25,85 | 0,841 | 0,097 |

Nota del autor: los modelos de T-Pushing y Rope Routing publicados aqui se entrenaron con el termino perceptual LPIPS, por lo que sus cifras difieren de la tabla del articulo, que reporta modelos entrenados solo con error cuadratico (T-Pushing 29,71 / 0,931 / 0,098; Rope Routing 27,51 / 0,893 / 0,116). El modelo de Mug Grasping coincide con el del articulo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 17,4 M de parametros en FP32 los pesos ocupan unos 70 MB, mas las activaciones de video (por ejemplo, un lote de 12 fotogramas de 72 x 128 x 3). Cabe holgadamente en cualquier GPU consumer con 4-8 GB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el codigo selecciona `cuda` si esta disponible y `cpu` en caso contrario. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia puntual.
- Opciones de despliegue: el repositorio usa PyTorch y `fast.load.load_world_model`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un world model). El codigo incluye kernels de inferencia rapida propios.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el articulo menciona experimentos de throughput, pero no se incluyen cifras en la model card.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa:

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| SlotWorld (este) | 17,4-17,7 M | 1.190 fotogramas (airhockey), 200 (bimanual) | MIT | Pesos, codigo y datos publicos |
| World models object-centric comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: cada checkpoint esta entrenado para una unica tarea y camara (hockey de aire, T-Pushing, Rope Routing, Mug Grasping); no generaliza a otras escenas ni a otros robots sin reentrenamiento.
- No es un modelo de lenguaje ni un VLM: no genera texto, codigo ni responde preguntas; no tiene capacidades multilingues.
- Riesgo de deriva en bucle abierto: las metricas de PSNR/SSIM/LPIPS se degradan con el horizonte; los 1.190 fotogramas de hockey son el maximo evaluado y la calidad decae con el tiempo.
- Resolucion de entrada fija y baja (72 x 128 o 128 x 128 px), insuficiente para tareas que requieran detalle fino.
- Las acciones deben expresarse en el espacio exacto esperado (posiciones en metros del efector final, con el convenio de ejes documentado); un error de convencion invalida las predicciones.
- RL y planificacion requieren entrenar sondas de puck y mazo, y el cache de slots debe generarse con el mismo `last.pth` (verificado por SHA-256); cambiar el fichero obliga a reconstruir el cache.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias; los pesos incluyen estado de optimizador y scheduler, lo que anade tamano innecesario para inferencia.
- No se documentan sesgos ni evaluaciones de robustez fuera de los conjuntos de validacion de cada tarea.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SlotWorld/checkpoints
- Pagina del proyecto: https://slotworld.github.io/
- Articulo (arXiv): https://arxiv.org/abs/2612.32619
- Articulo Interactive World Simulator (arXiv): https://arxiv.org/abs/2603.08546
- Codigo: https://github.com/slotworld/slotworld
- Datos de hockey de aire: https://huggingface.co/datasets/SlotWorld/airhockey-datasets
- Pagina de Liangguang Zhou: https://stevenzhou04.github.io/
- Pagina de Charles Cheng Ji: https://charlesji.com/
- Pagina de Tianxing Zhou: https://ztx2021.github.io/
- Pagina de Lerrel Pinto: https://www.lerrelpinto.com/
- Pagina de Nicklas Hansen: https://www.nicklashansen.com/
- Pagina de Irmak Guzey: https://irmakguzey.github.io/
