# RainyBot/SeGo-WAM-LeRobot-RoboTwin-Clean2Random

## Resumen

SeGo-WAM-LeRobot-RoboTwin-Clean2Random es un checkpoint de política robótica (visión-lenguaje-acción, VLA) publicado por RainyBot, convertido al formato de la librería LeRobot 0.7.0 a partir del modelo original SeGo-WAM entrenado sobre el benchmark RoboTwin. El modelo resuelve el problema de control manipulativo multi-tarea: recibe observaciones visuales (RGB y profundidad de cámara de cabeza y dos muñecas), un estado articular de 14 componentes y una instrucción en lenguaje natural, y devuelve secuencias de comandos de articulación para el robot.

El checkpoint integra los pesos de la política, un VAE de profundidad congelado (PrismWAM Depth VAE), el backend del tokenizador y los procesadores de pre/post-procesado, junto con las estadísticas de estado y acción del checkpoint fuente. Está entrenado sobre demostraciones "clean" de 50 tareas de RoboTwin, lo que lo orienta a escenarios de manipulación bimanual con percepción de profundidad.

Con 14.475.852.653 parámetros totales y un tamaño de repositorio de 30,6 GB, es un modelo de gran tamaño pensado para inferencia en GPU, no para despliegue en hardware de consumo. Su relevancia actual radica en la integración directa con LeRobot y en la validación de conversión publicada (coincidencia exacta de 2.449 tensores y error absoluto máximo de 0,0 en acciones sobre una observación sintética fija).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción (VLA) para robótica; detalles internos de la red no disponibles en la información proporcionada |
| Parametros totales | 14.475.852.653 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea son texto; no se especifican idiomas) |
| Licencia | other (component-licenses; ver THIRD_PARTY_NOTICES.md) |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La información disponible describe el modelo como una política de robot entrenada para el benchmark RoboTwin, con entrada multimodal compuesta por vistas RGB y de profundidad de cabeza, muñeca izquierda y muñeca derecha, un estado del robot de 14 componentes y una instrucción de tarea. La salida es una secuencia de 32 pasos de comandos de articulación de 14 componentes. El checkpoint incluye un VAE de profundidad congelado (PrismWAM Depth VAE, SHA-256 `c869ccb52c79b398e0f173f3054cfa229f620ef108ceeec82ad0670ca8bb1957`) y un backend de tokenizador, lo que sugiere una arquitectura con codificación visual, codificación de profundidad y un componente de lenguaje para procesar la instrucción.

El entrenamiento se realizó sobre demostraciones "clean" de 50 tareas de RoboTwin. No se especifican en la información proporcionada el número de tokens, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO. La conversión a LeRobot se validó comprobando que los 2.449 tensores mapeados coinciden exactamente en forma, tipo de dato y valores, y que las acciones del modelo original y del convertido sobre una observación sintética fija presentan un error absoluto máximo de 0,0 con semilla 42 y 10 pasos de inferencia.

## Capacidades

- Control manipulativo multi-tarea: genera comandos de articulación de 14 componentes para 50 tareas de RoboTwin.
- Percepción visual multimodal: procesa RGB y mapas de profundidad de tres cámaras (cabeza, muñeca izquierda, muñeca derecha).
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica mediante texto.
- Salida de horizonte fijo: produce 32 pasos de comandos articulares por inferencia.
- Integración con LeRobot: compatible con el plugin `lerobot_policy_segowam` y LeRobot 0.7.0.
- Pre/post-procesado incluido: los procesadores gestionan RGB en CHW en [0, 1] y profundidad en milímetros.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación bimanual en laboratorio: el modelo puede ejecutar tareas de RoboTwin con dos brazos usando las vistas de muñeca izquierda y derecha, aprovechando el condicionamiento por profundidad para el agarre.
- Investigación en políticas VLA: sirve como checkpoint de referencia para comparar arquitecturas y estrategias de entrenamiento sobre RoboTwin con 50 tareas.
- Evaluación de conversión de formatos: al incluir validación tensor a tensor y comparación de acciones, es útil para estudiar la fidelidad de conversiones entre frameworks (checkpoint original frente a LeRobot).
- Prototipado de pipelines de robótica con LeRobot: se integra mediante `SeGoWAMConfig` y `SeGoWAMPolicy`, lo que permite incorporarlo a flujos existentes de entrenamiento e inferencia de LeRobot 0.7.0.
- Reentrenamiento o ajuste fino sobre demostraciones propias: al incluir estadísticas de estado y acción del checkpoint fuente, puede servir de base para adaptar la política a nuevas tareas con el mismo formato de observación.
- Benchmarking de percepción de profundidad: el uso de un VAE de profundidad congelado permite aislar el efecto de la información de profundidad en el rendimiento de la política.
- Reproducibilidad de experimentos: la publicación de `conversion.json` y `release_manifest.json` facilita replicar la validación de acciones con semilla fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la validación de conversión: error absoluto máximo de 0,0 entre las acciones del modelo original y las del checkpoint LeRobot sobre una observación sintética fija (semilla 42, 10 pasos de inferencia).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 14.475.852.653 parámetros, en precisión de 16 bits los pesos ocupan aproximadamente 29 GB, por lo que se requiere al menos una GPU de 40 GB o varias GPU para inferencia en FP16/BF16.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o configuraciones multi-GPU; no se especifican requisitos oficiales.
- GPU de consumo: el tamaño del checkpoint (30,6 GB de repositorio) y el número de parámetros hacen inviable su ejecución en GPU de consumo de 24 GB sin cuantización, que no está documentada.
- Opciones de despliegue: LeRobot 0.7.0 con el plugin `lerobot_policy_segowam`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables (parámetros, contexto, rendimiento, licencia y disponibilidad de alternativas VLA para RoboTwin). No disponible.

## Limitaciones y advertencias

- El modelo está entrenado específicamente sobre 50 tareas de RoboTwin con demostraciones "clean"; su generalización a otros entornos, robots o tareas no está documentada.
- La validación de conversión se realizó sobre una única observación sintética fija; no constituye una garantía de equivalencia en todas las condiciones de inferencia.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; al ser una política de control, los fallos se manifiestan como acciones incorrectas, no como texto.
- La licencia es "other" con componente-licenses; es imprescindible revisar `THIRD_PARTY_NOTICES.md` y el directorio `licenses/` antes de cualquier uso comercial, ya que los términos pueden variar por componente (política, VAE de profundidad, tokenizador).
- No se especifican los idiomas soportados para las instrucciones de tarea.
- Requiere LeRobot 0.7.0 y el plugin `lerobot_policy_segowam`; versiones distintas pueden no ser compatibles.
- El tamaño del modelo (aproximadamente 29 GB en FP16) limita su despliegue a hardware de gama alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RainyBot/SeGo-WAM-LeRobot-RoboTwin-Clean2Random
- Checkpoint original SeGo-WAM RoboTwin-Clean2Random: https://huggingface.co/RainyBot/SeGo-WAM/tree/8abd22e211524d5fb6de2c891039031d9926cb1b/RoboTwin
- Plugin de política LeRobot: https://github.com/RainyRobo/lerobot_policy_segowam
- Repositorio original SeGo-WAM (paper y citación): https://github.com/RainyRobo/SeGo-WAM
- VAE de profundidad PrismWAM: https://huggingface.co/THUSI-Lab/PrismWAM/tree/da65309b70cafa1149840bea0030a574dbf5265f/init
- Avisos de terceros: https://huggingface.co/RainyBot/SeGo-WAM-LeRobot-RoboTwin-Clean2Random/blob/main/THIRD_PARTY_NOTICES.md
