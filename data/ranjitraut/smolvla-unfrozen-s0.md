# ranjitraut/smolvla-unfrozen-s0

## Resumen

SmolVLA es un modelo vision-language-action (VLA) compacto desarrollado por Hugging Face, disenado para controlar robots manipuladores a partir de instrucciones en lenguaje natural y observaciones visuales. Este repositorio concreto (`ranjitraut/smolvla-unfrozen-s0`) contiene una politica entrenada y publicada mediante la libreria LeRobot, apuntada al paper arXiv:2506.01844, con 450 millones de parametros y un tamano de repositorio de 2,1 GB.

El modelo resuelve el problema de mapear instrucciones de tarea (por ejemplo, "coge el cuenco negro y ponlo en el plato") y dos flujos de imagen de 256x256 junto con un vector de estado de 8 dimensiones a un vector de accion de 7 dimensiones, tipico de un brazo robotico tipo Panda. Su interes radica en que demuestra que un VLA de escala reducida puede ejecutarse en hardware de consumo, lo que facilita el prototipado en robotica sin infraestructura de gran escala.

Esta instancia particular parece ser un ajuste fino sobre el dataset `local/libero_ne` (1693 episodios, 273.465 frames a 10 FPS), con tareas del benchmark LIBERO. El sufijo "unfrozen-s0" sugiere una configuracion de entrenamiento con capas descongeladas, aunque la model card no lo documenta explicitamente. La licencia y los idiomas no estan declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer, implementada en LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las tareas del dataset incluyen textos en ingles y nepalí) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action que combina un codificador visual y de lenguaje con un cabezal de politica que emite acciones continuas. Segun el paper referenciado (arXiv:2506.01844), el diseno busca reducir el coste computacional manteniendo un rendimiento competitivo frente a VLAs de mayor tamano, y esta pensado para desplegarse en hardware de consumo. La politica consume dos imagenes de 256x256 (`observation.images.image` y `observation.images.image2`) y un vector de estado de 8 dimensiones (`observation.state`), y produce un vector de accion de 7 dimensiones.

El entrenamiento de esta instancia se realizo sobre el dataset `local/libero_ne`, con 1693 episodios y 273.465 frames a 10 FPS, cubriendo tareas del benchmark LIBERO (apertura de cajones, colocacion de objetos en cestas, manipulacion de cuencos y tazas, etc.). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de las tareas listadas, ni si se aplicaron tecnicas de RLHF o DPO. El nombre "unfrozen-s0" apunta a una estrategia de ajuste con parametros descongelados, pero no hay detalle tecnico al respecto.

## Capacidades

- Generacion de acciones roboticas continuas (vector de 7 dimensiones) a partir de instrucciones en lenguaje natural.
- Percepcion visual multimodal mediante dos camaras de entrada (256x256).
- Integracion de estado propioceptivo del robot (8 dimensiones).
- Ejecucion de tareas de manipulacion del benchmark LIBERO: apertura y cierre de cajones, colocacion de objetos en cestas, apilamiento de cuencos, manipulacion de tazas y botellas, encendido de fogones.
- Soporte de instrucciones en ingles y nepalí (segun las tareas del dataset).
- Compatible con el ecosistema LeRobot para entrenamiento, evaluacion y despliegue.
- No se documentan capacidades de tool calling, razonamiento multi-paso generico ni thinking mode; el modelo es una politica de accion, no un LLM conversacional.

## Casos de uso

- Investigacion en robotica de manipulacion: reproduccion de experimentos del benchmark LIBERO con un VLA ligero, util para comparar estrategias de ajuste (como el "unfrozen" del nombre) sin requerir GPUs de datacenter.
- Prototipado rapido en laboratorio: entrenar y desplegar politicas en un brazo Franka Panda con dos camaras y estado de 8 dimensiones usando LeRobot como framework unificado.
- Educacion y docencia: ejemplo accesible de pipeline completo VLA (dataset, entrenamiento, evaluacion) para cursos de robotica y aprendizaje por imitacion.
- Evaluacion de generalizacion: probar como un modelo de 450M parametros se comporta en tareas de colocacion de objetos (cuencos, tazas, botellas) y comparar con VLAs mas grandes.
- Despliegue en hardware de consumo: inferencia en GPUs de gama media gracias al tamano reducido del modelo y al formato safetensors.
- Benchmarking de politicas: servir como baseline en comparativas de rendimiento sobre LIBERO y sobre variantes multilingues (ingles/nepalí).
- Automatizacion de tareas de pick-and-place en entornos controlados de laboratorio con objetos cotidianos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450M parametros, en fp32 el modelo ocupa aproximadamente 1,8 GB, y en fp16/bf16 alrededor de 0,9 GB, a lo que hay que sumar el coste de los codificadores visuales y del runtime de LeRobot.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una RTX 4090, RTX 3090 o A100 son suficientes, y probablemente tambien GPUs de gama media como RTX 3060/4060.
- Cabe en GPU de consumo: si, segun el paper el modelo esta disenado para hardware de consumo.
- Opciones de despliegue: LeRobot (libreria nativa); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una politica de accion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-unfrozen-s0 (este) | 450M | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |
| SmolVLA base (Hugging Face) | ~450M | no disponible | competitivo segun paper 2506.01844 | no disponible | Hugging Face |
| OpenVLA | ~7B | no disponible | referencia en VLAs open source | no disponible | Hugging Face |
| RT-2 / RT-X (Google DeepMind) | no disponible | no disponible | referencia cerrada | no disponible | no publico |

Los datos de comparacion detallados (parametros, contexto y rendimiento de alternativas) no estan disponibles en la informacion proporcionada; la tabla recoge solo lo verificable.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide confirmar si el uso comercial esta permitido.
- No se declaran idiomas soportados oficialmente; las tareas del dataset mezclan ingles y nepalí, lo que puede limitar la generalizacion a otros idiomas.
- El modelo esta entrenado para un robot concreto (tipo `panda`) con dos camaras y estado de 8 dimensiones; no es portable directamente a otras morfologias sin reentrenamiento.
- Al ser una politica de accion, no es un LLM conversacional: no soporta tool calling, agentes genericos ni razonamiento multi-paso fuera del dominio robotico.
- Riesgo de sobreajuste al dataset `local/libero_ne` y a las tareas LIBERO listadas; el rendimiento fuera de ese dominio no esta documentado.
- No hay benchmarks publicados en la informacion disponible, por lo que no se puede verificar su rendimiento frente a alternativas.
- El nombre "unfrozen-s0" sugiere una configuracion de ajuste no documentada; conviene revisar el repositorio y el paper antes de usarlo en produccion.
- Sin datos de sesgos, alucinacion o robustez ante cambios de iluminacion, oclusiones o variaciones de los objetos.

## Enlaces

- Hugging Face: https://huggingface.co/ranjitraut/smolvla-unfrozen-s0
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/local/libero_ne
