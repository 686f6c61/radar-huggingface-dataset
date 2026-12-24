# tu-rbo/robosuite-gdrnpp-models

## Resumen

`tu-rbo/robosuite-gdrnpp-models` es un paquete de modelos de percepción para robótica desarrollado por el usuario tu-rbo, orientado a la estimación de pose 6D y detección de objetos en el simulador robosuite. No es un modelo de lenguaje, sino un conjunto de pesos entrenados sobre el framework GDRNPP (Geometric-guided Object Pose Estimator) que combina un detector YOLOX-M —entrenado para los 28 objetos de robosuite— con una red GDRN con backbone ConvNeXt-B por cada uno de los 12 objetos de las tareas soportadas.

Su relevancia radica en que permite a una política robótica observar poses estimadas de objetos a partir de imágenes RGB-D en lugar de leerlas directamente del estado de la simulación, lo que facilita el entrenamiento con percepción realista (sim-to-real). La versión v2 mejora únicamente el detector: sobre 467 vistas visibles de las tareas Lift, Stack, PickPlace, Door, ToolHang y TwoArmHandover, pasa de detectar el 58 % (v1) al 94 % (v2). El repositorio ocupa 5,1 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLOX-M (detección de objetos) + red GDRN con backbone ConvNeXt-B (estimación de pose 6D, refinamiento con profundidad vía alineación + ICP) |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos PyTorch sin cuantizar |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos PyTorch (checkpoints) + mallas OBJ + `manifest.json` con tamaños y sha256 |

## Arquitectura y entrenamiento

El pipeline tiene dos etapas. Primero, un detector **YOLOX-M** entrenado para los 28 objetos de robosuite; en v2 se entrenó con 119.000 imágenes sintéticas compuestas por 50.000 renders path-traced en Blender (4-8 objetos por escena, cámaras aleatorias sobre una mesa), las mismas 2.000 escenas renderizadas en MuJoCo con los modelos y texturas propios de robosuite, y 19.000 fotogramas de políticas guionizadas ejecutando las 11 tareas de robosuite (cámaras agentview, wrist y aleatorias). Segundo, una red **GDRN** con backbone ConvNeXt-B por objeto para los 12 objetos de las tareas cubiertas, heredada de v1 y entrenada únicamente sobre los 50.000 renders de Blender. Con mapa de profundidad, el estimador refina cada pose mediante alineación de profundidad e ICP.

Los modelos se entrenaron exclusivamente sobre renders sintéticos y no se han probado en imágenes reales. Todo el material se empaqueta en formato BOP de GDRNPP, incluyendo la cámara y los modelos de entrada, y cada red GDRN se acompaña del tamaño y el checksum de malla con los que fue entrenada (el estimador rechaza un tamaño distinto y avisa si la malla cambia).

## Capacidades

- Detección de objetos de robosuite (28 objetos) mediante YOLOX-M sobre imágenes RGB.
- Estimación de pose 6D por objeto (12 objetos: `cube_red`, `cube_green`, `bread`, `can`, `cereal`, `milk`, `door_handle`, `door_panel`, `hook_frame`, `ratcheting_wrench`, `tool_stand`, `hammer`) con red GDRN.
- Refinamiento de pose usando mapa de profundidad (alineación de profundidad e ICP).
- Soporte de datos de entrenamiento/validación en formato BOP con cámara calibrada.
- No soporta generación de texto, tool calling, agentes, capacidades multilingües ni visión general; su alcance es estrictamente percepción de pose en robosuite.

## Casos de uso

- **Entrenamiento de políticas de manipulación en robosuite**: usar las poses estimadas como observación en lugar del estado simulado para reducir la brecha sim-to-real en tareas como Lift, Stack o PickPlace.
- **Percepción con cámara RGB-D en simulación**: integrar las imágenes de las cámaras agentview y wrist para estimar la pose de los objetos manipulados en cada fotograma.
- **Benchmarking de pipelines de pose 6D**: comparar el detector YOLOX-M v2 (94 % de recuperación en 467 vistas) frente a otras variantes en las tareas de robosuite.
- **Selección de objetos para políticas de pick-and-place**: combinar la detección con la pose estimada para localizar `bread`, `can`, `cereal` o `milk` en tareas PickPlace y sus variantes por objeto.
- **Manipulación articulada (puertas)**: usar la red GDRN de `door_handle` y `door_panel` para estimar la pose del pomo y del panel en la tarea Door.
- **Montaje y colgado de herramientas**: emplear las redes de `hook_frame`, `ratcheting_wrench` y `tool_stand` en ToolHang y la de `hammer` en TwoArmHandover.
- **Descarga selectiva por tarea**: usar `manifest.json` y `--include` para descargar únicamente los pesos de un objeto (0,5 GB por objeto, 1,8 GB para PickPlace) en lugar del paquete completo de 5,1 GB.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Metrica | v2 | v1 |
|---|---|---|
| Detección en 467 vistas visibles (Lift, Stack, PickPlace, Door, ToolHang, TwoArmHandover) | 94 % | 58 % |
| Detección de cubos | Todas las vistas | 6-14 % |
| Pose (con cajas ground-truth) | Igual que v1 | — |
| Error de pose (objetos claramente visibles) | 0,5-2,5 mm y 1-3 grados | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) al tratarse de un modelo de visión robótica, no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; se trata de YOLOX-M más redes ConvNeXt-B individuales, con pesos PyTorch en FP32 (5,1 GB el repositorio completo, aunque solo se cargan los pesos de la tarea en uso).
- GPU recomendadas: no disponibles; en general el tamaño del modelo (menor que un LLM) permite inferencia en GPU de consumo, pero no se especifica.
- Opciones de despliegue: código y configuración de GDRNPP (https://github.com/shanice-l/gdrnpp_bop2022); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (estimadores de pose 6D específicos de robosuite).

## Limitaciones y advertencias

- Entrenado solo con renders sintéticos; no ha sido probado en imágenes reales.
- Los modelos solo conocen los tamaños de objeto con los que se entrenaron (por ejemplo, cubo de 40 mm en Lift, mango de martillo de 20 cm); hay que fijar los tamaños aleatorios de robosuite a esos valores.
- Los errores crecen cuando el gripper tapa un objeto (el `door_handle`, decenas de mm), la `ratcheting_wrench` presenta desviaciones de 4-11 grados, la caja de cereal puede salir invertida (aspecto idéntico por delante y por detrás) y la orientación del `hammer` suele estar desviada ~180 grados.
- Requiere el código y la configuración de GDRNPP, además de las mallas y tamaños incluidos, para funcionar.
- La licencia Apache-2.0 cubre los pesos; GDRNPP (Apache-2.0), YOLOX (Apache-2.0) y las mallas de robosuite (MIT) tienen sus propias licencias y atribuciones.
- Riesgo de falsos positivos/negativos en detección en escenas con oclusiones severas o fuera de distribución.
- Sin idiomas ni capacidades de lenguaje: no es adecuado para tareas de texto.

## Enlaces

- Hugging Face: https://huggingface.co/tu-rbo/robosuite-gdrnpp-models
- GDRNPP (código): https://github.com/shanice-l/gdrnpp_bop2022
- robosuite: https://robosuite.ai
