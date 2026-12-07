# ranjitraut/smolvla-frozen-s0

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) disenado para controlar robots manipuladores a partir de observaciones visuales y del estado de las articulaciones. Esta ficha concreta, `ranjitraut/smolvla-frozen-s0`, es una politica entrenada con la libreria LeRobot de Hugging Face sobre el conjunto de datos `local/libero_ne`, orientada al benchmark LIBERO-NE (tareas de manipulacion de objetos en entornos de cocina simulados). El modelo consume dos imagenes de 256x256 pixeles y un vector de estado de 8 dimensiones, y produce una accion de 7 grados de libertad.

El modelo pertenece a la familia SmolVLA, presentada en el paper arXiv:2506.01844, que propone un VLA de bajo coste computacional capaz de ejecutarse en hardware de consumo. Con 450 millones de parametros, se situa muy por debajo de otros VLA como OpenVLA (7B) o RT-2, manteniendo un rendimiento competitivo en tareas de manipulacion. Es relevante para desarrolladores de robotica que necesitan desplegar politicas de control en GPUs asequibles o incluso en el borde del robot.

Esta instancia concreta es un checkpoint de investigacion (el sufijo "frozen-s0" sugiere una variante con backbone congelado), con cero descargas y sin licencia declarada. El repositorio ocupa 1,3 GB y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en transformer, familia SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea incluyen ingles y nepalí en el dataset) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada visual | 2 imagenes RGB de (3, 256, 256) |
| Entrada de estado | vector de (8,) |
| Salida de accion | vector de (7,) |
| Tipo de robot | panda |
| Libreria | LeRobot |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

SmolVLA combina un codificador visual, un modelo de lenguaje compacto y un cabezal de accion que genera comandos motores continuos. La variante "frozen-s0" apunta a un entrenamiento con componentes del backbone congelados durante el ajuste, una tecnica habitual para reducir coste computacional y evitar sobreajuste en datasets de robotica de tamano moderado. La politica procesa dos vistas de camara y el estado articular para producir acciones de 7 dimensiones (tipicamente posicion y orientacion del efector final mas apertura del gripper).

El entrenamiento se realizo sobre `local/libero_ne`, un conjunto de 1693 episodios y 273.465 frames a 10 FPS, con tareas de manipulacion como abrir cajones, colocar bolos y latas en cestas, o apilar objetos. Las instrucciones de tarea estan en ingles y nepalí, lo que sugiere una extension multilingue del benchmark LIBERO. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Control robotico de manipulacion: genera acciones de 7 grados de libertad a partir de observaciones visuales y de estado.
- Percepcion visual multi-camara: procesa simultaneamente dos imagenes de 256x256.
- Seguimiento de instrucciones en lenguaje natural: ejecuta tareas descritas en ingles y nepalí.
- Manipulacion de objetos: agarre, colocacion, apilado y apertura/cierre de contenedores.
- Operacion en entornos simulados tipo LIBERO (cocina con cajones, estufa, microondas, cestas).
- Despliegue en hardware de consumo gracias a su tamano reducido.
- No se ha documentado soporte de tool calling, agentes multi-paso ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en robotica de manipulacion: servir como baseline reproducible para comparar tecnicas de congelacion de backbone o ajuste eficiente en tareas LIBERO-NE.
- Prototipado rapido de politicas de agarre y colocacion: el modelo puede ejecutar tareas como "pick up the black bowl and place it on the plate" en simulacion antes de transferir a un robot Panda real.
- Evaluacion de robustez multilingue: al incluir instrucciones en nepalí, permite estudiar como afecta el idioma de la instruccion al exito de la politica.
- Despliegue en GPUs de consumo: con 450M de parametros, cabe en tarjetas como RTX 3060 o superiores, lo que facilita laboratorios con presupuesto limitado.
- Generacion de datos sinteticos de demostracion: usar la politica para rodar episodios en simulador y aumentar datasets de entrenamiento.
- Educacion y docencia: ejemplo practico de pipeline LeRobot completo (dataset, entrenamiento, evaluacion) para cursos de robotica e IA.
- Benchmarking de infraestructura: medir latencia y throughput de inferencia VLA en distintos hardwares sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,8 GB solo para pesos; en FP16/BF16, unos 0,9 GB.
- VRAM recomendada con overhead de activaciones y dos imagenes de entrada: 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de escritorio o portatil gaming.
- Opciones de despliegue: LeRobot (framework nativo), exportacion a ONNX o TensorRT para inferencia de baja latencia; llama.cpp y vLLM no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-frozen-s0 (este) | 450M | no disponible | VLA robotica | no disponible | Hugging Face |
| SmolVLA base (familia) | ~450M | no disponible | VLA robotica | no disponible | Hugging Face / LeRobot |
| OpenVLA | 7B | no disponible | VLA robotica | no disponible | Hugging Face |
| RT-2 | no disponible | no disponible | VLA robotica | propietaria | no publico |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Entrenado exclusivamente en el dataset `local/libero_ne` y en entorno simulado; la transferencia a robot real no esta validada.
- Cero descargas y cero likes: checkpoint de investigacion sin validacion comunitaria.
- Riesgo de sobreajuste a las tareas y objetos concretos del dataset (bolos negros, latas, cajones especificos).
- El idioma nepalí en las instrucciones puede degradar el rendimiento si el codificador de texto no fue entrenado suficientemente en ese idioma.
- No hay informacion sobre sesgos, alucinacion o robustez ante cambios de iluminacion o posicion de camara.
- No apto para produccion sin evaluacion adicional en el entorno objetivo.
- El sufijo "frozen" sugiere componentes congelados; el rendimiento puede ser inferior al de un ajuste completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ranjitraut/smolvla-frozen-s0
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Dataset de entrenamiento: https://huggingface.co/datasets/local/libero_ne
- Guia LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
