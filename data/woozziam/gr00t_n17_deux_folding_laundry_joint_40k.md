# woozziam/gr00t_n17_deux_folding_laundry_joint_40k

## Resumen

GR00T N1.7 DEUX es un checkpoint de robótica obtenido mediante ajuste fino del modelo base GR00T N1.7 3B de NVIDIA sobre demostraciones de teleoperación de la tarea de doblar ropa con el robot DEUX. Lo publica el usuario woozziam en Hugging Face y está pensado para control de robots manipuladores de dos brazos con manos motorizadas, no para generación de texto ni tareas de lenguaje. El modelo predice trayectorias de articulaciones a partir de tres cámaras y una instrucción de tarea en lenguaje natural.

La arquitectura subyacente es Gr00tN1d7 (familia GR00T de NVIDIA para modelos fundacionales de robótica), con unos 3.144 millones de parámetros según los metadatos del Hub y un repositorio de 12,6 GB en formato safetensors. El ajuste se realizó con una variante del código que añade una pérdida auxiliar de flow matching con consistencia de trayectoria (TCFM), sobre 50 episodios y 46.564 fotogramas a 30 fps.

Su relevancia es acotada pero clara: es un ejemplo reproducible de ajuste fino de un modelo fundacional de robótica sobre una tarea concreta (plegado de ropa) con métricas de error de articulaciones frente a π0.5 y frente al GR00T sin ajustar, y con artefactos de reproducción (commit y diferencias del árbol de trabajo) incluidos en el repositorio. No es un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gr00tN1d7 (modelo fundacional de robótica de la familia GR00T; transformer con flow matching, con pérdida auxiliar TCFM en este ajuste) |
| Parámetros totales | 3.144.016.000 (según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; la entrada es una secuencia de observaciones de cámara y estado de articulaciones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (la instrucción de tarea usada en el entrenamiento es "Fold the laundry") |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7 3B y se ajusta con el código del repositorio `xyz-brainx/Isaac-GR00T`, rama `n1d7_tcfm`, que añade una pérdida de flow matching con consistencia de trayectoria (TCFM) sobre el flujo de entrenamiento estándar. La configuración usada es `examples/DEUX/deux_pos_config.py`, con embodiment `new_embodiment` y la opción `--letter-box-transform`. Las cámaras de entrada tienen relaciones de aspecto distintas (ego en 16:9, manos en 4:3), por lo que todas las imágenes se rellenan hasta un cuadrado y luego se reducen; ese preprocesado queda guardado en el processor del checkpoint, de modo que la inferencia debe hacerse con el mismo fork del código.

El entrenamiento usó batch de 16, 40.000 pasos, tasa de aprendizaje 1e-4 y la pérdida auxiliar TCFM activada, en una sola GPU H200 durante 11 horas y 36 minutos. Los datos provienen de teleoperación del robot DEUX 1 con 50 episodios, 46.564 fotogramas a 30 fps, y se reservó un conjunto de validación de 25 episodios no vistos. La entrada son tres cámaras (`ego`, `left_hand_grasp`, `right_hand_grasp`), 28 articulaciones (7 por brazo, 7 por mano, en radianes) y la instrucción "Fold the laundry"; la salida son 28 objetivos de articulación para 30 pasos (1 segundo). Durante el entrenamiento los brazos se tratan como valores relativos a la articulación actual y las manos como valores absolutos; en inferencia la salida se devuelve en absoluto. No se usan señales de tacto ni de par en la muñeca.

## Capacidades

- Predicción de trayectorias de articulación para control de un robot bimanual con manos motorizadas de 7 grados de libertad por mano.
- Fusión de tres vistas de cámara (ego y una por mano) con estado de articulaciones en una única política de acción.
- Condicionamiento por instrucción de tarea en lenguaje natural (entrenado con "Fold the laundry").
- Generación de horizontes de acción de 30 pasos (1 segundo a 30 fps) en espacio de articulaciones.
- Ejecución de una tarea de manipulación deformable (plegado de ropa) aprendida por imitación.
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento; no es un modelo de lenguaje.

## Casos de uso

- Plegado de ropa con el robot DEUX: es el caso para el que se entrenó; se desplegaría sirviendo el checkpoint mediante `run_gr00t_server.py` con la etiqueta de embodiment `NEW_EMBODIMENT` y enviando observaciones de las tres cámaras y el estado de articulaciones.
- Base para ajuste fino en otras tareas bimanuales: al ser un checkpoint de una tarea concreta, sirve como punto de partida para reentrenar con nuevos episodios de teleoperación manteniendo el pipeline de preprocesado ya configurado.
- Evaluación comparativa de políticas de imitación: sus errores de validación en espacio de articulaciones permiten comparar contra π0.5 y GR00T N1.7 sin ajustar bajo el mismo protocolo de 30 pasos.
- Reproducción de experimentos de flow matching: el repositorio incluye los artefactos de reproducción (commit y diferencias del árbol de trabajo en `repro/`), útil para replicar el efecto de la pérdida TCFM.
- Investigación en manipulación de tejidos deformables: el conjunto de 50 episodios con tres vistas y 28 articulaciones documenta una tarea difícil de plegado con manos motorizadas.
- Validación de preprocesado multimodal con relaciones de aspecto distintas: el letterboxing guardado en el processor sirve como referencia para pipelines que mezclan cámaras 16:9 y 4:3.

## Benchmarks y rendimiento

Los únicos datos publicados son errores medios absolutos en validación (conjunto de 25 episodios, 1.934 fotogramas, predicción a 30 pasos en bucle abierto contra las acciones registradas). No hay tasas de éxito en robot real.

| Modelo (40k pasos) | Error articulaciones de brazo | Error motores de mano |
|---|---|---|
| π0.5 | 2,49° | 6,73° |
| π0.5 + tokens táctiles | 2,52° | 6,86° |
| GR00T N1.7 | 2,72° | 7,13° |
| GR00T N1.7 + tokens táctiles | 2,75° | 7,10° |

El autor indica que reentrenar la misma configuración cambiando solo la semilla produce variaciones de 0,03–0,05° en brazos y 0,08–0,11° en manos, de modo que la diferencia entre usar o no tacto queda dentro de ese ruido. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 12,6 GB en safetensors, coherente con ~3.144 millones de parámetros en precisión de 16 bits; la VRAM de inferencia debería situarse en torno a 7–8 GB para los pesos, más el coste de las tres cámaras y del servidor de inferencia (estimación, no dato publicado).
- El entrenamiento se hizo en una sola NVIDIA H200 durante 11 h 36 min con batch 16 y 40.000 pasos; no se documentan requisitos para GPUs de consumo.
- No se indica si cabe en GPU de consumo; por tamaño de pesos sería viable en tarjetas de 12 GB o más, pero no está verificado en la información disponible.
- Despliegue mediante `python gr00t/eval/run_gr00t_server.py --model-path <carpeta> --embodiment-tag NEW_EMBODIMENT`, usando el fork `xyz-brainx/Isaac-GR00T` rama `n1d7_tcfm`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Error brazos (validación) | Error manos (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GR00T N1.7 DEUX (este) | ~3,14 B | 3 cámaras + 28 articulaciones + texto | 2,72° | 7,13° | no disponible | Hugging Face, 0 descargas |
| π0.5 | no disponible | no disponible | 2,49° | 6,73° | no disponible | referencia en la model card |
| π0.5 + tokens táctiles | no disponible | incluye tacto | 2,52° | 6,86° | no disponible | referencia en la model card |
| GR00T N1.7 + tokens táctiles | no disponible | incluye tacto | 2,75° | 7,10° | no disponible | referencia en la model card |

## Limitaciones y advertencias

- Solo se ha entrenado para la instrucción "Fold the laundry" y el robot DEUX; no se espera generalización a otras tareas, objetos o morfologías sin reentrenamiento.
- La evaluación es en bucle abierto sobre un conjunto de validación; no se ha medido la tasa de éxito en el robot real, por lo que el error de articulaciones no garantiza un comportamiento correcto en ejecución cerrada.
- Las diferencias frente a π0.5 y frente a las variantes con tacto están parcialmente dentro de la variabilidad entre semillas (0,03–0,11°), así que no deben interpretarse como mejoras robustas.
- El preprocesado de imagen (letterboxing a cuadrado) está embebido en el processor; usar otro pipeline de inferencia puede degradar el rendimiento de forma silenciosa.
- Requiere el fork `xyz-brainx/Isaac-GR00T` rama `n1d7_tcfm`; el código estándar de Isaac-GR00T puede no reproducir los resultados.
- Licencia no declarada: no hay autorización explícita para uso comercial ni condiciones de redistribución.
- Riesgo de alucinación en el sentido de trayectorias plausibles pero incorrectas fuera de la distribución de los 50 episodios de entrenamiento; no hay mecanismo de verificación interno.
- Idiomas y sesgos: no documentados; la instrucción de tarea está en inglés y no se ha evaluado el comportamiento con otras formulaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woozziam/gr00t_n17_deux_folding_laundry_joint_40k
- Dataset de entrenamiento: https://huggingface.co/datasets/woozziam/deux_folding_laundry_tactile_gr00t_261207_08
- Dataset de entrenamiento (v3): https://huggingface.co/datasets/woozziam/deux_folding_laundry_tactile_gr00t_261207_08_v3
- Dataset de validación: https://huggingface.co/datasets/woozziam/deux_folding_laundry_tactile_gr00t_261208_valid
- Código base (fork usado): https://github.com/xyz-brainx/Isaac-GR00T (rama `n1d7_tcfm`)
