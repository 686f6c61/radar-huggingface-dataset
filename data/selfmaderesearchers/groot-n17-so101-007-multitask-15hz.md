# selfmaderesearchers/groot-n17-so101-007-multitask-15hz

## Resumen

`selfmaderesearchers/groot-n17-so101-007-multitask-15hz` es un ajuste fino de NVIDIA GR00T N1.7 (3B), un modelo de vision-lenguaje-accion (VLA) orientado a robotica, especializado en el brazo robotico SO-101. Lo publica el usuario `selfmaderesearchers` en Hugging Face y su proposito es resolver tareas manipulativas de multiples tipos (tubo de ensayo, panel solar, lidar y cubo) a una frecuencia de control de 15 Hz.

El modelo parte de los pesos de `nvidia/GR00T-N1.7-3B` y solo entrena el proyector, la cabeza de difusion de acciones y las capas de normalizacion del componente de vision-lenguaje; el modelo de lenguaje y el codificador visual permanecen congelados. La entrada visual se limita a una camara de muneca (`wrist`) y la salida es una trayectoria de 16 pasos de accion en el espacio del efector final (`eef_9d` relativo y `gripper` absoluto).

Su relevancia es acotada pero util para la comunidad de robotica open source: documenta una receta reproducible de fine-tuning de un VLA de 3B para un brazo de bajo coste (SO-101) con varios conjuntos de datos combinados y pesos de mezcla explicitos. No obstante, el repositorio no incluye evaluaciones ni resultados en robot, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en GR00T N1.7; tronco de lenguaje y vision congelados y cabeza de difusion de acciones |
| Parametros totales | 3B (heredados de GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | safetensors (libreria `gr00t`, pipeline `robotics`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7: un tronco vision-lenguaje que codifica observaciones (imagen de la camara `wrist` y estado del robot) y una cabeza de difusion que genera secuencias de acciones. En este ajuste fino, las partes entrenadas son el proyector, la cabeza de difusion de acciones y las capas de normalizacion del bloque de vision-lenguaje, mientras que el modelo de lenguaje y el codificador visual se mantienen congelados.

El entrenamiento combina cuatro conjuntos de datos locales (`testtube_train`, `solar_train`, `lidar_train` y `cube_train`) con pesos de mezcla 1.5, 1.0, 1.0 y 1.0 respectivamente; el numero de episodios y la frecuencia original de los datos figuran como desconocidos. La receta contempla 20.000 pasos con tamano de lote 48 en una sola GPU, tasa de aprendizaje 0.0001 con decaimiento coseno tras un 5 % de calentamiento y weight decay de 1e-05. La perdida de entrenamiento registrada en el paso 20.000 es 0.0155. La accion se define como 16 pasos por prediccion, con `eef_9d` (movimiento relativo del efector final: posicion y rotacion 6D) y `gripper` absoluto; el estado se usa para decodificar las acciones relativas pero queda oculto a la red (`exclude_state: true`). El tag de encarnacion es `new_embodiment`.

## Capacidades

- Generacion de trayectorias de accion para manipulacion robotica en el brazo SO-101.
- Control a 15 Hz con prediccion de 16 pasos de accion por inferencia.
- Manipulacion multitarea: tareas de tubo de ensayo, panel solar, lidar y cubo.
- Acciones en espacio de efector final con representacion 6D de rotacion (`eef_9d`) y control absoluto de pinza (`gripper`).
- Entrada visual limitada a una unica camara de muneca (`wrist`).
- Capacidad de reanudar entrenamiento gracias a que los checkpoints incluyen el estado del optimizador.
- Soporte de tool calling, agentes, razonamiento multilingue, vision general o audio: no disponible (modelo especifico de robotica).

## Casos de uso

- Recogida y colocacion de cubos en entornos de laboratorio: el modelo predice trayectorias relativas del efector final a 15 Hz, suficiente para tareas de pick-and-place de baja velocidad con el brazo SO-101.
- Montaje o manipulacion de paneles solares en banco de pruebas: el conjunto `solar_train` se incluyo en el entrenamiento, por lo que el modelo esta especializado en interacciones con ese tipo de piezas.
- Manejo de tubos de ensayo en laboratorio automatizado: el modelo combina una camara de muneca con control de pinza absoluto, adecuado para tareas de insercion y agarre fino.
- Integracion con perifericos tipo lidar en estaciones de robotica educativa: el modelo se entreno con datos etiquetados como `lidar_train`, aunque la entrada del modelo es solo la imagen de muneca.
- Base para experimentos de investigacion en aprendizaje multitarea con VLA: permite comparar mezclas de datos y pesos de tareas reutilizando los checkpoints intermedios (16000 a 20000).
- Reanudacion o continuacion de entrenamiento: los checkpoints incluyen estado del optimizador, lo que facilita afinar sobre nuevas tareas sin partir de cero.
- Evaluacion de recetas de fine-tuning de GR00T N1.7 en un brazo de bajo coste, como referencia reproducible para otros desarrolladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluacion en robot ni metricas de exito por tarea, y la unica cifra reportada es la perdida de entrenamiento (0.0155 en el paso 20.000), que no es una medida de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia general, un modelo VLA de 3B en precision completa ronda los 6-8 GB de pesos mas activaciones del codificador visual y la cabeza de difusion, pero el repositorio no publica cifras medidas.
- GPU recomendadas: no disponibles en la informacion del repositorio. El entrenamiento se realizo en una sola GPU con lote 48, lo que sugiere un acelerador profesional tipo A100/H100, aunque no se especifica el modelo.
- Encaje en GPU de consumo: no disponible. Los checkpoints incluyen estado del optimizador y ocupan 127,7 GB en total, por lo que la inferencia requerira descargar solo un checkpoint y no el repositorio completo.
- Opciones de despliegue: el modelo usa la libreria `gr00t` de NVIDIA y el tag de encarnacion `EmbodimentTag.NEW_EMBODIMENT`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la frecuencia objetivo del sistema es 15 Hz, pero no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `selfmaderesearchers/groot-n17-so101-007-multitask-15hz` | 3B | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (repo de 127,7 GB, 5 checkpoints) |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | no disponible en esta ficha | NVIDIA Open Model License | Hugging Face (modelo base) |
| Otros VLA para SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible es con el modelo base `nvidia/GR00T-N1.7-3B`, del que este ajuste hereda arquitectura y tamano; la diferencia es el especializado en tareas SO-101 y la congelacion de tronco de lenguaje y vision durante el ajuste.

## Limitaciones y advertencias

- No hay evaluacion publicada: no se sabe que checkpoint (16000-20000) funciona mejor ni si alguno se ha probado en un robot real.
- Origen de los datos desconocido: los cuatro conjuntos (`testtube_train`, `solar_train`, `lidar_train`, `cube_train`) eran carpetas locales sin correspondencia documentada con datasets publicados, lo que dificulta la reproducibilidad.
- Numero de episodios y frecuencia original de los datos figuran como desconocidos.
- Entrada visual restringida a una camara de muneca (`wrist`); no hay soporte documentado para vistas adicionales.
- El estado del robot se oculta a la red (`exclude_state: true`) y solo se usa para decodificar acciones relativas, lo que puede limitar la correccion de errores acumulados.
- Licencia NVIDIA Open Model License: conviene revisar las condiciones de uso comercial antes de desplegar en produccion.
- Repositorio de gran tamano (127,7 GB en total con estado del optimizador en los 5 checkpoints); descargar solo `checkpoint-20000` reduce el consumo de disco.
- Sin datos sobre sesgos, idiomas ni alucinacion, ya que el uso previsto es robotico y no conversacional.
- Riesgo de sobreajuste a las cuatro tareas entrenadas: no hay garantia de generalizacion a nuevas tareas o entornos.

## Enlaces

- Hugging Face: https://huggingface.co/selfmaderesearchers/groot-n17-so101-007-multitask-15hz
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
