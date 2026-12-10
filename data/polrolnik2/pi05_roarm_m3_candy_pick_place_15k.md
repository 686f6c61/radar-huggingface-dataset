# polrolnik2/pi05_roarm_m3_candy_pick_place_15k

## Resumen

pi05_roarm_m3_candy_pick_place_15k es un modelo de vision-lenguaje-accion (VLA) obtenido por ajuste fino del checkpoint base `lerobot/pi05_base` sobre el conjunto de datos `rtrtwrw/roarm_m3_candy_pick_place`. Lo publica el usuario polrolnik2 en Hugging Face y su proposito es controlar un brazo robotico RoArm-M3 en una tarea concreta de recogida y colocacion de caramelos (pick and place), traduciendo observaciones visuales y de estado articular en comandos de accion de 6 dimensiones.

El modelo no es un LLM de proposito general: es una politica robotica entrenada con LeRobot 0.6.2 que hereda la arquitectura pi0.5 (Policy Improvement 0.5) de Physical Intelligence, un diseno VLA que combina un codificador visual, un backbone de lenguaje preentrenado y un decodificador de acciones por flujo. Con 4.143.404.816 parametros en formato bfloat16 y un repositorio de 9,4 GB, su relevancia es practica: demuestra el flujo completo de ajuste fino de un VLA fundacional a un robot de bajo coste y a una tarea de manipulacion especifica.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card. No hay datos publicados sobre composicion del dataset de entrenamiento, numero de episodios, tasas de exito ni benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action pi0.5 (LeRobot), politica con backbone VLM y decodificador de acciones |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; el modelo consume observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el autor no documenta variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | no disponible (las instrucciones de tarea no se documentan como entradas de texto en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Dataset de entrenamiento | `rtrtwrw/roarm_m3_candy_pick_place` |
| Checkpoint base | `lerobot/pi05_base` |
| Pasos de entrenamiento | 30.000 |
| Checkpoint publicado | `015000` |
| Batch efectivo | 64 (4 por GPU x 4 GPU x 4 acumulacion) |
| Precision de la politica | bfloat16 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.2 |
| Entradas visuales | 3 camaras RGB a 224x224 (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) |
| Entrada de estado | `observation.state`, vector de 32 dimensiones |
| Salida de accion | `action`, vector de 6 dimensiones |
| Tamano del repositorio | 9,4 GB |
| Descargas / likes | 6 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 implementada en LeRobot: una politica VLA que procesa tres flujos de imagen RGB de 224x224 junto con un vector de estado de 32 dimensiones y produce una accion continua de 6 dimensiones, tipica de un brazo de 6 grados de libertad mas pinza. El ajuste fino parte de `lerobot/pi05_base`, el checkpoint fundacional publicado por el equipo de LeRobot, y se ha realizado con 30.000 pasos, batch efectivo de 64 y precision bfloat16 sobre 4 GPU, con semilla 1000. El checkpoint publicado corresponde al paso 15.000, no al final del entrenamiento.

La model card no detalla la composicion del dataset (numero de episodios, horas de teleoperacion, variedad de posiciones de caramelos), ni si hubo etapas de RLHF, DPO o aprendizaje por imitacion con objetivos auxiliares. Tampoco documenta innovaciones adicionales mas alla de las propias de pi0.5. Un detalle operativo critico es el mapa de renombrado de camaras: el dataset original usa `observation.images.front` y `observation.images.wrist`, y el entrenamiento los remapeo a `observation.images.base_0_rgb` y `observation.images.left_wrist_0_rgb`; la inferencia debe aplicar el mismo mapa o las entradas no coincidiran con las esperadas por el modelo.

## Capacidades

- Manipulacion robotica pick and place: genera trayectorias de 6 dimensiones para recoger y colocar objetos (caramelos) sobre un brazo RoArm-M3.
- Fusion multimodal: combina tres vistas RGB (camara base y dos munecas) con el estado articular de 32 dimensiones en cada paso de control.
- Control reactivo a partir de imagenes: la accion se condiciona al estado visual actual, lo que permite corregir desviaciones durante la ejecucion.
- Integracion nativa con LeRobot: se carga mediante `get_policy_class("pi05").from_pretrained(...)` y se ejecuta con el bucle de inferencia de la libreria.
- Inferencia en bfloat16 sobre GPU, compatible con el pipeline de entrenamiento y evaluacion de LeRobot.
- No se documentan capacidades de tool calling, razonamiento multi-paso simbolico, dialogo multilingue, vision general de imagenes ni audio; no es un modelo de proposito general.

## Casos de uso

- Recogida y colocacion de caramelos en un banco de pruebas: es el caso para el que fue entrenado; se usa cargando la politica en LeRobot y alimentandola con las tres camaras y el estado del RoArm-M3 para ejecutar la tarea de forma autonoma.
- Prototipado de flujos VLA de extremo a extremo: sirve como referencia reproducible de como pasar de un dataset de teleoperacion a una politica desplegable con LeRobot 0.6.2, incluyendo el remapeo de claves de camara.
- Base para ajuste fino en tareas de pick and place similares: al partir de `pi05_base` y estar entrenado en una tarea de manipulacion de objetos pequenos, es un punto de partida razonable para reentrenar con un dataset propio del mismo robot.
- Evaluacion comparativa de politicas en robotica de bajo coste: permite medir el comportamiento de un VLA fundacional ajustado frente a politicas mas simples (ACT, Diffusion Policy) en el mismo hardware y tarea.
- Docencia y laboratorios de robotica: el modelo y el dataset asociado permiten montar practicas de aprendizaje por imitacion con un brazo asequible y camaras estandar.
- Pruebas de integracion de pipelines de inferencia robotica: util para validar latencias, sincronizacion de camaras y gestion de estado en un bucle de control real antes de escalar a tareas mas complejas.
- Generacion de datos sinteticos de evaluacion: ejecutar la politica en simulacion o en el banco fisico para recolectar trayectorias y analizar modos de fallo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, errores de posicion, ni comparaciones con otras politicas sobre el dataset `rtrtwrw/roarm_m3_candy_pick_place`.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,3 GB solo para pesos (4.143.404.816 parametros x 2 bytes), mas overhead de activaciones y buffers de imagen; en la practica se recomienda reservar 12-16 GB.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento y evaluacion por lotes; para inferencia de un solo episodio, RTX 4090 (24 GB) o RTX A6000 son suficientes.
- Cabe en GPU de consumo: si en terminos de memoria, en tarjetas con 16 GB o mas (RTX 4080/4090, RTX 3090, RTX A4000 16 GB). No se documentan variantes cuantizadas, por lo que no se puede confirmar su viabilidad en GPUs de 8 GB.
- Opciones de despliegue: LeRobot con PyTorch es la via documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a una politica de acciones.
- Latencia y throughput: no disponibles. El modelo requiere tres imagenes de 224x224 por paso de control, lo que condiciona la frecuencia de inferencia; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_roarm_m3_candy_pick_place_15k | 4,14 B | VLA pi0.5 ajustado | 3 imagenes 224x224 + estado 32 | Apache 2.0 | Hugging Face, 6 descargas |
| lerobot/pi05_base | no disponible en la informacion | VLA pi0.5 fundacional | no disponible | no disponible en la informacion | Hugging Face |
| Politicas clasicas de imitacion (ACT, Diffusion Policy) | orden de 10-100 M | Politica visomotora | imagenes + estado | habitualmente MIT/Apache | LeRobot |

La comparacion cuantitativa con alternativas no esta disponible: no hay benchmarks publicados para este checkpoint ni datos de rendimiento de `pi05_base` en la informacion proporcionada. Las politicas clasicas de LeRobot se incluyen solo como referencia de categoria y sus cifras concretas no se han verificado aqui.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta ajustado para una unica tarea (recoger y colocar caramelos) en un unico robot (RoArm-M3); no se espera generalizacion a otros objetos, posiciones o brazos sin reentrenamiento.
- Dependencia del mapa de renombrado de camaras: si en inferencia no se aplica el mapa `front` -> `base_0_rgb` y `wrist` -> `left_wrist_0_rgb`, las entradas no coincidiran con las del entrenamiento y el comportamiento sera incorrecto.
- Checkpoint intermedio: se publica el paso 15.000 de un entrenamiento de 30.000, por lo que no representa el estado final del ajuste fino.
- Sin datos de evaluacion: no hay tasas de exito ni analisis de fallos, de modo que el rendimiento real en el banco fisico es desconocido.
- Riesgo de sobreajuste al entorno de recogida de datos: iluminacion, fondo, posicion de camaras y estado inicial del brazo deben reproducir las condiciones del dataset.
- Sesgos y alucinacion: no hay informacion sobre sesgos; en el contexto VLA, el riesgo equivalente es la generacion de acciones no validas o inseguras ante entradas fuera de distribucion.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y el despliegue en un robot real exige limites de seguridad externos (paradas de emergencia, limites articulares).
- Idiomas e instrucciones: no se documenta si el modelo acepta instrucciones en lenguaje natural; la politica parece condicionarse solo por observaciones, no por texto.
- Repositorio de gran tamano (9,4 GB) y muy pocas descargas (6): no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/polrolnik2/pi05_roarm_m3_candy_pick_place_15k
- Dataset de entrenamiento: https://huggingface.co/datasets/rtrtwrw/roarm_m3_candy_pick_place
- Checkpoint base: https://huggingface.co/lerobot/pi05_base
- LeRobot (libreria y repositorio): https://github.com/huggingface/lerobot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot
