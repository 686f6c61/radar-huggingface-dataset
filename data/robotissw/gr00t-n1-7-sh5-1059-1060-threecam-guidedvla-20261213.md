# RobotisSW/GR00T-N1.7-SH5-1059-1060-ThreeCam-GuidedVLA-20261213

## Resumen

GR00T-N1.7-SH5-1059-1060-ThreeCam-GuidedVLA es un modelo de politica robotica (vision-language-action, VLA) publicado por RobotisSW. Se trata de un ajuste fino del modelo base nvidia/GR00T-N1.7-3B, un transformer de 3.000 millones de parametros orientado a control robotico, especializado aqui en una tarea muy concreta: la recogida de cinta adhesiva con mano derecha (tarea 1059) y con mano izquierda (tarea 1060) sobre una plataforma bimanual SH5.

El modelo resuelve el problema de generar trayectorias de control de articulaciones a partir de tres vistas de camara (cabeza izquierda, muneca izquierda y muneca derecha), el estado articular medido y senales tactiles bilaterales. Emplea la arquitectura GuidedVLA, que anade supervision auxiliar guiada sobre el bloque DiT de GR00T, y comparte un backbone vision-lenguaje especifico de cinta y un modulo de profundidad DA3-Small congelados entre los checkpoints.

Es relevante como ejemplo de ajuste fino de un VLA de proposito general a una tarea industrial muy acotada, con metricas offline de seleccion (action flow matching mas perdida Huber de time-to-go), y como referencia de como se estructura un pipeline de datos con etiquetas suaves de habilidad (approach, close, hold/transport, return) derivadas de la apertura de dedos y comandos temporizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VLA (GR00T N1.7 DiT) con adaptacion GuidedVLA: cuatro bloques de cross-attention de imagen |
| Parametros totales | 3B (heredados del modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en BF16) |
| Idiomas soportados | no disponible (prompts en ingles: "right first tape", etc.) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 19,3 GB; el loader resuelve el snapshot de nvidia/Cosmos-Reason2-2B) |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B, un VLA construido sobre un transformer DiT (diffusion transformer) para generar acciones, con un backbone vision-lenguaje para la percepcion. La adaptacion GuidedVLA modifica cuatro bloques de cross-attention de imagen del DiT: las cabezas originales 0-1 reciben supervision de masa del objeto, las cabezas 6-7 reciben supervision KL de habilidad y las cabezas de control 4-5 atienden unicamente a caracteristicas de profundidad. Ambos coeficientes auxiliares valen 0,001. El backbone vision-lenguaje especifico de cinta y el modulo DA3-Small estan congelados y se comparten entre los checkpoints best (paso 7000) y final (paso 10000).

Los datos de entrenamiento consisten en 161 episodios completos (validacion: 18 episodios) a 30 Hz. Cada paso predice 40 fotogramas de objetivos articulares absolutos. Las entradas incluyen angulos articulares medidos, tacto bilateral y uno de seis prompts. La vista de cabeza tiene supervision SAM2 para cinta visible. Las etiquetas de habilidad son suaves y se estiman a partir del cierre de dedos y comandos temporizados de retorno. La puntuacion de seleccion en validacion combina action flow matching mas 0,1 veces la perdida Huber de time-to-go (menor es mejor): mejor puntuacion 0,02361075 en el paso 7000 y puntuacion final 0,02674033 en el paso 10000; son metricas offline.

## Capacidades

- Generacion de trayectorias de control articular: produce cuatro arrays de 40 vectores de articulaciones absolutas por inferencia.
- Percepcion multimodal con tres camaras RGB (cam_left_head, cam_left_wrist, cam_right_wrist).
- Fusion de estado propioceptivo: angulos articulares de brazo y mano (dimensiones 7, 7, 20 y 20).
- Integracion de senales tactiles bilaterales (arrays de 45 dimensiones por mano).
- Seleccion de tarea mediante seis prompts de lenguaje ("right first tape", "right third tape", "right fifth tape", "left second tape", "left fourth tape", "left sixth tape").
- Razonamiento guiado por profundidad en las cabezas de control (atencion solo a caracteristicas de profundidad).
- Supervision auxiliar de habilidad y masa de objeto integrada en el entrenamiento (no consumida en inferencia).
- No soporta tool calling, function calling, agentes multi-paso ni thinking mode; no es un modelo de lenguaje general.

## Casos de uso

- Recogida automatizada de cinta en linea de montaje: el modelo genera trayectorias de 40 pasos a 30 Hz para que un brazo bimanual SH5 coja cinta en posiciones concretas (primera, tercera o quinta con la derecha; segunda, cuarta o sexta con la izquierda), usando las tres camaras para localizar la cinta visible.
- Manipulacion bimanual coordinada: al compartir backbone entre tareas 1059 y 1060, permite alternar entre mano derecha e izquierda segun el prompt, util en celdas donde ambas manos operan sobre el mismo material.
- Control con realimentacion tactil: la integracion de sensores tactiles bilaterales de 45 dimensiones permite ajustar la presion al sujetar cinta delicada, evitando deslizamientos o deformaciones.
- Investigacion en VLA guiados: sirve como referencia reproducible de la adaptacion GuidedVLA sobre GR00T, con supervision de masa y KL de habilidad, para estudiar el efecto de las cabezas auxiliares en tareas de picking.
- Evaluacion offline de politicas: la metrica de seleccion (flow matching + Huber de time-to-go) permite comparar checkpoints y variantes de entrenamiento sin necesidad de ejecucion fisica.
- Prototipado de tareas pick-and-place con etiquetas suaves: el esquema de habilidades (approach, close, hold/transport, return) derivado de cierre de dedos es reutilizable en otras tareas de recogida con retorno temporizado.
- Docencia y formacion en robotica: el repositorio incluye modulos de carga e inferencia (`policy.load_policy`, `policy.predict`) que permiten reproducir el pipeline en Python 3.12 con CUDA y BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Unicamente se reportan metricas offline de seleccion en validacion:

| Metrica | Checkpoint best (paso 7000) | Checkpoint final (paso 10000) |
|---|---|---|
| Puntuacion de seleccion (menor es mejor) | 0,02361075 | 0,02674033 |

La puntuacion combina action flow matching mas 0,1 veces la perdida Huber de time-to-go. No hay comparacion con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 3B parametros y la inferencia se ejecuta en BF16, por lo que se requiere una GPU con soporte CUDA y BF16.
- GPU recomendadas: no especificadas; por tamano del modelo base (3B) y uso de BF16, se necesita una GPU profesional con suficiente memoria, aunque no se detalla el minimo.
- Cabe en GPU de consumo: no confirmado; el repo ocupa 19,3 GB y el loader resuelve el snapshot de nvidia/Cosmos-Reason2-2B, lo que sugiere un consumo de memoria superior al de un unico modelo de 3B en BF16.
- Opciones de despliegue: el autor proporciona modulos Python propios (`policy.load_policy`, `policy.predict`) sobre el entorno NVIDIA GR00T 1.7, Python 3.12 y CUDA con BF16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un VLA de control).
- Latencia y throughput: no disponibles. Se sabe que el control opera a 30 Hz y que cada inferencia produce 40 fotogramas de objetivos articulares, pero no se reportan tiempos de ejecucion medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-SH5-1059-1060-ThreeCam-GuidedVLA | 3B (base) | no disponible | Recogida de cinta bimanual SH5 | no disponible | Hugging Face (RobotisSW) |
| nvidia/GR00T-N1.7-3B (modelo base) | 3B | no disponible | VLA general de robotica | no disponible | Hugging Face (nvidia) |
| Dongkkka/GR00T-SH5-1059-1060-Tape-Head-MaskKL-VLM | no disponible | no disponible | Backbone VLM especifico de cinta | no disponible | Hugging Face (Dongkkka) |
| depth-anything/DA3-SMALL | no disponible | no disponible | Estimacion de profundidad | no disponible | Hugging Face (depth-anything) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: solo maneja seis prompts de recogida de cinta sobre una plataforma SH5 concreta; no es un modelo de proposito general ni un chatbot.
- Dependencia del hardware: requiere la plataforma bimanual SH5, tres camaras en posiciones concretas y sensores tactiles de 45 dimensiones; no es portable a otros robots sin reentrenamiento.
- Metricas solo offline: las puntuaciones reportadas (0,0236 y 0,0267) son de validacion offline; no hay evidencia publicada de exito en ejecucion fisica.
- Dataset pequeno: 161 episodios de entrenamiento y 18 de validacion, lo que limita la generalizacion a variaciones de iluminacion, posicion de cinta o desgaste del material.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse con el autor antes de cualquier despliegue productivo.
- Idiomas no disponibles: los prompts estan en ingles y no se documenta soporte multilingue.
- Riesgo de alucinacion de trayectorias: como todo modelo generativo de acciones, puede producir trayectorias fisicamente invalidas ante entradas fuera de distribucion; requiere capas de seguridad y limites articulares en produccion.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso: no sustituye a un LLM en pipelines de decision.
- El loader resuelve un snapshot fijado de nvidia/Cosmos-Reason2-2B; cambios en ese repositorio pueden romper la reproducibilidad.
- Requiere descargar el repositorio completo (19,3 GB) antes de cargar; no se documenta carga parcial ni cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RobotisSW/GR00T-N1.7-SH5-1059-1060-ThreeCam-GuidedVLA-20261213
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Paper: https://arxiv.org/abs/2605.12369v2
- Codigo GuidedVLA: https://github.com/GuidedVLA/GuidedVLA/tree/04be059e0d6bd448be5cb45fdbafc775f7eb5e38
- DA3-Small: https://huggingface.co/depth-anything/DA3-SMALL/tree/e08cab65ca0ec38e7826075418411ab90cab4da3
- Backbone VLM de cinta: https://huggingface.co/Dongkkka/GR00T-SH5-1059-1060-Tape-Head-MaskKL-VLM-20261211
