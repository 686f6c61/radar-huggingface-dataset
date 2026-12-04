# umegan/crx5ia-red-cube-on-plate-gr00t-real

## Resumen

`umegan/crx5ia-red-cube-on-plate-gr00t-real` es un modelo de vision-lenguaje-accion (VLA) para robotica, resultado de un ajuste fino del modelo `nvidia/GR00T-N1.7-DROID` sobre 30 demostraciones reales de teleoperacion. El autor, `umegan`, lo entrena para una unica tarea: coger un cubo rojo pequeno y colocarlo sobre un plato redondo negro situado en una mesa blanca, usando un brazo FANUC CRX-5iA con pinza Robotiq 2F-85. El modelo resuelve el problema de adaptar una politica generalista de robotica a una celula robotica concreta con muy pocos datos reales.

La relevancia de este modelo es metodologica: demuestra que es posible especializar una politica VLA de proposito general (GR00T N1.7) en una tarea fisica concreta con solo 30 episodios (20.517 fotogramas a 20 Hz) y unas tres horas de entrenamiento en una unica GPU L40S, congelando el LLM y el codificador visual y ajustando unicamente el proyector y la cabeza de accion de difusion. El repositorio ocupa 20,2 GB e incluye dos checkpoints del mismo entrenamiento de 15.000 pasos.

Se trata de un artefacto de investigacion de nicho, sin descargas ni likes en el momento de la consulta, y con una evaluacion limitada a una comprobacion offline de la apertura de la pinza. No debe confundirse con un modelo de lenguaje: no genera texto libre ni responde a instrucciones generales, sino que traduce observaciones visuales y una instruccion de lenguaje fija en comandos de articulaciones a 20 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) derivada de GR00T N1.7; LLM y codificador visual congelados, proyector y cabeza de accion de difusion ajustados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de lenguaje limitada a la instruccion fija "put the red cube on the plate") |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (unica instruccion de lenguaje en ingles) |
| Licencia | NVIDIA Open Model License (etiqueta `other`) |
| Formato de pesos | safetensors (pesos y configuracion, sin estado del optimizador) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-DROID`, una politica VLA de NVIDIA, y aplica un ajuste fino selectivo: se entrenan el proyector y la cabeza de accion de difusion, mientras que el LLM y el codificador visual permanecen congelados. La accion se genera en chunks de 16 pasos y se ejecuta a 20 Hz. La entrada consta de dos camaras (`wrist`, montada en la pinza, y `left`, junto al robot), ambas a 256x256, con el fotograma 4:3 completo comprimido y rotadas 180 grados, mas el estado del robot y la instruccion de lenguaje. La salida incluye las articulaciones J1..J6 del brazo en radianes (acciones relativas al estado) y el estado de la pinza (1 abierta, 0,5 cerrada sobre un objeto, 0 cerrada en vacio).

El entrenamiento uso 30 demostraciones teleoperadas (20.517 fotogramas a 20 Hz) durante 15.000 pasos con batch global de 32, en una sola GPU L40S y un tiempo de 3 h 10 min, con Isaac-GR00T en el commit `23ace64` y el pipeline `urdf2vla`. Se publican dos checkpoints del mismo run: `checkpoint-10000` (perdida de entrenamiento final aproximada de 0,025) y `checkpoint-15000` (perdida aproximada de 0,017). No se menciona uso de RLHF ni DPO; el ajuste es puramente de imitacion supervisada.

## Capacidades

- Ejecucion de una unica tarea de manipulacion robotica: coger un cubo rojo y depositarlo sobre un plato negro redondo.
- Percepcion visual multimodal a partir de dos camaras de 256x256 con orientacion rotada 180 grados.
- Generacion de acciones de articulaciones (J1..J6 en radianes) y control de pinza a 20 Hz en chunks de 16 pasos.
- Condicionamiento por instruccion de lenguaje fija en ingles ("put the red cube on the plate").
- Etiqueta de embodiment `new_embodiment`, lo que permite reutilizar el modelo con una definicion de cuerpo distinta a la original de GR00T.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision general, audio: no disponibles (solo vision como entrada de politica).

## Casos de uso

- Investigacion en ajuste fino de politicas VLA: sirve como referencia reproducible para especializar GR00T N1.7 en una celula robotica concreta con pocos datos (30 demos) y una sola GPU, documentando pasos, batch y perdidas.
- Benchmark de pipelines de conversion URDF a politica VLA: el modelo se genero con `urdf2vla` e Isaac-GR00T, por lo que es util para validar ese flujo sobre un brazo FANUC CRX-5iA con pinza Robotiq 2F-85.
- Pruebas de pick-and-place en laboratorio: permite montar una demo de recogida y deposito de objetos sobre una mesa blanca con camaras de bajo coste (256x256), siempre con limites de velocidad y parada de emergencia.
- Estudio de generalizacion con pocos datos: al entrenarse con 30 episodios de una sola tarea y configuracion, es un caso de analisis de sobreajuste y de sensibilidad a cambios de iluminacion, posicion de camara u objeto.
- Docencia en robotica de manipulacion: sirve para ilustrar el ciclo completo teleoperacion, entrenamiento de imitacion, evaluacion offline y despliegue en un brazo colaborativo.
- Comparacion de checkpoints intermedios: los dos checkpoints (10.000 y 15.000 pasos) permiten estudiar el efecto del numero de pasos sobre la perdida y sobre el comportamiento offline de apertura de pinza.
- Integracion en entornos de simulacion o gemelos digitales: el formato safetensors con configuracion permite cargarlo en pipelines de evaluacion antes de pasarlo al robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion reportada es una comprobacion offline:

| Prueba | Condicion | Resultado |
|---|---|---|
| Apertura de pinza en chunk de 16 pasos | 5 episodios vistos en entrenamiento, consulta 4 pasos antes de que el demostrador abra la pinza | 10/10 en ambos checkpoints |
| Apertura de pinza en chunk de 16 pasos | 5 episodios vistos en entrenamiento, consulta 10 pasos antes de que el demostrador abra la pinza | 10/10 en ambos checkpoints |
| Tasa de exito en robot real | No evaluada | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 20,2 GB en safetensors, por lo que se requiere al menos una GPU con memoria suficiente para cargar los pesos completos (orientativamente 24 GB o mas, sin confirmacion del autor).
- GPU de entrenamiento utilizada: una NVIDIA L40S (3 h 10 min para 15.000 pasos).
- GPU recomendadas: L40S, A100 o H100 para inferencia y reentrenamiento; no se confirma compatibilidad con GPUs de consumo.
- Cabe en GPU de consumo: no disponible; el tamano del repositorio (20,2 GB) sugiere que una RTX 4090 de 24 GB podria ser justa y no esta verificada por el autor.
- Opciones de despliegue: Isaac-GR00T en el commit `23ace64` y el pipeline `urdf2vla`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica VLA).
- Latencia y throughput: no disponibles; la politica opera a 20 Hz con chunks de 16 pasos, pero no se publican mediciones de latencia en el robot.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `umegan/crx5ia-red-cube-on-plate-gr00t-real` | VLA ajustado para una tarea | no disponible | no disponible | NVIDIA Open Model License | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-DROID` | VLA generalista base | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (modelo base) |
| Otras politicas VLA de proposito general (p. ej. familias tipo RT-2, OpenVLA) | VLA generalista | no disponible en esta ficha | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado para una unica tarea, una unica configuracion de mesa y una unica celula robotica; no se espera generalizacion a otros objetos, posiciones o entornos.
- No se ha evaluado la tasa de exito en el robot real; la unica validacion es offline (apertura de pinza en 5 episodios vistos en entrenamiento), lo que no equivale a exito en produccion.
- Riesgo de sobreajuste a las condiciones exactas de las 30 demostraciones (iluminacion, posicion de camaras, objeto y plato concretos).
- No hay datos sobre sesgos, alucinacion o comportamiento ante instrucciones fuera de la tarea; la instruccion de lenguaje es fija.
- Requiere operar con limites de velocidad y parada de emergencia, segun advierte el propio autor.
- Licencia NVIDIA Open Model License: es un modelo derivado de `nvidia/GR00T-N1.7-DROID`; deben revisarse las condiciones de uso comercial y de redistribucion de dicha licencia antes de un despliegue productivo.
- No se publican variantes cuantizadas ni formatos alternativos, lo que limita el despliegue en hardware con poca memoria.
- El repositorio incluye solo pesos y configuracion, sin estado del optimizador, por lo que no es directamente reanudable para continuar el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umegan/crx5ia-red-cube-on-plate-gr00t-real
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-DROID
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Isaac-GR00T (commit `23ace64`): no disponible como enlace directo en la informacion proporcionada
- Pipeline `urdf2vla`: no disponible como enlace directo en la informacion proporcionada
