# SUNNYsyy2005/pi05_pick_place_clean_joint_20261025_12k_rtc12_20261206

## Resumen

π0.5 Piper pick-and-place es un checkpoint de inferencia de un modelo de politica robotica (VLA, vision-language-action) derivado de OpenPI π0.5 y ajustado por el usuario SUNNYsyy2005 para una tarea concreta de recogida y colocacion (pick-and-place) bimanual sobre un robot Piper. El modelo no genera texto ni codigo: su funcion es mapear observaciones visuales y de estado del robot a acciones motoras de 14 dimensiones (dos brazos de 7 grados de libertad) para ejecutar la tarea de forma autonoma.

El checkpoint corresponde al paso 12.000 de entrenamiento, reanudado desde el paso 8.214, sobre un dataset propio de 90 episodios denominado `pick_place_clean_joint_20261025`. Incorpora entrenamiento con RTC (real-time chunking) con un retardo maximo de 12 pasos, una tecnica que permite al modelo ejecutar trozos de accion (action chunks) de forma robusta ante latencias de inferencia en bucle cerrado. El ajuste fino cubre el experto de acciones completo, el modelo de vision y el modelo de lenguaje, sin LoRA sobre el componente linguistico.

Es relevante ahora porque ejemplifica el flujo actual de trabajo en robotica con modelos fundacionales: partir de un VLA preentrenado (π0.5), adaptarlo con pocos episodios a una tarea fisica concreta y desplegarlo en hardware real. El repo ocupa 12,5 GB y solo contiene pesos de inferencia en formato Orbax/JAX, no el estado completo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenPI π0.5 (VLA, vision-language-action) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | JAX / OpenPI Orbax checkpoint (no safetensors, no GGUF) |
| Checkpoint | 12.000 pasos |
| Esquema de acciones | Bimanual joint |
| Dimensiones estado / accion bruta / accion modelo | 14D / 14D / 14D |
| Entrenamiento RTC | Activado, retardo maximo de 12 pasos |
| Ajuste fino | Experto de acciones completo, vision y lenguaje (sin LoRA de LM) |
| Dataset | SUNNYsyy2005/pick_place_clean_joint_20261025 (90 episodios) |
| Alcance del repo | Solo pesos de inferencia (sin estado de optimizador) |
| Tamano del repo | 12,5 GB |

## Arquitectura y entrenamiento

El modelo parte de OpenPI π0.5, un modelo fundacional vision-language-action que combina un backbone de vision y lenguaje con un experto de acciones que produce secuencias de comandos motores. Este checkpoint concreto ha sido ajustado de forma completa sobre el experto de acciones, el codificador visual y el modelo de lenguaje, segun indica la model card, sin emplear LoRA en el componente linguistico.

El entrenamiento se realizo sobre 90 episodios de una tarea bimanual de pick-and-place, con un esquema de acciones en espacio de articulaciones (joint). Las salidas usan deltas respecto al origen del chunk para las seis primeras articulaciones de cada brazo y objetivos absolutos de apertura de pinza; un adaptador de servicio las decodifica a objetivos articulares absolutos. Se activo RTC con un retardo maximo de 12 pasos para tolerar latencias de inferencia durante la ejecucion en bucle cerrado. El checkpoint incluye estadisticas de normalizacion coincidentes con el entrenamiento.

## Capacidades

- Generacion de acciones motoras bimanuales de 14 dimensiones para tareas de pick-and-place.
- Control en bucle cerrado con action chunking y RTC (tolerancia a retardos de hasta 12 pasos).
- Percepcion visual integrada a traves del backbone de vision del VLA.
- Comprension de instrucciones en ingles (componente de lenguaje del modelo base).
- Decodificacion de deltas articulares y objetivos absolutos de pinza a trayectorias absolutas mediante adaptador de servicio.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM de texto.
- No dispone de modo thinking, vision generativa, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Automatizacion de pick-and-place bimanual en laboratorio: el modelo ejecuta la tarea sobre el robot Piper usando las observaciones visuales y el estado articular de 14 dimensiones, adecuado para prototipos de manipulacion con dos brazos.
- Investigacion en aprendizaje por imitacion: sirve como punto de partida para estudiar como se transfiere un VLA preentrenado a una tarea concreta con solo 90 episodios.
- Evaluacion de RTC en robotica real: el checkpoint con retardo maximo de 12 pasos permite medir la robustez del control ante latencias de inferencia en hardware modesto.
- Reproduccion de experimentos: al incluir estadisticas de normalizacion y un contrato de acciones documentado, facilita replicar el pipeline de entrenamiento y despliegue.
- Base para ajuste fino en tareas similares: puede reutilizarse como inicializacion para nuevas tareas de manipulacion bimanual con esquema joint.
- Demostraciones de robotica en video: el repo incluye una demo real del 10 de diciembre de 2026 que puede usarse para validar el comportamiento antes de desplegar.
- Integracion en el runtime bimanual-vla: permite montar un banco de pruebas completo de inferencia VLA con JAX/Orbax.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 12,5 GB, lo que da una cota inferior orientativa del orden de 12-13 GB en pesos, sin contar activaciones ni buffers del runtime.
- GPU recomendadas: no disponible en la informacion; por el tamano del checkpoint, se requiere una GPU con al menos ~16 GB de memoria para cargar los pesos, aunque el runtime JAX/Orbax puede necesitar mas.
- Cabe en GPU de consumo: probablemente en tarjetas con 24 GB o mas (por ejemplo RTX 3090/4090), aunque no esta confirmado por el autor.
- Opciones de despliegue: runtime `bimanual-vla` (https://github.com/SUNNYsyy2005/bimanual-vla) con JAX/OpenPI; no es compatible con `from_pretrained` de Transformers, ni con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; el entrenamiento con RTC sugiere que el sistema tolera retardos de hasta 12 pasos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 Piper pick-and-place (este) | VLA bimanual ajustado | no disponible | no disponible | no disponible | Hugging Face, repo 12,5 GB |
| OpenPI π0.5 base | VLA fundacional | no disponible | no disponible | no disponible | OpenPI (repo oficial) |
| Otros VLA bimanuales (p. ej. variantes de OpenPI) | VLA | no disponible | no disponible | variable | Hugging Face / repos de investigacion |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especifico: entrenado solo para pick-and-place bimanual con el robot Piper; no generaliza a otras tareas ni morfologias sin reajuste.
- Solo ingles: el componente de lenguaje esta entrenado y evaluado en ingles.
- Solo pesos de inferencia: no incluye estado de optimizador, por lo que no permite reanudar entrenamiento directamente.
- Formato no estandar: requiere el runtime `bimanual-vla` y el contrato de acciones exacto; no es un modelo de Transformers.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de sobreajuste: 90 episodios es un dataset pequeno, lo que puede limitar la robustez ante variaciones de iluminacion, posiciones u objetos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de exito de la tarea mas alla de la demo en video.
- Riesgo de alucinacion en el sentido de acciones fisicas incorrectas: el modelo puede generar trayectorias invalidas o inseguras; se recomienda supervision y limites de seguridad en el robot.
- Dependencia de normalizacion: usar estadisticas distintas a las del entrenamiento degradara el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUNNYsyy2005/pi05_pick_place_clean_joint_20261025_12k_rtc12_20261206
- Dataset: https://huggingface.co/datasets/SUNNYsyy2005/pick_place_clean_joint_20261025
- Runtime bimanual-vla: https://github.com/SUNNYsyy2005/bimanual-vla
- Demo en video: media/pick-place-real-robot-20261210.mp4 (dentro del repo)
- Contrato de acciones: metadata/action-contract.json (dentro del repo)
- OpenPI (proyecto base): no disponible en la informacion proporcionada
