# xyrod6/Sleight-2B

## Resumen

Sleight-2B es un modelo de vision-lenguaje de 2.000 millones de parametros, desarrollado por el usuario xyrod6, especializado en computer use y agentes GUI. A partir de una peticion del usuario y del estado actual de la pantalla —ya sea el arbol de accesibilidad del sistema o una captura—, el modelo devuelve la siguiente accion concreta: que boton pulsar, donde escribir texto o que atajo de teclado usar. El codigo del integrador se encarga de ejecutarla.

Es un fine-tuning de Qwen/Qwen3.5-2B entrenado sobre los datasets Screen2AX-Tree, Screen2AX-Task y UiPad de macpaw-research, con soporte para macOS y Windows. Su relevancia actual radica en que hace viable la automatizacion de escritorio local: las versiones cuantizadas ocupan entre 1,1 y 2,7 GB y deciden un paso en 25-70 ms en un Apple M5 Max, lo que permite ejecutar agentes GUI sin depender de la nube.

La version 0.3, publicada en diciembre de 2026, mejora la generalizacion a aplicaciones no vistas (89 % de pasos correctos frente al 81 % de la 0.1) y puede delegar en un modelo planificador mayor aquellos pasos en los que su confianza es baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: Qwen/Qwen3.5-2B, image-text-to-text) |
| Parametros totales | 2B (segun el nombre y el modelo base; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4, 6 y 8 bits; GGUF Q4_K_M, Q8_0 y otros tamanos de 3 a 6 bits; pesos completos en BF16/FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos y MLX), GGUF (llama.cpp), mmproj f16 para vision en GGUF |

## Arquitectura y entrenamiento

Sleight-2B parte de Qwen3.5-2B, un transformer multimodal de 2.000 millones de parametros, y se ajusta mediante fine-tuning supervisado sobre tres conjuntos de datos de macpaw-research: Screen2AX-Tree y Screen2AX-Task (arboles de accesibilidad y tareas de escritorio) y UiPad. El modelo aprende a mapear el estado de una interfaz, representada como arbol de accesibilidad o como imagen, a una accion atomica (clic, escritura o atajo).

El entrenamiento se orienta a la prediccion de un unico paso, no de tareas completas: tras cada accion el modelo recibe la nueva pantalla y vuelve a decidir. La version 0.3, entrenada como continuacion del proyecto en el que la model card indica que ya hay una siguiente iteracion en curso, incorpora generalizacion a aplicaciones no vistas y una senal de confianza con umbral configurable (`hand.certain`, por defecto 95 %) que permite derivar los pasos dudosos a un modelo planificador de mayor tamano. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Prediccion de acciones GUI: devuelve clics, texto a escribir o atajos de teclado a partir del estado de la pantalla.
- Lectura multimodal: acepta tanto el arbol de accesibilidad del sistema como capturas de pantalla.
- Computer use en macOS y Windows, incluidas aplicaciones no vistas durante el entrenamiento.
- Clasificacion de confianza por paso para delegacion a modelos mayores (patron de planner + executor).
- Deteccion de peticiones habladas incompletas: espera cuando la solicitud aun no esta terminada (88 % de acierto en la version 0.3).
- Soporte de conversacion multi-turno (tag `conversational`).
- Enfoque de accesibilidad: el modelo esta orientado a automatizar y asistir en interfaces de escritorio.
- Idiomas: solo ingles.

## Casos de uso

- Agentes de escritorio locales: el modelo actua como ejecutor rapido de pasos en macOS y Windows, integrado en un bucle en el que el codigo del usuario ejecuta cada accion y vuelve a consultar al modelo con la nueva pantalla; su latencia de 25-70 ms permite decenas de decisiones por segundo.
- Asistencia de accesibilidad: control por voz o por texto de aplicaciones nativas leyendo el arbol de accesibilidad, util para usuarios con dificultades motoras, ya que el modelo resuelve directamente en que control actuar.
- Automatizacion de tareas administrativas repetitivas: rellenar formularios, gestionar notas o listas de lectura en aplicaciones de escritorio en las que el modelo esta entrenado, con un 95 % de pasos correctos en apps practicadas.
- Orquestacion hibrida con modelo planificador: configurado con `hand.certain`, solo resuelve los pasos con alta confianza y delega el resto en un LLM mayor, reduciendo coste y latencia en pipelines de agentes.
- Asistentes con entrada por voz: dado que el modelo espera cuando la peticion hablada aun no ha terminado (88 % de acierto), encaja en interfaces en las que el usuario dicta la instruccion despues de iniciar el agente.
- Testing de aplicaciones de escritorio: como parte de una suite que recorre flujos de interfaz, el modelo identifica los controles correctos en capturas y arboles AX para validar o ejecutar pasos de regresion.
- Automatizacion en equipos sin GPU: las cuantizaciones GGUF Q4_K_M (1,3 GB) y MLX 4-bit (1,7 GB) permiten ejecutar el agente en portatiles y equipos de escritorio convencionales, manteniendo la confidencialidad de pantallas sensibles.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a evaluaciones propias sobre tareas excluidas del entrenamiento, contando pasos individuales (no tareas completas). En una prueba de 1.469 peticiones sobre pantallas de aplicaciones reales de macOS para localizar el boton correcto, Sleight-2B obtiene un 94 %, frente al 70 % de Skyfall 1.1 y al 32 % de Qwen3.5-2B, el modelo base.

| Metrica | Sleight-2B 0.3 | Sleight-2B 0.1 |
|---|---|---|
| Siguiente paso de una tarea, en apps practicadas | 95 % | 95 % |
| Siguiente paso de una tarea, en apps no vistas | 89 % | 81 % |
| Punto correcto en captura, apps practicadas | 93 % | 96 % |
| Punto correcto en captura, otras apps de macOS | 65 % | 62 % |
| Punto correcto en captura, otros programas (mayoritariamente Windows) | 70 % | 69 % |
| Espera cuando una peticion hablada aun no esta completa | 88 % | 83 % |

| Version de despliegue | Pasos correctos de 700 | Tiempo por paso |
|---|---|---|
| MLX 6 bits (2,2 GB) | 664 | 67 ms |
| MLX 8 bits (2,7 GB) | 665 | 64 ms |
| MLX 4 bits (1,7 GB) | 662 | 64 ms |
| GGUF Q8_0 (2,1 GB) | 663 | 96 ms |
| GGUF Q4_K_M (1,3 GB) | 667 | 100 ms |
| GGUF otros tamanos (3-6 bits) | 663-667 | No disponible |

Con el umbral de delegacion a un 95 % de confianza en apps practicadas, el modelo acierta 640 de 700 pasos, falla 16 y cede 44 al planificador. Las mediciones de tiempo se realizaron en un Apple M5 Max con pantallas de aproximadamente 50 controles y comandos; con pantallas de hasta 10 controles la latencia baja a unos 23 ms y con hasta 25 a 35 ms (MLX 6 bits). Las capturas de pantalla tardan mas que el arbol de accesibilidad.

## Requisitos de hardware

- VRAM estimada: 1,1-1,7 GB para cuantizaciones GGUF de 3-6 bits; 1,3 GB para Q4_K_M; 1,7 GB para MLX 4 bits; 2,1 GB para GGUF Q8_0; 2,2-2,7 GB para MLX 6 y 8 bits; 4,5 GB para pesos completos. Si se usa vision con GGUF hay que sumar el mmproj f16 de 0,7 GB.
- GPU recomendadas: Apple Silicon (M5 Max, donde se midieron los tiempos) para MLX; cualquier GPU NVIDIA para los pesos completos y para fine-tuning.
- Cabe en GPU de consumo: si, cualquier GPU con 4-6 GB de VRAM puede ejecutar las cuantizaciones, y las versiones GGUF y MLX funcionan tambien en CPU o GPU integrada via llama.cpp.
- Opciones de despliegue: MLX (macOS, Apple Silicon), llama.cpp y aplicaciones basadas en el (con mmproj para vision), biblioteca transformers, y endpoints compatibles segun los tags del repositorio.
- Latencia y throughput: 25-70 ms por paso en Apple M5 Max con MLX; 64-67 ms con MLX 8/4/6 bits; 96-100 ms con GGUF Q8_0 y Q4_K_M en el mismo hardware. El throughput equivalente es de 10-40 decisiones por segundo segun cuantizacion y tamano de pantalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en localizacion de controles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sleight-2B 0.3 | 2B | No disponible | 94 % (1.469 peticiones, apps reales de macOS) | Apache 2.0 | MLX, GGUF, safetensors |
| Skyfall 1.1 | No disponible | No disponible | 70 % en la misma prueba | No disponible | No disponible en la informacion proporcionada |
| Qwen3.5-2B (base) | 2B | No disponible | 32 % en la misma prueba | Apache 2.0 | Hugging Face (Qwen/Qwen3.5-2B) |

La comparativa se limita a los tres modelos citados en la model card; no se dispone de datos sobre otras alternativas de agentes GUI de tamano similar.

## Limitaciones y advertencias

- El modelo solo soporta ingles; las instrucciones y el reconocimiento de texto en otros idiomas no estan garantizados.
- Los benchmarks provienen de pruebas propias del autor en el formato de entrenamiento y miden pasos aislados, no tareas completas; no hay evaluacion independiente.
- En aplicaciones de macOS distintas de las practicadas, la localizacion en capturas cae al 65 %, y la generalizacion depende del arbol de accesibilidad.
- Las cifras de capturas pueden variar por azar en unos pocos puntos, segun advierte la propia model card.
- El recuento de parametros es sin verificar; el tamano del repositorio (19,8 GB) incluye todas las versiones y artefactos y no debe usarse para inferir requisitos de VRAM.
- Riesgo de alucinacion en controles o campos inexistentes: el modelo puede proponer acciones sobre elementos que no existen, por lo que se recomienda el umbral de confianza y un planificador para pasos criticos.
- El modelo no ejecuta acciones: solo las propone; la responsabilidad de validar y ejecutar cada paso recae en el codigo integrador.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican en la informacion disponible las condiciones de los datasets o del modelo base mas alla de lo indicado en los tags.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xyrod6/Sleight-2B
- Version MLX: https://huggingface.co/xyrod6/Sleight-2B-MLX
- Version GGUF: https://huggingface.co/xyrod6/Sleight-2B-GGUF
- Demo en vivo del entrenamiento: https://huggingface.co/spaces/xyrod6/Sleight-2B-live
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Datasets de entrenamiento: https://huggingface.co/datasets/macpaw-research/Screen2AX-Tree, https://huggingface.co/datasets/macpaw-research/Screen2AX-Task, https://huggingface.co/datasets/macpaw-research/UPad
- Video de demostracion: https://huggingface.co/xyrod6/Sleight-2B/resolve/main/video/sleight-2b.mp4
