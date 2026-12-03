# nokkela-ai/SenseNova-RoboRSI-27B

## Resumen

SenseNova-RoboRSI-27B es un modelo de visión-lenguaje (VLM) orientado a la manipulación robótica, desarrollado originalmente por SenseNova (OpenSenseNova) y redistribuido aquí como fork independiente por nokkela-ai bajo licencia Apache 2.0. El modelo no actúa como política de control directa, sino como un agente de alto nivel que razona sobre observaciones de cámara y estado del robot para solicitar movimiento a una política visión-lenguaje-acción (VLA), revisar trayectorias propuestas o generar código que calcule y ejecute la pose objetivo del efector final (el paradigma "Code as Policy").

La propuesta central es el bucle de auto-mejora recursiva (RSI, recursive self-improvement): tras cada acción el agente recibe nuevas observaciones y decide el siguiente paso, y el sistema se refina iterativamente actualizando conjuntamente el modelo y el "Harness" (el andamiaje de interacción). Con 27.356.728.560 parámetros (~27,4B) y pesos en safetensors, el checkpoint se ejecuta tanto en simulación (RoboDojo) como en dos plataformas físicas (Piper y Piper X) sin datos de robot real en el post-entrenamiento específico de manipulación.

Es relevante ahora porque demuestra transferencia sim-a-real con un único checkpoint y porque su rendimiento en RoboDojo (34,7 de media) supera ampliamente a la versión Preview (10,0) y a modelos generalistas comparables como GPT-6 Astra (27,6 según el leaderboard del equipo RoboDojo). La arquitectura declarada se apoya en la familia qwen3_5, con pipeline de robótica y soporte de razonamiento multi-paso sobre observaciones visuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en la familia qwen3_5 (transformer multimodal); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (~27,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 54,8 GB |
| Pipeline | robotics |
| Modelo base | sensenova/SenseNova-RoboRSI-27B-Preview, sensenova/SenseNova-RoboRSI-27B |
| Region declarada | eu |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre la arquitectura qwen3_5, según las etiquetas del repositorio, y está especializado en manipulación robótica mediante un esquema de agente que combina percepción visual, razonamiento y generación de código ejecutable. La innovación técnica central es el bucle RSI (recursive self-improvement): las acciones fallidas o ineficientes guían la actualización del Harness, después se recogen trayectorias del modelo "teacher" con el Harness revisado, se seleccionan las trayectorias válidas y se afina el modelo de 27B sobre ellas para la siguiente ronda de evaluación. Según la model card, actualizar conjuntamente modelo y Harness superó a actualizar solo uno de los dos en las tres rondas de RSI evaluadas.

El entrenamiento incorpora una etapa denominada VLA2Agent, que aporta poses objetivo del efector final a partir de demostraciones de VLA abiertas. Esta supervisión mejora de forma medible la precisión de predicción de la pose del gripper: la tasa de acierto dentro de 5 mm pasa del 4,3 % sin VLA2Agent al 15,5 % con él, y el error mediano XYZ baja de 119,7 mm a 51,6 mm. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El post-entrenamiento embodied no incluye datos de robot real: la adaptación a las plataformas físicas se limita a las interfaces de cámara, estado y control.

## Capacidades

- Razonamiento visual sobre observaciones de cámara para planificar manipulaciones.
- Solicitud de movimiento a políticas VLA externas (el modelo no genera acciones de bajo nivel directamente).
- Revisión y validación de trayectorias propuestas por la política VLA.
- Generación de código como política (Code as Policy): escribe código que calcula y ejecuta la pose objetivo del efector final.
- Razonamiento multi-paso con realimentación: tras cada acción usa nuevas observaciones y estado del robot para decidir el siguiente paso.
- Corrección en línea de errores de colocación (por ejemplo, desplazar el objetivo 2 cm antes de bajar un objeto).
- Control de agarre y verificación del mismo antes de continuar la tarea.
- Manipulación bimanual (predicciones dual-arm).
- Capacidad de ejecución en simulación y en robots físicos con el mismo checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Apilado de objetos en simulación: el agente elige un movimiento VLA, comprueba el agarre y cambia a código para corregir la colocación cuando el objeto queda desalineado, como en el demo de apilado de cuencos en RoboDojo.
- Pick-and-place en robot físico Piper: usando únicamente Code as Policy, el modelo coloca objetos con una tasa de éxito del 60 % (6/10) sin datos de robot real en el post-entrenamiento, lo que lo hace adecuado para prototipado rápido en plataformas nuevas.
- Apilado de bloques en Piper X: combinando VLA y Code as Policy alcanza 9/10 (90 %) en apilado de bloques, útil para tareas de ensamblaje repetitivas con verificación de precisión.
- Manipulación bimanual: el modelo predice poses para ambos brazos y solo cuenta como acierto cuando ambos cumplen el umbral, lo que sirve para tareas cooperativas como alinear esquinas de una prenda con dos grippers.
- Inserción de precisión: el demo de inserción de un tubo de ensayo en dos pasos muestra su utilidad en tareas de ensamblaje que requieren corrección fina de la orientación.
- Resolución de cubos 2x2: la secuencia física del robot inspeccionando, girando y resolviendo un cubo 2x2 demuestra aplicaciones de manipulación de precisión con inspección visual iterativa.
- Evaluación y benchmarking de agentes robóticos: al ejecutarse con un Harness genérico y sin habilidades específicas de tarea, sirve como referencia reproducible en RoboDojo para comparar políticas y andamiajes.

## Benchmarks y rendimiento

RoboDojo (media de ocho modelos evaluados con el mismo Harness general, sin habilidades específicas de tarea):

| Modelo | Puntuacion media RoboDojo |
|---|---:|
| SenseNova-RoboRSI-27B | 34,7 |
| SenseNova-RoboRSI-27B-Preview | 10,0 |
| GPT-6 Astra (leaderboard del equipo RoboDojo) | 27,6 |

Precisión de la pose objetivo del efector final (374 acciones locales de todas las tareas de RoboDojo; 179 de un brazo y 195 de dos brazos; mediana sobre predicciones con coordenadas parseables):

| Configuracion de entrenamiento | Dentro de 5 mm | Dentro de 20 mm | Dentro de 50 mm | Error mediano XYZ |
|---|---:|---:|---:|---:|
| Sin VLA2Agent | 4,3 % | 9,4 % | 24,9 % | 119,7 mm |
| Con VLA2Agent | 15,5 % | 29,7 % | 49,2 % | 51,6 mm |

Robots físicos (diez ensayos por tarea y modelo, sin datos de robot real en el post-entrenamiento embodied):

| Plataforma | Tarea | Modo de ejecucion | RoboRSI-27B | Preview | Qwen3.8-27B |
|---|---|---|---:|---:|---:|
| Piper | Pick-and-place de objetos | Solo Code as Policy | 6/10 (60 %) | 2/10 | 0/10 |
| Piper X | Apilado de bloques | VLA x Code as Policy | 9/10 (90 %) | 3/10 | 0/10 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27,4B parámetros y pesos en safetensors (repo de 54,8 GB) la inferencia en precisión completa requiere del orden de 55 GB o más de memoria, y en cuantización de 8 bits o 4 bits bajaría sustancialmente, aunque el autor no publica cifras.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, un modelo de ~27B en precisión completa encaja en A100 80 GB o H100, y en consumer GPU solo con cuantización.
- ¿Cabe en consumer GPU?: no confirmado; previsiblemente solo con cuantización agresiva (no se listan tipos de cuantización soportados).
- Opciones de despliegue: no disponible; la model card no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RoboDojo (media) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| SenseNova-RoboRSI-27B | ~27,4B | no disponible | 34,7 | Apache 2.0 | Hugging Face (fork nokkela-ai y original sensenova) |
| SenseNova-RoboRSI-27B-Preview | no disponible | no disponible | 10,0 | Apache 2.0 (segun repo original) | Hugging Face |
| GPT-6 Astra | no disponible | no disponible | 27,6 | propietaria | leaderboard RoboDojo |
| Qwen3.8-27B | ~27B (por nombre) | no disponible | no disponible (0/10 en Piper y 0/10 en Piper X) | no disponible | no disponible |

## Limitaciones y advertencias

- No es una política de control de bajo nivel: depende de una política VLA externa o de código generado para ejecutar el movimiento; no sustituye al controlador del robot.
- El rendimiento en robot físico es moderado en tareas simples: 60 % en pick-and-place con Piper usando solo Code as Policy, lo que exige supervisión y validación antes de uso en producción.
- Precisión de pose limitada: solo el 15,5 % de las predicciones quedan dentro de 5 mm y el error mediano es de 51,6 mm incluso con VLA2Agent; inadecuado para tareas que requieran tolerancias subcentimétricas sin corrección adicional.
- Sin datos de robot real en el post-entrenamiento embodied: la transferencia depende de adaptar las interfaces de cámara, estado y control, y puede no generalizar a plataformas no probadas.
- Riesgo de alucinación en la generación de código (Code as Policy): el código ejecutado sobre el robot puede producir movimientos incorrectos; se recomienda validación y límites de seguridad en el controlador.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; la model card enlaza una versión en chino simplificado, pero no se documenta la cobertura lingüística.
- Longitud de contexto: no disponible, lo que impide evaluar tareas que requieran historiales largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los términos del modelo base original (sensenova/SenseNova-RoboRSI-27B) y de los datasets de entrenamiento.
- Este repositorio es un fork independiente de nokkela-ai con solo 47 descargas y 0 likes; para producción es preferible contrastar con el repositorio original de sensenova.
- El modelo se distribuye sin garantías del autor del fork; la fecha de creación (2026-11-25) y el ecosistema declarado (region eu) deben tenerse en cuenta para trazabilidad.

## Enlaces

- Hugging Face (fork): https://huggingface.co/nokkela-ai/SenseNova-RoboRSI-27B
- Hugging Face (original): https://huggingface.co/sensenova/SenseNova-RoboRSI-27B
- Modelo base Preview: https://huggingface.co/sensenova/SenseNova-RoboRSI-27B-Preview
- GitHub: https://github.com/OpenSenseNova/SenseNova-RoboRSI/tree/main
- Leaderboard RoboDojo: https://robodojo-benchmark.com/leaderboard#agent
- README en chino simplificado: https://huggingface.co/sensenova/SenseNova-RoboRSI-27B/blob/main/README_zh.md
