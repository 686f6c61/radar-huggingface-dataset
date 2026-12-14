# Travor278/A2R-trained-policies

## Resumen

A2R trained policies es un repositorio de politicas de robotica entrenadas sobre la arquitectura pi0.5 (PI0.5), un modelo de vision-lenguaje-accion (VLA) orientado a control de manipuladores roboticos. Lo publica el usuario Travor278 en Hugging Face bajo la libreria LeRobot, y su contenido principal es un checkpoint de inferencia derivado de un reentrenamiento de 3753 episodios de demostraciones sobre el dataset PiperX General Pickup. El objetivo es resolver tareas de recogida de objetos con un brazo robotico PiperX, condicionando la accion sobre instrucciones en lenguaje natural.

El checkpoint por defecto corresponde al paso 40000 de un entrenamiento a precision completa en FP32 sobre cuatro GPU H100, con un lote efectivo de 32 y aproximadamente 2,54 epocas equivalentes en frames. El modelo produce chunks de accion de forma `[1, 50, 7]`: siete dimensiones absolutas de articulacion y pinza, con objetivos en radianes y apertura de pinza como fraccion. La entrada se prefija con una instruccion de brazo (`Use the left arm.` o `Use the right arm.`) seguida de la tarea.

La relevancia actual es doble: por un lado documenta un flujo reproducible de entrenamiento VLA sobre LeRobot con verificacion criptografica de pesos; por otro, el propio autor advierte de que el checkpoint de 40000 pasos no ha sido evaluado en exito de agarre en bucle cerrado, y que los checkpoints anteriores de 10000 y 30000 pasos fallaron el unico caso de recogida cercano al objeto (0/1). Es, por tanto, un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) pi0.5 (PI0.5) sobre LeRobot |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se entrena y publica en FP32) |
| Idiomas soportados | no disponible (instrucciones de tarea en lenguaje natural, presumiblemente ingles segun los prefijos de ejemplo) |
| Licencia | no disponible |
| Formato de pesos | safetensors (payload de inferencia de siete ficheros) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5, un VLA que combina un codificador visual, un modelo de lenguaje y una cabeza de accion que emite secuencias de comandos motores. En este repositorio la politica se entrena con objetivos de accion absolutos: siete dimensiones seleccionadas de articulacion y pinza, con las acciones relativas desactivadas. La normalizacion es por cuantiles sobre el frame completo, y los objetivos articulares se expresan en radianes mientras la pinza se representa como fraccion de apertura. El prompt de entrada se compone de un prefijo de seleccion de brazo (`Use the left arm.` o `Use the right arm.`) seguido de la instruccion de la tarea.

El entrenamiento se realizo a parametros completos en FP32 sobre cuatro GPU H100, con 40000 actualizaciones del optimizador y lote efectivo de 32, sobre 3753 demostraciones y 503456 frames del dataset PiperX General Pickup, lo que equivale a unas 2,54 epocas en frames. El autor indica que el estado del optimizador no se incluye en el payload de inferencia de siete ficheros y que los procesadores guardados deben cargarse junto con la politica. La validacion publicada se limita a recargar el checkpoint con sus procesadores sobre tres frames de entrenamiento (0, 251728 y 503455), con MAE articular de 0,011230, 0,011645 y 0,008280 radianes y MAE de pinza de 0,005090, 0,006295 y 0,005100; son comprobaciones de legibilidad e inferencia, no validacion fuera de muestra.

## Capacidades

- Generacion de acciones de manipulacion robotica: emite chunks de 50 pasos con 7 dimensiones de articulacion y pinza.
- Control condicionado por lenguaje: acepta instrucciones de tarea en texto, con prefijo de seleccion de brazo izquierdo o derecho.
- Percepcion visual: procesa observaciones de camara como entrada del VLA.
- Ejecucion de politicas de imitacion entrenadas sobre demostraciones teleoperadas.
- Soporte de inferencia con procesadores guardados en el propio directorio del checkpoint.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Recogida de objetos en laboratorio: usar el checkpoint como politica de referencia para reproducir el pipeline de entrenamiento pi0.5 sobre el dataset PiperX General Pickup y comparar variantes de semilla y paso.
- Investigacion en imitacion robotica: servir de base para estudiar el efecto del numero de demostraciones (1639 frente a 3753 episodios) en la calidad de la politica.
- Evaluacion de infraestructura LeRobot: validar la carga de politicas con procesadores guardados y la resolucion de checkpoints mediante `latest.json` o `catalog.json.default_checkpoint`.
- Auditoria de reproducibilidad: el repositorio incluye manifiesto de entrega y auditoria de normalizacion con SHA-256, util para verificar la integridad de pesos en pipelines de investigacion.
- Control bimanual condicionado: el prefijo de brazo permite probar la misma politica sobre el brazo izquierdo o derecho en tareas de pickup.
- Base para ajuste fino: punto de partida para reentrenar sobre datasets propios de manipulacion con la misma configuracion de acciones absolutas.
- Docencia y demostraciones: ejemplo de VLA de codigo abierto para explicar el flujo observacion-lenguaje-accion en robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta MAE sobre tres frames de entrenamiento (0,011230, 0,011645 y 0,008280 radianes en articulaciones; 0,005090, 0,006295 y 0,005100 en pinza) y senala que los checkpoints de 10000 y 30000 pasos fallaron el mismo caso de recogida cercana al objeto (0/1). La campana de 28 casos no llego a iniciarse porque no se supero la puerta de aceptacion de humo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el payload se publica en FP32 y el repositorio ocupa 75,0 GB, por lo que la carga completa requiere un dispositivo con memoria suficiente para los siete ficheros safetensors.
- GPU recomendadas: el entrenamiento se realizo en cuatro H100; para inferencia no se especifican modelos concretos.
- GPU de consumo: no se confirma que quepa en GPU de consumo; no hay datos de cuantizacion publicados.
- Opciones de despliegue: LeRobot (libreria declarada del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A2R trained policies (pi0.5) | no disponible | no disponible | VLA para manipulacion PiperX | no disponible | Hugging Face, repo de 75,0 GB |
| pi0.5 base (upstream) | no disponible | no disponible | VLA generalista | no disponible en esta ficha | Referenciado como upstream |
| Alternativas VLA de robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- El checkpoint de 40000 pasos no ha sido evaluado en exito de agarre en bucle cerrado; las metricas publicadas son sobre frames de entrenamiento, no validacion fuera de muestra.
- Los checkpoints anteriores de 10000 y 30000 pasos fallaron el mismo caso de recogida cercana (0/1); el autor advierte que esto no establece la tasa de exito del checkpoint final.
- La campana de 28 casos no se ejecuto por no superar la puerta de aceptacion de humo.
- No se debe combinar pesos antiguos con procesadores nuevos y presentar el resultado como modelo reentrenado.
- El payload de inferencia no incluye estado del optimizador; no es adecuado para reanudar entrenamiento directamente.
- Licencia no disponible: no se puede confirmar el uso comercial; se aplican los terminos del modelo y dataset upstream.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; al ser una politica de accion, el riesgo principal es la ejecucion de movimientos incorrectos en el robot.
- Credenciales, caches de transferencia y datasets crudos estan excluidos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Travor278/A2R-trained-policies
- Dataset PiperX General Pickup: https://huggingface.co/datasets/Shiki42/piperx-general-pickup
- Fuente de entrenamiento A2R: https://huggingface.co/Shiki42/a2r
- LeRobot (libreria): https://github.com/huggingface/lerobot
- Revision inmutable del checkpoint: 4b8506742faafa48a787f546bcde3a5a7d52f23f (referenciada en la model card)
