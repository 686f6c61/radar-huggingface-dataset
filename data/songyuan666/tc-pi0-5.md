# Songyuan666/TC-pi0.5

## Resumen

HiSTG (Hierarchical Spatiotemporal Graphs) es un modelo de politica robotica para manipulacion movil bimanual de horizonte largo, publicado por el usuario Songyuan666 en Hugging Face bajo el pipeline `robotics`. El modelo aborda el problema de coordinar dos brazos roboticos sobre una base movil mientras mantiene el contexto de la tarea a lo largo de secuencias de acciones largas, usando grafos espacio-temporales jerarquicos como representacion interna. Se entrena de forma conjunta en diez tareas y el repositorio distribuye checkpoints seleccionados por tarea.

El repositorio es de gran tamano (138,4 GB) e incluye pesos en formato safetensors para PyTorch, ademas de un indice de checkpoints en JSON. La model card no proporciona informacion sobre arquitectura de red, numero de parametros, datos de entrenamiento ni resultados de benchmarks, por lo que buena parte de las especificaciones tecnicas queda como no disponible.

Es relevante ahora porque la manipulacion bimanual movil de horizonte largo es un cuello de botella abierto en robotica de aprendizaje: mantener coherencia entre subtareas (cocinar, colgar cuadros, recoger basura) exige memoria de estado y coordinacion entre efectores, y este repositorio ofrece checkpoints por tarea listos para usar en su runtime especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (basada en grafos espacio-temporales jerarquicos, segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas documentadas) |
| Idiomas soportados | no disponible (modelo de robotica; no aplica generacion de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La model card indica que HiSTG emplea grafos espacio-temporales jerarquicos para mantener el contexto de la tarea y guiar la manipulacion coordinada de dos brazos a lo largo de horizontes largos. El modelo se entrena de forma conjunta en diez tareas y el repositorio publica un checkpoint base de diez tareas (`ten_task_baseline/baseline`) junto con checkpoints seleccionados o finales por tarea (cocinar perritos calientes, encender la radio, colgar cuadros, hacer palomitas en microondas, recoger basura). No se detalla en la informacion disponible el tipo de red (transformer, difusion, etc.), el numero de tokens o episodios de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. El unico detalle operativo es el mecanismo de seleccion de checkpoint por tarea y el uso de un runtime propio de HiSTG para cargar cada carpeta de checkpoint.

## Capacidades

- Control de manipulacion movil bimanual: coordinacion de dos brazos sobre una base movil.
- Razonamiento de horizonte largo: mantiene contexto de tarea mediante grafos espacio-temporales jerarquicos.
- Ejecucion de tareas concretas con checkpoints dedicados: cocinar perritos calientes, encender la radio, colgar cuadros, hacer palomitas en microondas y recoger basura.
- Modelo multi-tarea: checkpoint base entrenado conjuntamente en diez tareas.
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo de robotica).
- Soporte de agentes y razonamiento multi-paso: no documentado como tal, aunque el diseno esta orientado a secuencias de subtareas largas.
- Capacidades multilingues: no disponible (no es un modelo de lenguaje).
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Manipulacion bimanual en hogar simulado o real: usar el checkpoint de "hanging pictures" para que el robot sostenga el cuadro con un brazo y fije el anclaje con el otro, aprovechando la coordinacion entre efectores que modela HiSTG.
- Tareas de cocina de varios pasos: el checkpoint "cook hot dogs" permite encadenar subtareas (coger utensilio, colocar alimento, manipular la fuente) manteniendo el estado de la tarea a lo largo del horizonte.
- Operacion de electrodomesticos: el checkpoint "turning on radio" sirve para validar politicas de interaccion con paneles y botones en entornos moviles.
- Preparacion de palomitas en microondas: los checkpoints "make microwave popcorn" (final y alternativo) permiten comparar dos politicas entrenadas para la misma tarea y elegir la de mejor comportamiento en el entorno objetivo.
- Limpieza y recogida de objetos: el checkpoint "picking up trash" se emplea para tareas de recogida con desplazamiento de base y agarre coordinado.
- Investigacion en aprendizaje multi-tarea: el checkpoint base de diez tareas sirve como punto de partida para fine-tuning o para estudiar transferencia entre tareas de manipulacion bimanual.
- Evaluacion comparativa de checkpoints: el indice `checkpoints/index.json` y las variantes final/alternativo permiten montar experimentos A/B de politicas sobre el mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 138,4 GB, pero ese tamano incluye todos los checkpoints y no equivale a la memoria necesaria para cargar uno solo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen del repositorio y el caracter de robotica, se presupone necesidad de GPU con memoria amplia (A100/H100) para entrenamiento o evaluacion a escala, pero no hay dato confirmado.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime propio de HiSTG para cargar los checkpoints por tarea; descarga mediante `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de manipulacion bimanual movil ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Ausencia de licencia explicita: no se indica licencia, por lo que el uso comercial no esta autorizado de forma clara y requiere contactar con el autor.
- Falta de documentacion tecnica: no hay datos de arquitectura, parametros, dataset ni benchmarks, lo que impide evaluar el modelo con rigor antes de desplegarlo.
- Checkpoints especificos por tarea: el rendimiento fuera de las tareas entrenadas (cocina, radio, cuadros, palomitas, basura) no esta garantizado.
- Dependencia de un runtime propietario del autor: la carga de checkpoints requiere el runtime HiSTG de la tarea correspondiente, lo que limita la portabilidad.
- Riesgo de sobreajuste al entorno de entrenamiento: sin informacion sobre la composicion del dataset ni la variabilidad de escenarios, no se puede descartar un comportamiento fragil ante cambios de iluminacion, objetos o configuracion del robot.
- Sin datos de sesgos ni de alucinacion en el sentido de modelos de lenguaje; en robotica el riesgo equivalente es la ejecucion de acciones incorrectas, no cuantificado en la informacion disponible.
- Repositorio de gran tamano (138,4 GB): la descarga y el almacenamiento requieren planificacion de infraestructura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Songyuan666/TC-pi0.5
- Checkpoint base de diez tareas: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/ten_task_baseline/baseline
- Checkpoint cocinar perritos calientes: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/cook_hot_dogs/selected
- Checkpoint encender la radio: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/turning_on_radio/selected
- Checkpoint colgar cuadros (final): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/hanging_pictures/final
- Checkpoint colgar cuadros (alternativo): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/hanging_pictures/alternate
- Checkpoint palomitas en microondas (final): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/make_microwave_popcorn/final
- Checkpoint palomitas en microondas (alternativo): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/make_microwave_popcorn/alternate
- Checkpoint recoger basura (final): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/picking_up_trash/final
- Checkpoint recoger basura (alternativo): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/picking_up_trash/alternate
- Indice de checkpoints: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/index.json
