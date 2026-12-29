# xzpAM/MoTac-VLA

## Resumen

MoTac-VLA es una familia de politicas de tipo vision-language-action (VLA) especializadas en tareas de manipulacion robotica con contacto fisico rico, desarrollada por el autor xzpAM y derivada mediante fine-tuning del modelo base H-EmbodVis/TurboVLA. El modelo combina imagenes de cabeza y muneca, una instruccion de tarea, mediciones de articulaciones y dos sensores en las yemas de los dedos para predecir acciones de control.

Cada politica tiene aproximadamente 216 millones de parametros y se publican cinco checkpoints independientes, uno por tarea (Insert Hole, Insert Tube, Lift Bottle, Lift Can y Pull-out Key), entrenados sobre el dataset UniVTAC. La innovacion principal es el emparejamiento de cambios tactiles con desplazamientos articulares medidos: cuatro caracteristicas de accion decodificadas atienden al contacto actual y a siete transiciones recientes, y una puerta actualiza cada caracteristica antes de predecir el objetivo conjunto.

Es relevante ahora porque aborda la integracion de senales tactiles en arquitecturas VLA, un area poco explorada frente a los enfoques puramente visuales, y porque publica checkpoints de ablacion que permiten analizar la contribucion real de la entrada tactil. Su alcance es de investigacion en simulacion, sin afirmaciones de despliegue fisico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action con backbone de vision DINOv3 y atencion sobre contacto tactil y transiciones articulares |
| Parametros totales | Aproximadamente 216 millones por politica (cinco politicas independientes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se publica en estado de precision completa; cada checkpoint pesa unos 823 MiB) |
| Idiomas soportados | Ingles (instrucciones de tarea) |
| Licencia | "other", con licencia DINOv3 heredada del backbone y terminos Apache 2.0 incluidos |
| Formato de pesos | State dictionary de PyTorch (archivo `best.pt`, carga estricta con `weights_only=True`) |

## Arquitectura y entrenamiento

El modelo se construye sobre TurboVLA como base y emplea DINOv3 como backbone de vision, junto con BERT en la parte de lenguaje. La entrada combina dos vistas de camara (cabeza y muneca), una instruccion textual, mediciones de siete articulaciones del brazo y una posicion de dedo, ademas de dos sensores en las yemas que aportan profundidad y observaciones de marcadores. Sobre estas entradas, el cabezal de accion decodifica cuatro caracteristicas que asisten mediante atencion al contacto tactil actual y a siete transiciones recientes de contacto y desplazamiento articular; una compuerta actualiza cada caracteristica y despues se predice el objetivo conjunto. El controlador ejecuta la primera de las cuatro acciones predichas y vuelve a observar la escena.

El entrenamiento consiste en fine-tuning por tarea sobre el dataset UniVTAC, con 80 demostraciones de entrenamiento y 20 reservadas para evaluacion en cada tarea. Se publican ademas tres checkpoints de control de ablacion que modifican la entrada de sensores o el decodificador. Los checkpoints publicados se seleccionaron como el mejor resultado observado por tarea a lo largo de evaluaciones cerradas historicas.

## Capacidades

- Prediccion de acciones de manipulacion en tareas de insercion y levantamiento con contacto fisico.
- Fusion de senales tactiles (profundidad y marcadores en yemas) con desplazamientos articulares medidos.
- Procesamiento de instrucciones de tarea en lenguaje natural junto con observaciones visuales de dos camaras.
- Decodificacion de cuatro acciones consecutivas por paso de observacion, con ejecucion de la primera.
- Politicas especializadas por tarea: Insert Hole, Insert Tube, Lift Bottle, Lift Can y Pull-out Key.
- Checkpoints de ablacion para analizar la contribucion de la entrada tactil y del decodificador.
- Sin soporte documentado de tool calling, agentes multi-paso, generacion de texto libre ni capacidades multilingues.

## Casos de uso

- Insercion de precision en simulacion (Insert Hole, Insert Tube): la politica usa el tacto para alinear la pieza y detectar el encaje, con 100/100 y 81/100 de exito respectivamente sobre 100 episodios nativos.
- Manipulacion de objetos cotidianos (Lift Bottle, Lift Can): el modelo ajusta la presion y la trayectoria combinando vision y contacto, con 99/100 y 94/100 de exito.
- Extraccion de objetos encajados (Pull-out Key): la politica aprende a aplicar fuerza sostenida hasta liberar la pieza, con 100/100 de exito.
- Investigacion en politica de contacto: los checkpoints de ablacion permiten comparar el rendimiento con y sin entrada tactil, lo que sirve para validar hipotesis sobre la importancia del feedback sensorial.
- Generacion de datos sinteticos de entrenamiento: las politicas pueden actuar como expertas en simulador para producir demostraciones adicionales en UniVTAC.
- Evaluacion de controladores hibriles: el modelo ejecuta la primera de cuatro acciones predichas, un esquema util para medir el compromiso entre horizonte de prediccion y reactividad.
- Linea base para comparativas de VLA tactil: con 216 millones de parametros por politica, es un punto de referencia manejable para nuevos metodos de fusion tactil.

## Benchmarks y rendimiento

| Tarea | Exito nativo | Limite de acciones |
|---|---:|---:|
| Insert Hole | 100 / 100 | 600 |
| Insert Tube | 81 / 100 | 600 |
| Lift Bottle | 99 / 100 | 1.000 |
| Lift Can | 94 / 100 | 600 |
| Pull-out Key | 100 / 100 | 600 |
| Media | 94,8 % | - |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores provienen de evaluaciones cerradas por tarea en simulacion sobre los checkpoints seleccionados; el autor advierte que estas cifras pueden ser optimistas en escenas nuevas y no corresponden a un unico checkpoint multitarea.

## Requisitos de hardware

- Cada checkpoint pesa unos 823 MiB en precision completa; los cinco juntos ocupan 4,31 GB.
- Una politica individual cabe en una GPU consumer de 4-8 GB de VRAM en precision completa; el conjunto completo requiere mas espacio si se cargan todas simultaneamente.
- No se especifican GPU recomendadas ni requisitos minimos en la documentacion disponible.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.
- La arquitectura del modelo y las escalas de accion especificas por tarea son necesarias para la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoTac-VLA | ~216 M por politica | No disponible | 94,8 % medio en cinco tareas de UniVTAC | Other (DINOv3 + Apache 2.0) | Hugging Face |
| TurboVLA (modelo base) | No disponible | No disponible | No disponible en la informacion | No disponible | Hugging Face (H-EmbodVis/TurboVLA) |
| Otros VLA de manipulacion | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion disponible modelos comparables con datos de rendimiento publicados que permitan una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Los modelos estan evaluados unicamente en simulacion; no se afirma despliegue real ni seguridad fisica.
- El rendimiento depende del simulador, la codificacion de camaras, la inicializacion y los limites de control.
- La cifra del 94,8 % corresponde a los mejores checkpoints observados por tarea seleccionados tras evaluaciones historicas, por lo que puede ser optimista en escenas nuevas.
- No existe un checkpoint multitarea: cada politica resuelve una sola tarea, lo que impide usarlas de forma generica.
- Las tasas de exito no demuestran deteccion de deslizamiento fisico ni recuperacion de fallos.
- La licencia es "other" con terminos DINOv3; es necesario revisar `DINOv3_LICENSE.md` y las condiciones Apache 2.0 antes de cualquier uso, especialmente comercial.
- El idioma de las instrucciones es unicamente ingles.
- Los checkpoints de control de ablacion usan entradas de sensores o decodificadores distintos y requieren lectura previa de su documentacion antes de cargarlos.
- No se documentan cuantizaciones ni herramientas de despliegue optimizadas, lo que limita el uso en produccion de baja latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xzpAM/MoTac-VLA
- Repositorio del proyecto: https://github.com/xzpAM/MoTac-VLA
- Modelo base TurboVLA: https://huggingface.co/H-EmbodVis/TurboVLA
- Dataset UniVTAC: https://huggingface.co/datasets/byml/UniVTAC
- BERT: https://huggingface.co/google-bert/bert-base-uncased
- Licencia DINOv3: https://huggingface.co/xzpAM/MoTac-VLA/blob/main/DINOv3_LICENSE.md
- Checkpoints de control: https://huggingface.co/xzpAM/MoTac-VLA/tree/main/controls
- Descripcion de controles: https://huggingface.co/xzpAM/MoTac-VLA/blob/main/controls/README.md
- Manifiesto SHA-256: https://huggingface.co/xzpAM/MoTac-VLA/blob/main/weights.json
