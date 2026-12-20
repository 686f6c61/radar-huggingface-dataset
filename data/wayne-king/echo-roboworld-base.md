# Wayne-King/Echo-RoboWorld-Base

## Resumen

Echo-RoboWorld Base es un modelo del mundo (world model) de video condicionado por acciones, desarrollado por Wayne-King (Weiyang Jin y colaboradores) y publicado en el articulo arXiv 2612.18985. Su proposito es actuar como plataforma generalista de datos roboticos: a partir de un fotograma inicial de la camara de cabeza de un robot, una descripcion estatica de la escena y trayectorias bimanuales sincronizadas de los efectores finales (EEF), genera rollouts de video de la camara de cabeza que despues se auditan y convierten en paquetes reutilizables ("H-packs") para preentrenamiento mundo-accion y ajuste fino de tareas.

Tecnicamente es un ajuste fino de MiniMax H3 en sus variantes Ref2VA / FL2VA, con una arquitectura DiT (Diffusion Transformer) para generacion de video y un embedder espacial de acciones EEF calibrado. El checkpoint publicado corresponde al paso 5061 de entrenamiento y ocupa 66,2 GB en el repositorio (pesos DiT en dos shards safetensors mas el embedder de acciones y un ckpt.json). Genera clips de 832x480 a 24 fps con 243 fotogramas.

Su relevancia actual radica en que propone un enfoque de "datos sinteticos auditables" para robotica encarnada: en lugar de depender exclusivamente de teleoperacion real, el modelo sintetiza rollouts condicionados por acciones que pueden filtrarse y reutilizarse. En el benchmark ERWBench (diagnostico de 50 casos, version 2.0-rsi5) obtiene 75,32 de puntuacion global, por delante de Cosmos 3 Nano (71,55), DreamDojo (58,79) y Ctrl-World (57,17).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de video, basada en MiniMax H3 (Ref2VA / FL2VA) con embedder espacial de acciones EEF |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (condicionado por fotograma inicial, texto de escena y trayectorias EEF; sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; existe un LoRA destilado de 8 pasos de menos de 100 MB en Wayne-King/Echo-RoboWorld-Fast-LoRA) |
| Idiomas soportados | no disponible (la condicion textual es una descripcion estatica de escena, sin listado de idiomas) |
| Licencia | minimax-h3-community-research (licencia de investigacion sujeta al acuerdo comunitario de MiniMax H3) |
| Formato de pesos | safetensors (DiT en dos shards: diffusion_pytorch_model-00001/00002-of-00002.safetensors + indice; action_embedder.safetensors; ckpt.json) |

Datos adicionales del checkpoint: paso de entrenamiento 5061; lienzo de generacion 832 x 480, 243 fotogramas, 24 fps; condicionamiento por mapas espaciales bimanuales de EEF proyectados (eef_spatial, residuo m_t - m_0) mas texto estatico de escena (PE-v3); tamano del repositorio 66,2 GB; pipeline image-to-video; libreria echo-roboworld; modelo base MiniMaxAI/MiniMax-H3.

## Arquitectura y entrenamiento

Echo-RoboWorld Base parte de MiniMax H3 en sus variantes Ref2VA y FL2VA, un modelo generativo de video basado en Diffusion Transformer. Sobre ese backbone se anade un embedder espacial de acciones EEF calibrado que proyecta las trayectorias bimanuales de los efectores finales en mapas espaciales que se inyectan como condicionamiento junto con el fotograma inicial de la camara de cabeza y una descripcion textual estatica de la escena (codificada con PE-v3). El resultado es un modelo de mundo condicionado por acciones: la generacion de video responde a la trayectoria de accion, no solo a la imagen y al texto.

El checkpoint publicado corresponde al paso 5061. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. Si se menciona una innovacion de aceleracion: la variante VSA (student LoRA de 8 pasos, menos de 100 MB, publicada aparte en Wayne-King/Echo-RoboWorld-Fast-LoRA) y utilidades de destilacion (echo-distill) en el repositorio oficial, orientadas a inferencia en pocos pasos.

## Capacidades

- Generacion de video condicionada por acciones: sintetiza rollouts de camara de cabeza a partir de un fotograma inicial, texto de escena y trayectorias bimanuales de EEF.
- Condicionamiento multimodal: acepta imagen inicial (image-to-video), descripcion textual estatica y mapas espaciales de accion.
- Generacion de clips de 832 x 480 con 243 fotogramas a 24 fps.
- Produccion de datos para robotica encarnada: los rollouts generados se auditan y empaquetan en "H-packs" reutilizables para preentrenamiento mundo-accion y ajuste fino de tareas.
- Aceleracion opcional mediante LoRA destilado de 8 pasos (VSA) y scripts de destilacion (echo-distill).
- Soporte de entrenamiento y ajuste fino mediante la herramienta echo-train del repositorio oficial.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es un generador de video, no un modelo de lenguaje conversacional).
- Capacidades multilingues: no disponible (sin listado de idiomas; la condicion textual es una descripcion de escena).
- Capacidades especiales: modelado de mundo condicionado por accion para robotica; no se documentan vision general, audio ni modo de pensamiento.

## Casos de uso

- Generacion de datos sinteticos para entrenamiento de politicas roboticas: dado un fotograma de camara de cabeza y una trayectoria EEF candidata, el modelo genera el rollout de video correspondiente; esos rollouts se auditan y se convierten en H-packs para preentrenar o ajustar politicas de manipulacion bimanual sin necesidad de teleoperar cada episodio.
- Evaluacion de trayectorias antes de ejecutarlas en hardware real: se pueden simular visualmente distintas trayectorias EEF sobre una misma escena y comparar los rollouts generados para descartar acciones que produzcan resultados implausibles, reduciendo el riesgo en el robot fisico.
- Aumento de datasets de robotica existentes: a partir de escenas y acciones ya registradas, se generan variaciones de rollouts que amplian la cobertura de estados y condiciones para el ajuste fino de tareas.
- Investigacion en world models y robotica encarnada: como baseline reproducible (pesos abiertos, benchmark ERWBench publicado) para comparar metodos de condicionamiento por accion y estrategias de generacion de video.
- Prototipado rapido de tareas de manipulacion bimanual: usando el LoRA VSA de 8 pasos (menos de 100 MB) se pueden generar rollouts de forma ligera para validar ideas de tarea antes de invertir en recogida de datos real.
- Construccion de benchmarks propios de modelado de mundo: el pipeline de auditoria y empaquetado en H-packs permite crear conjuntos de evaluacion especificos de un dominio (por ejemplo, un tipo concreto de manipulacion) a partir de rollouts generados.

## Benchmarks y rendimiento

Resultados publicados en ERWBench Visual RSI 2.0-rsi5 (diagnostico de 50 casos):

| Rank | Modelo | Entrada | Overall (mayor es mejor) |
| ---: | :--- | :---: | ---: |
| 1 | Echo-RoboWorld | Accion | 75,32 |
| 2 | Cosmos 3 Nano | Open I2V | 71,55 |
| 3 | DreamDojo | Accion | 58,79 |
| 4 | LingBot-Video | Open I2V | 57,62 |
| 5 | Ctrl-World | Accion | 57,17 |
| 6 | IRASim | Accion | 44,85 |

Los datos del benchmark estan publicados en Wayne-King/ERWBench. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a un modelo de generacion de video.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia de orden de magnitud, el repositorio de pesos ocupa 66,2 GB en safetensors, por lo que la inferencia en precision completa requiere un entorno con memoria de GPU muy superior a la de una tarjeta de consumo; el LoRA VSA de 8 pasos (menos de 100 MB) reduce el coste de generacion, pero sigue dependiendo del backbone MiniMax H3.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del checkpoint, se orienta a GPU de centro de datos (clase A100/H100) mas que a GPU de consumo.
- Cabe en GPU de consumo: no disponible; no hay datos que confirmen que quepa en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: inferencia mediante la herramienta echo-infer del repositorio oficial WayneJin0918/Echo-RoboWorld; descarga con hf download; entrenamiento con echo-train; aceleracion con echo-distill. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput estimados: no disponible; se menciona que la variante VSA permite generacion en 8 pasos, pero sin cifras de latencia o throughput publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | ERWBench 2.0-rsi5 (Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Echo-RoboWorld Base | World model de video condicionado por accion (DiT, fine-tune de MiniMax H3) | Accion | 75,32 | minimax-h3-community-research | Pesos en Hugging Face (Wayne-King/Echo-RoboWorld-Base) |
| Cosmos 3 Nano | Modelo de mundo / generacion de video | Open I2V | 71,55 | no disponible | no disponible en la informacion proporcionada |
| DreamDojo | World model condicionado por accion | Accion | 58,79 | no disponible | no disponible en la informacion proporcionada |
| LingBot-Video | Generacion de video abierta (I2V) | Open I2V | 57,62 | no disponible | no disponible en la informacion proporcionada |
| Ctrl-World | World model condicionado por accion | Accion | 57,17 | no disponible | no disponible en la informacion proporcionada |
| IRASim | World model condicionado por accion | Accion | 44,85 | no disponible | no disponible en la informacion proporcionada |

No se dispone en la informacion proporcionada de datos de parametros, contexto ni licencia de los modelos comparados, salvo sus puntuaciones en ERWBench.

## Limitaciones y advertencias

- Licencia de investigacion: el modelo se distribuye bajo minimax-h3-community-research, sujeta al acuerdo comunitario de MiniMax H3; no se garantiza uso comercial sin revisar dicho acuerdo.
- Alcance restringido a robotica encarnada: es un generador de video condicionado por acciones EEF bimanuales y camara de cabeza; no es un modelo de lenguaje y no ofrece tool calling, agentes ni razonamiento textual.
- Riesgo de alucinacion visual: como modelo generativo de difusion, los rollouts pueden contener artefactos o fisicas implausibles; la propia model card indica que los rollouts deben auditarse antes de reutilizarse como datos (H-packs).
- Dependencia del condicionamiento: la calidad de la generacion depende del fotograma inicial, de la descripcion de escena y de la calibracion de las trayectorias EEF; entradas mal calibradas pueden degradar los resultados.
- Idiomas y contexto: no se documentan idiomas soportados ni ventana de contexto textual; la condicion textual es una descripcion estatica de escena.
- Tamano del checkpoint: 66,2 GB en safetensors, lo que exige infraestructura de GPU de gran memoria; no hay datos publicados sobre requisitos exactos de VRAM.
- Madurez y adopcion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el checkpoint corresponde a un paso intermedio (5061) de un proyecto de investigacion; no hay evidencia publicada de uso en produccion.
- Datos de entrenamiento no transparentes: no se detallan tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos y cobertura.
- Fecha del modelo: la informacion del repositorio indica creacion en diciembre de 2026, por lo que se trata de un lanzamiento muy reciente y con poca validacion externa disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wayne-King/Echo-RoboWorld-Base
- Articulo arXiv: https://arxiv.org/abs/2612.18985
- Web del proyecto: https://waynejin0918.github.io/echo-roboworld-page/
- Repositorio GitHub: https://github.com/WayneJin0918/Echo-RoboWorld
- LoRA VSA de 8 pasos: https://huggingface.co/Wayne-King/Echo-RoboWorld-Fast-LoRA
- Benchmark ERWBench: https://huggingface.co/datasets/Wayne-King/ERWBench
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/12253298adb81e36757eabebb81d2ba1c0cc70cc/LICENSE
