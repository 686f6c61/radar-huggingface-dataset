# simheo/can-piling-cotrain_act_chunk50

## Resumen

`simheo/can-piling-cotrain_act_chunk50` es una política robótica basada en la arquitectura ACT (Action Chunking with Transformers) entrenada para la tarea de manipulación "Put the blue can on the yellow tube" con un gripper flotante Grabette. El modelo lo publica el usuario `simheo` dentro del ecosistema LeRobot y combina datos reales (49 episodios) con datos simulados (1000 episodios) mediante co-entrenamiento, un enfoque habitual para paliar la escasez de demostraciones reales en aprendizaje por imitación.

El checkpoint predice bloques de 50 acciones relativas al primer estado de cada chunk (`chunk_size` 50, `n_action_steps` 50) a partir de una única cámara de muñeca (`observation.images.cam0`, 648x486) y un vector de estado de dimensión 2, generando una salida de acción de dimensión 8. Tiene 51.615.368 parámetros y ocupa 0,2 GB en el repositorio, lo que lo hace ligero para inferencia en bucle cerrado.

Es relevante como ejemplo de sim-to-real co-training en robótica de bajo coste, pero conviene subrayar que el autor indica explícitamente que no se ha evaluado ni en robot ni en simulación: solo se conoce la pérdida final de entrenamiento (0,115). Además, sus acciones son relativas al chunk, por lo que no funciona con la inferencia estándar de LeRobot sin adaptadores específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación robótica |
| Parametros totales | 51.615.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo lingüístico; ventana de observación por paso con chunk de 50 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo robótico, sin entrada/salida lingüística) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es una política de transformadores con aprendizaje por imitación que predice secuencias de acciones de forma estratificada (action chunking) para suavizar errores de acumulación en manipulacion. En este caso, la entrada son imágenes de 648x486 de la cámara de muñeca (`observation.images.cam0`) y un estado de observación de 2 dimensiones (`observation.state`), y la salida es un vector de acción de 8 dimensiones por paso, con `chunk_size` y `n_action_steps` iguales a 50. Las acciones son relativas al primer estado de cada chunk, no poses absolutas.

El entrenamiento usó 49 episodios reales del dataset `simheo/can-piling-extended` y 1000 episodios simulados de `simheo/can-piling-sim-rest-closed`, con una mezcla en la que el 20 % de las muestras de entrenamiento son reales. Se entrenó durante 80 000 pasos, con batch de 16, semilla 1000 y LeRobot 0.6.1, alcanzando una pérdida final de entrenamiento de 0,115. Ambos datasets se convirtieron con `grasp_projection_convert --rest_is_closed`, una convención en la que el gripper descansa cerrado y se abre antes de la prensión. Existe una variante con `chunk_size` 15 publicada por el mismo autor.

## Capacidades

- Manipulación robótica: ejecuta la tarea "Put the blue can on the yellow tube" con un gripper flotante Grabette.
- Percepción visual monocámara: consume `observation.images.cam0` (648x486) y el estado de 2 dimensiones.
- Generación de acciones en bloques: emite 50 acciones relativas por chunk, con `n_action_steps` 50.
- Aprendizaje por imitación: entrenado con mezcla de datos reales y simulados (co-training sim-to-real).
- No soporta tool calling, agentes, procesamiento de lenguaje, matemáticas ni capacidades multilingües.
- Requiere un adaptador específico (`grabette-chunkrel` de `grabette-policy`) para inferencia y evaluación con `evaluate.py --chunk_relative auto` en modo sincronizado.

## Casos de uso

- Recogida real de demos en laboratorio: el modelo sirve como referencia para comparar la política real frente a la variante de simulación y medir brechas sim-to-real.
- Evaluación en bancada controlada: con 0,2 GB de pesos y 51,6 M de parámetros se puede ejecutar en tiempo real sobre una estación de trabajo junto a la máquina real.
- Investigación en co-training: la mezcla 80/20 sim/real y los dos límites de chunk (15 y 50) permiten estudiar el efecto del tamaño de chunk en el rendimiento.
- Línea base para nuevas políticas: al usar LeRobot 0.6.1 y action chunking relativo, es una base para reentrenar con nuevos datasets de piling.
- Reentrenamiento de bajo coste: 80 000 pasos con batch 16 y datos ligeros facilitan iterar el peso de muestras reales.
- Validación de conversión de datasets: los checkpoints sirven para verificar que el pipeline `--rest_is_closed` produce acciones coherentes en otros brazos y grippers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo no se ha evaluado ni en robot ni en simulación; solo se conoce una pérdida final de entrenamiento de 0,115.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,6 M de parámetros, en precisión de 32 bits los pesos ocupan aproximadamente 206 MB, y en 16 bits alrededor de 103 MB, sin contar buffers de imágenes, activaciones y estado del entorno.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los pesos, aunque el requisito real dependerá de las imágenes de entrada y del bucle de control en tiempo real; no hay medidas publicadas.
- Opciones de despliegue: inferencia propia de LeRobot 0.6.1 más el paquete `grabette-chunkrel` de `pollen-robotics/grabette-policy`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto / chunk | Evaluación publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `simheo/can-piling-cotrain_act_chunk50` | Piling, ACT, co-training sim-to-real | 51.615.368 | chunk 50 | No | no disponible | Hub de Hugging Face |
| `simheo/can-piling-cotrain_act_chunk15` | Piling, ACT, co-training sim-to-real | no disponible | chunk 15 | No | no disponible | Hub de Hugging Face |

Modelo comparable: la variante `simheo/can-piling-cotrain_act_chunk15` del mismo autor con el mismo conjunto de datos y arquitectura, pero con chunk de 15 en lugar de 50. No hay datos de rendimiento ni licencia de ninguna de las dos. No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin evaluar: no existe evidencia de rendimiento ni en robot real ni en simulación; la pérdida de entrenamiento no garantiza la tarea.
- Acciones relativas al chunk: la inferencia estándar de LeRobot no es suficiente; hace falta `grabette-chunkrel` de `grabette-policy` y evaluar con `--chunk_relative auto` en modo sincronizado.
- Licencia no disponible: no se puede asumir permiso para uso comercial ni redistribución sin consultar al autor.
- Entrenado con un único objeto y tarea ("Put the blue can on the yellow tube") y con una sola cámara de muñeca; no generaliza a otras tareas ni objetos.
- Datos muy limitados: sólo 49 episodios reales frente a 1000 simulados; la mezcla 80/20 sim/real puede provocar brechas de dominio y sesgos hacia el simulador.
- El gripper sigue la convención `--rest_is_closed` (descansa cerrado y se abre antes de la prensión); usarlo con otra convención puede dar acciones incorrectas.
- No es un modelo de lenguaje: carece de capacidades de texto, vision general, tool calling o agentes.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe el de ejecutar acciones plausibles pero incorrectas sin señal de fallo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simheo/can-piling-cotrain_act_chunk50
- Variante con chunk 15: https://huggingface.co/simheo/can-piling-cotrain_act_chunk15
- Dataset real: https://huggingface.co/datasets/simheo/can-piling-extended
- Dataset simulado: https://huggingface.co/datasets/simheo/can-piling-sim-rest-closed
- Paquete de inferencia `grabette-policy`: https://github.com/pollen-robotics/grabette-policy
