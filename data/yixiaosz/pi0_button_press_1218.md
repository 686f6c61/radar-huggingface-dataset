# yixiaosz/pi0_button_press_1218

## Resumen

`pi0_button_press_1218` es un ajuste fino mediante LoRA del modelo fundacional de robotica `lerobot/pi0_base`, publicado por el usuario yixiaosz. El modelo resuelve una tarea de manipulacion concreta: pulsar un boton rojo montado en una pared con un brazo robotico RM65-6F de 6 grados de libertad equipado con una mano diestra DexHand-021 izquierda, en un entorno simulado en MuJoCo.

El modelo hereda la arquitectura de pi0: un VLM PaliGemma-2B que actua como columna vertebral de percepcion y lenguaje, combinado con un "Action Expert" basado en Gemma-300M que genera trayectorias de accion. El adaptador LoRA ocupa aproximadamente 102 MB y representa el 0,66 % de los parametros del modelo base (26,67 millones de parametros entrenables), lo que lo convierte en un ejemplo de adaptacion de bajo coste de un modelo fundacional a un dominio muy restringido.

Su relevancia es practica y metodologica: sirve como plantilla reproducible de como adaptar un modelo de politica visuomotora con PEFT/LoRA en el ecosistema LeRobot, incluyendo el pipeline completo de preprocesado, normalizacion MEAN_STD y generacion de chunks de accion a 30 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM PaliGemma-2B (percepcion y lenguaje) + Action Expert Gemma-300M; adaptador PEFT LoRA |
| Parametros totales | No disponible (modelo base PaliGemma-2B + Gemma-300M; adaptador LoRA de 26,67 M parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado y publicado en bfloat16) |
| Idiomas soportados | No disponible (la tarea usa un prompt fijo en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA PEFT: `adapter_model.safetensors`, ~102 MB) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi0_base`, un modelo de politica visuomotora compuesto por un VLM PaliGemma-2B y un Action Expert Gemma-300M. Sobre esa base se aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,0. Los modulos adaptados incluyen la `language_model` de PaliGemma, el `gemma_expert` (proyecciones q/k/v/o/gate/up/down) y las proyecciones MLP de estado, accion y tiempo, sumando 26,67 millones de parametros entrenables (0,66 % del base). El codificador visual permanece congelado.

El entrenamiento se realizo sobre el dataset `yixiaosz/button_press_dataset_1218`, con 100 episodios teleoperados en MuJoCo y 6.498 fotogramas a 30 Hz. Se ejecutaron 15.000 pasos con batch size 4 (aproximadamente 9,2 epocas), en bfloat16 con precision mixta selectiva (torre de vision y capas de normalizacion en float32). El optimizador fue AdamW con learning rate 2,5e-5, weight decay 0,01, grad clip 1,0, warmup lineal de 1.000 pasos y decaimiento coseno hasta 2,5e-6. El horizonte de accion es de 50 pasos (1,67 s a 30 Hz) con 10 pasos de inferencia.

Las entradas son dos imagenes RGB de 3x224x224 (vista externa 3/4 y vista de muneca), el estado de las 6 articulaciones del brazo en radianes y un prompt de tarea fijo (`"press the red button on the box"`). La salida es un chunk de 50x6 objetivos de posicion articular a 30 Hz. Los ficheros de procesador incluidos (`policy_preprocessor.json`, `policy_postprocessor.json` y safetensors asociados) gestionan la normalizacion MEAN_STD y la tokenizacion.

## Capacidades

- Generacion de trayectorias de accion para un brazo robotico de 6 grados de libertad (RM65-6F) con mano DexHand-021 izquierda.
- Percepcion visual multimodal a partir de dos camaras RGB (vista externa y vista de muneca).
- Condicionamiento por prompt de lenguaje para seleccionar la tarea.
- Generacion de chunks de accion de 50 pasos con 10 pasos de inferencia (decodificacion por difusion/flow matching heredada de pi0).
- Control de posicion articular a 30 Hz.
- Robustez a posiciones aleatorias del boton, poses iniciales del brazo y condiciones visuales, segun la model card.
- No dispone de tool calling, soporte de agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Investigacion en aprendizaje por imitacion: el modelo sirve como referencia reproducible para estudiar el ajuste fino con LoRA de un modelo fundacional de robotica sobre un dataset pequeno (100 episodios, 6.498 fotogramas).
- Validacion de pipelines LeRobot: permite verificar de extremo a extremo la carga de un adaptador PEFT, la configuracion de preprocesadores y postprocesadores, y la ejecucion de inferencia en CUDA con bfloat16.
- Benchmark de manipulacion en simulacion: se puede usar como linea base en MuJoCo para comparar estrategias de adaptacion (LoRA frente a fine-tuning completo, distintos rangos, etc.) en la tarea de pulsar un boton.
- Prototipado de politicas visuomotoras: el chunk de 50 pasos a 30 Hz (1,67 s) permite evaluar el comportamiento de horizontes de accion largos frente a politicas paso a paso.
- Transferencia a hardware real: la configuracion de entradas (dos camaras RGB, estado de 6 articulaciones, prompt de tarea) es directamente reutilizable como punto de partida para experimentos con el brazo RM65 y la mano DexHand en laboratorio.
- Docencia y formacion: ejemplo didactico de adaptacion eficiente de parametros (0,66 % entrenable) en un modelo multimodal de robotica, con toda la configuracion de entrenamiento documentada.
- Evaluacion de robustez visual: el dataset incluye condiciones visuales aleatorizadas, lo que permite estudiar la sensibilidad del modelo a cambios de iluminacion, textura o punto de vista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador LoRA ocupa ~102 MB, pero la inferencia requiere cargar el modelo base `lerobot/pi0_base` (PaliGemma-2B + Gemma-300M) en bfloat16, lo que previsiblemente exige varios GB de VRAM; no se ha confirmado la cifra exacta.
- GPU recomendadas: no disponible. El codigo de ejemplo mueve la politica a CUDA en bfloat16, por lo que se asume una GPU NVIDIA con soporte de bfloat16.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: el ejemplo oficial usa `lerobot` (clase de politica `get_policy_class`), `peft` (`PeftModel`) y `torch`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo de politica.
- Latencia y throughput: no disponibles. Se conoce el numero de pasos de inferencia (10) y el horizonte de accion (50 pasos a 30 Hz), pero no tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi0_button_press_1218` | Adaptador LoRA de 26,67 M sobre PaliGemma-2B + Gemma-300M | No disponible | Pulsar boton con RM65-6F + DexHand-021 en MuJoCo | MIT | Hugging Face (0 descargas, 0 likes) |
| `lerobot/pi0_base` | PaliGemma-2B + Gemma-300M | No disponible | Modelo fundacional de robotica (multitarea) | No disponible en la informacion | Hugging Face |
| Otros ajustes LoRA de pi0 en LeRobot | No disponible | No disponible | Tareas de manipulacion especificas | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea ("press the red button on the box") y un unico montaje robotico (RM65-6F con DexHand-021 izquierda); no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- El prompt de tarea es fijo; no se ha documentado comportamiento con prompts alternativos ni capacidad multilingue.
- El entrenamiento se realizo exclusivamente en simulacion (MuJoCo); el rendimiento en hardware real no esta validado.
- La articulacion `arm_joint4` esta fijada a 0 en el estado de entrada, lo que restringe el espacio de configuraciones.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; en modelos de politica el riesgo se traduce en trayectorias fuera de distribucion ante condiciones visuales no vistas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y fue publicado en diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento.
- La licencia MIT permite uso comercial, pero el modelo base `lerobot/pi0_base` tiene su propia licencia que debe verificarse antes de cualquier despliegue comercial.
- No se han publicado benchmarks ni metricas de exito de la tarea, por lo que no es posible cuantificar su rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yixiaosz/pi0_button_press_1218
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaosz/button_press_dataset_1218
